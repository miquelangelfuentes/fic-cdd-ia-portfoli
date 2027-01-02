#!/usr/bin/env python3
"""Comprova la paginació de les guies docents 4.14 en PDF amb text extraïble.

L'eina busca pàgines sense text, desbordaments i possibles files partides.
Comprova que els 8 segments (9 al M11) cobreixin rangs consecutius, que el cos de cada
segment ocupi de 7 a 9 línies i que la sessió sumi 120 minuts.

Instal·leu la dependència amb Python 3.10 o posterior.
    python -m pip install "pypdfium2>=5,<6"

Podeu passar un fitxer o diversos en una mateixa ordre.
    python valida-pdf.py guia.pdf
    python valida-pdf.py --json guia.pdf "segona guia.pdf"

L'eina només llegeix els PDF i escriu el resultat a la sortida estàndard.
El codi de sortida és 0 si no hi ha avisos, 1 si cal revisar alguna guia
i 2 si hi ha un error d'ús o de lectura. El codi més alt preval en cada lot.

El recompte depèn de l'ordre de lectura que extreu PDFium. Reviseu visualment
els salts de pàgina i les files de les taules. Comproveu el contingut i els
estils al document natiu amb valida-guies-414.mjs.
"""

import argparse
import json
import re
import sys
import unicodedata
from contextlib import closing
from pathlib import Path


INICI = "Desenvolupament de la sessió (temps orientatius)"
FINAL = "5. Pràctiques del mòdul (1 hora)"
CAPCALERA = "Secció Temps previst"
RANG = re.compile(r"Diapositiv(?:a|es) (\d+)(?: *[-–] *(\d+))?")
TEMPS = re.compile(r"(\d+) *min")


def llegeix_pagina(pagina, numero, avisos):
    """Comprova els límits visibles i separa les línies del peu de pàgina."""
    esquerra, baix, dreta, dalt = pagina.get_bbox()
    with closing(pagina.get_textpage()) as tp:
        text = tp.get_text_range()
        # Si hi ha caràcters omesos, recuperem els índexs de glif de PDFium.
        if len(text) != tp.count_chars():
            import pypdfium2.raw as raw
            text = "".join(chr(raw.FPDFText_GetUnicode(tp, i)) for i in range(tp.count_chars()))

        for i, car in enumerate(text):
            if car.isspace() or car in "\u200b\ufeff\u00ad":
                continue
            x0, y0, x1, y1 = tp.get_charbox(i)
            # Admetem mig punt d'arrodoniment a les vores de la pàgina.
            if x0 < esquerra - 0.5 or y0 < baix - 0.5 or x1 > dreta + 0.5 or y1 > dalt + 0.5:
                avisos.append(f"Pàgina {numero}. Reviseu el text que surt dels límits de la pàgina.")
                break

    text = unicodedata.normalize("NFKC", text).replace("\u200b", "").replace("\ufeff", "")
    linies = [" ".join(t.split()) for t in text.splitlines() if t.strip()]
    if linies and linies[-1] == str(numero):
        linies.pop()
    if not linies:
        avisos.append(f"Pàgina {numero}. No s'ha pogut extreure text del cos de la pàgina.")
    return linies


