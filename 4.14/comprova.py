#!/usr/bin/env python3
"""Comprova localment els inventaris de la FIC 4.14. Requereix Python 3.10+."""
import argparse
import csv
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "4.14"
LOG = ROOT / "seguiment"


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def gallery(file):
    html = (ROOT / file).read_text(encoding="utf-8")
    data = html.split('<script id="data" type="application/json">', 1)[1].split('</script>', 1)[0]
    return json.loads(data)["rows"]


def check(args):
    errors = []

    def require(test, message):
        if not test:
            errors.append(message)

    slides = table(BASE / "diapositives.csv")
    where = {(v["Mòdul"], int(v["Diapositiva actual"])): v for v in slides}
    require(len(where) == len(slides), "Hi ha diapositives duplicades.")
    links = {s["Diapositiva de Google"] for s in slides}
    require(len(links) == len(slides), "Hi ha enllaços de diapositiva repetits.")
    packages = load(BASE / "materials.json")
    refs = load(BASE / "guies/Patro-guies-4.14.json")
    terms = table(BASE / "guies/termes.csv")
    require(set(packages) == set(refs) == {m for m, n in where}, "Els mòduls no coincideixen.")
    require(len({t["Terme"].casefold() for t in terms}) == len(terms), "Reviseu els termes repetits.")
    for m, item in packages.items():
        numbers = sorted(n for mod, n in where if mod == m)
        require(numbers == list(range(1, len(numbers) + 1)), f"{m} té un salt en la numeració.")
        require(sum(t["Mòdul"] == m for t in terms) == 10, f"Reviseu els termes del {m}.")
        require("Inici.txt" in item["fitxers"], f"{m} no inclou Inici.txt.")
        if args.paquets:
            file = args.paquets / item["nom"]
            if not file.is_file():
                file = args.paquets / (m + ".zip")
            if not file.is_file():
                errors.append(f"Falta el ZIP del {m}.")
                continue
            require(hashlib.sha256(file.read_bytes()).hexdigest() == item["sha256"],
                    f"Ha canviat el ZIP del {m}.")
            with zipfile.ZipFile(file) as z:
                require(sorted(z.namelist()) == sorted(item["fitxers"]), f"Reviseu els fitxers del {m}.")

    icons = table(LOG / "ICONES-LUCIDE.csv")
    old = {r["Icona Lucide"] for r in table(LOG / "ICONES-LUCIDE-RETIRADES.csv")}
    reserved = {v["slug"] for v in load(ROOT / "icones-funcionals/pack.json")["icons"]}
    used = {}
    banned = re.compile(r"(?:^|-)(?:stars?|sparkles?)(?:-|$)")
    for r in icons:
        name = r["Icona Lucide"]
        m, n = r["Mòdul"], int(r["Diapositiva"])
        place = f"{m} D{n}"
        require(name not in used, f"{name} es repeteix a {place}.")
        require(name not in reserved | old, f"{name} està reservada o retirada.")
        require(name == "user-star" or not banned.search(name), f"{name} conté estrelles o espurnes.")
        used[name] = place
        target = where.get((m, n), {})
        require(target.get("Diapositiva de Google") == r["Diapositiva de Google"], f"Reviseu {place}.")
        require(name in target.get("Icones Lucide", "").split(", "), f"Falta {name} al mapa de {place}.")
        require(r["Text alternatiu"].strip(), f"Falta la descripció de {name}.")
        icon = ElementTree.parse(LOG / r["SVG"]).getroot()
        require(icon.get("stroke", "").upper() == r["Color"].upper(), f"Reviseu el color de {name}.")
    require(used.get("user-star") == "M9A D6", "Reviseu l’excepció de user-star a M9A D6.")
    if args.icona:
        name = args.icona.strip().lower()
        if name in used:
            errors.append(f"{name} ja apareix a {used[name]}.")
        elif banned.search(name) or name in reserved | old:
            errors.append(f"{name} és un nom prohibit, reservat o retirat.")
        else:
            print("Cap coincidència pel nom. Compareu el dibuix amb els traçats i les variants.")
    photos = table(BASE / "imatges/fotografies.csv")
    active = [r for r in photos if r["Estat"] == "Vigent"]
    ids = {x["ID d’Unsplash"] for x in active}
    require(len(ids) == len(active), "S’ha repetit una fotografia.")
    require(not ids.intersection(r["ID d’Unsplash"] for r in table(BASE / "imatges/retirades.csv")),
            "Una fotografia retirada figura a la galeria.")
    resources = table(BASE / "imatges/recursos.csv")
    for r in resources:
        require(r["Diapositiva de Google"] in links, "Falta la diapositiva de " + r["Identificador"])
    ig, pg = gallery("icones.html"), gallery("imatges.html")
    for group, category, expected in [
        (ig, "contingut", set(used)), (ig, "retirades", old), (ig, "funcionals", reserved),
        (pg, "unsplash", ids), (pg, "retirades", {r["ID d’Unsplash"] for r in table(BASE / "imatges/retirades.csv")}),
        *[(pg, tp, {r["Identificador"] for r in resources if r["Tipus"] == tp}) for tp in ("captures", "altres")]
    ]:
        actual = [r["id"] for r in group if r["type"] == category]
        require(set(actual) == expected and len(actual) == len(expected), "Reviseu la categoria " + category)
    for r in ig + pg:
        for field in ("src", "serie"):
            if field in r:
                require((ROOT / r[field]).is_file(), "Falta " + r[field])
        for url in ([r["slide"]] if r.get("slide") else []) + [u["url"] for u in r.get("uses", [])]:
            require(url in links, "Reviseu la ubicació de " + r["id"])
    print(f"{len(slides)} diapositives, {len(icons)} icones de contingut i {len(terms)} termes.")
    counts = Counter(r["type"] for r in pg)
    print(f"{len(ids)} fotografies, {counts['captures']} captures i {counts['altres']} altres imatges.")
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--paquets", type=Path, help="Carpeta local amb els ZIP dels mòduls.")
    cli.add_argument("--icona", help="Nom de Lucide que es vol incorporar.")
    try:
        sys.exit(check(cli.parse_args()))
    except (OSError, ValueError, KeyError, IndexError, zipfile.BadZipFile, ElementTree.ParseError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)