def revisa_taula(pagines, avisos):
    """Compta el cos de cada segment sense incloure-hi títols, rangs ni minuts."""
    segments = []
    seguent = 1
    dins = final = False
    for numero, linies in enumerate(pagines, 1):
        if INICI in linies:
            dins = True
            linies = linies[linies.index(INICI) + 1:]
        # Les pràctiques tenen rangs propis que no formen part de la sessió.
        if not dins:
            continue
        final = FINAL in linies
        if final:
            linies = linies[:linies.index(FINAL)]
        if linies and CAPCALERA not in linies:
            avisos.append(f'Pàgina {numero}. Comproveu si es repeteixen les capçaleres "Secció" i "Temps previst".')

        inici_fila = len(segments)
        for i, t in enumerate(linies):
            rang = RANG.fullmatch(t)
            if not rang:
                continue
            primer, ultim = int(rang[1]), int(rang[2] or rang[1])
            lloc = f"Pàgina {numero}, {t.lower()}."
            if primer != seguent:
                avisos.append(f"{lloc} Reviseu el rang. Hauria de començar a la diapositiva {seguent}.")
            if ultim < primer:
                avisos.append(f"{lloc} El final del rang precedeix l'inici.")
            seguent = ultim + 1
            model = f"Diapositiva {primer}" if primer == ultim else f"Diapositives {primer}-{ultim}"
            if t != model:
                avisos.append(f'{lloc} Escriviu "{model}".')

            n = minuts = 0
            for cos in linies[i + 1:]:
                durada = TEMPS.fullmatch(cos)
                if durada:
                    minuts = int(durada[1])
                    break
                if RANG.fullmatch(cos) or cos == CAPCALERA:
                    break
                n += 1
            if not minuts:
                avisos.append(f"{lloc} Comproveu si falta la durada o si la fila continua a la pàgina següent.")
            if not 7 <= n <= 9:
                extensio = "una línia" if n == 1 else f"{n} línies"
                avisos.append(f"{lloc} El cos ocupa {extensio}. N'ha d'ocupar entre 7 i 9.")
            segments.append({"pagina": numero, "rang": t, "linies": n, "minuts": minuts})

        if len(segments) == inici_fila and (linies or not final):
            avisos.append(f"Pàgina {numero}. No s'hi ha identificat cap segment de la sessió.")
        if final:
            break
    if not dins:
        avisos.append("No s'ha identificat l'inici del desenvolupament de la sessió.")
    elif not final:
        avisos.append("No s'ha identificat l'inici de l'apartat de pràctiques.")
    return segments


def comprova(ruta):
    import pypdfium2 as pdf

    avisos = []
    pagines = []
    with pdf.PdfDocument(ruta) as doc:
        for i in range(len(doc)):
            with closing(doc[i]) as pagina:
                pagines.append(llegeix_pagina(pagina, i + 1, avisos))
    segments = revisa_taula(pagines, avisos)
    minuts = sum(s["minuts"] for s in segments)
    previstos = 9 if pagines and pagines[0] and re.match(r"Mòdul 11\b", pagines[0][0]) else 8
    if len(segments) != previstos:
        avisos.append(f"Calen {previstos} segments. El recompte actual és de {len(segments)}.")
    if minuts != 120:
        avisos.append(f"La sessió ha de sumar 120 minuts. La durada calculada és de {minuts} min.")
    return {"fitxer": ruta.name, "pagines": len(pagines), "segments": segments,
            "minuts": minuts, "avisos": avisos}


def main():
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, add_help=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    grup = parser.add_argument_group("Arguments")
    grup.add_argument("fitxers", metavar="PDF", nargs="+", type=Path, help="Ruta de cada guia en PDF.")
    grup.add_argument("-h", "--help", "--ajuda", action="help", help="Mostra aquesta ajuda.")
    grup.add_argument("--json", action="store_true", help="Mostra el detall de cada segment en JSON.")
    args = parser.parse_args()
    try:
        import pypdfium2
    except ImportError:
        print('Instal·leu la dependència amb python -m pip install "pypdfium2>=5,<6"', file=sys.stderr)
        return 2

    resultats = []
    codi = 0
    for ruta in args.fitxers:
        try:
            resultat = comprova(ruta)
        except (OSError, ValueError, pypdfium2.PdfiumError) as exc:
            resultat = {"fitxer": ruta.name, "error": f"No s'ha pogut llegir el PDF ({type(exc).__name__})."}
            codi = 2
        else:
            if resultat["avisos"]:
                codi = max(codi, 1)
        resultats.append(resultat)

    if args.json:
        print(json.dumps(resultats, ensure_ascii=False, indent=2))
    else:
        for r in resultats:
            if "error" in r:
                print(f"{r['fitxer']}  {r['error']}")
                continue
            estat = "Reviseu els avisos següents." if r["avisos"] else "Sense avisos."
            pagines = "una pàgina" if r["pagines"] == 1 else f"{r['pagines']} pàgines"
            segments = "un segment" if len(r["segments"]) == 1 else f"{len(r['segments'])} segments"
            print(f"{r['fitxer']}  La guia té {pagines} i {segments}. "
                  f"La sessió suma {r['minuts']} min. {estat}")
            for avis in r["avisos"]:
                print(f"  - {avis}")
    return codi


if __name__ == "__main__":
    sys.exit(main())
