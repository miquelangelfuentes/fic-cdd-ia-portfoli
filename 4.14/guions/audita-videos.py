"""Valida cada aparició i publica les dues galeries estàtiques. Python 3.10+."""
import argparse
import sys
from base64 import b64encode
import csv
import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '4.14'))
from navegacio import navigation

BASE = '4.14/guions'
REGISTER = BASE + '/recursos-videos.csv'
MODULES = 'M1 M2A M2B M2C M3 M4A M4B M5 M6 M7 M8 M9A M9B M10 M11'.split()
# Només hi entren les maquetes contrastades amb els fotogrames i els crèdits.
REVIEWED = {'M1', 'M2A', 'M2B', 'M2C', 'M3', 'M4A', 'M4B', 'M5', 'M6', 'M7', 'M8', 'M9A', 'M9B', 'M10', 'M11'}
GITHUB = 'https://github.com/miquelangelfuentes/fic-cdd-ia-portfoli/blob/main/'
FORBIDDEN = re.compile(r'(?<![a-z])star(?!t)|sparkl|asterisk|estrella|espurna|[★☆✨⭐🌟✦✧💫]', re.I)


def rows(path):
    with (ROOT / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def inventory():
    assets = {}
    for r in rows('4.14/imatges/fotografies.csv'):
        if r['Estat'] != 'Vigent':
            continue
        key = r['ID d’Unsplash']
        assets['unsplash', key] = (
            f'4.14/miniatures/unsplash/{key}.webp', r['Títol accessible de la fotografia'],
            r['Crèdit'], r['Fotografia'], r['Mòdul'], r['Diapositiva actual'])
    for r in rows(BASE + '/fotografies-videos.csv'):
        key = r['ID d’Unsplash']
        if ('unsplash', key) in assets:
            raise ValueError(f'La fotografia {key} ja figura al catàleg')
        assets['unsplash', key] = (
            BASE + '/fotos/' + key + '.webp', r['Títol accessible de la fotografia'],
            r['Crèdit'], r['Fotografia'], 'Triada per al vídeo', '')
    for r in rows('4.14/imatges/recursos.csv'):
        assets['imatge', r['Identificador']] = (
            r['Miniatura'], r['Descripció'], r['Títol'], r['Diapositiva de Google'],
            r['Mòdul'], r['Diapositiva'])
    for r in rows(BASE + '/dibuixos-videos.csv'):
        key = ('imatge', r['id'])
        if key in assets:
            raise ValueError(f"Identificador de dibuix repetit: {r['id']}")
        assets[key] = (r['svg'], r['descripcio'], r['credit'], r['referencia'],
                       r['modul'], r['diapositiva'])
    for r in rows('seguiment/ICONES-LUCIDE.csv'):
        assets['lucide', r['Icona Lucide']] = (
            'seguiment/' + r['SVG'], r['Text alternatiu'], r['Color'],
            r['Diapositiva de Google'], r['Mòdul'], r['Diapositiva'])
    assets['lucide', 'mail-warning'] = (
        BASE+'/lucide/mail-warning.svg', 'El filtre avisa que el missatge pot ser correu brossa.',
        '#0277B5', 'https://lucide.dev/icons/mail-warning', 'Lucide', '')
    for r in rows('seguiment/ICONES-LUCIDE-RETIRADES.csv'):
        assets.pop(('lucide', r['Icona Lucide']), None)
    for r in rows('4.14/imatges/retirades.csv'):
        assets.pop(('unsplash', r['ID d’Unsplash']), None)
    for r in rows(BASE + '/fotografies-retirades-videos.csv'):
        assets.pop(('unsplash', r['ID d’Unsplash']), None)
    return assets


def signature(path):
    # Per als SVG, s’ignoren el color, la mida i les metadades del fitxer.
    if path.suffix != '.svg':
        return path.read_bytes()
    shapes = []
    for element in ElementTree.parse(path).iter():
        tag = element.tag.rsplit('}', 1)[-1]
        if tag in ('svg', 'title', 'desc', 'g'):
            continue
        attrs = tuple(sorted((k, ' '.join(v.split())) for k, v in element.attrib.items()
                             if k not in ('id', 'class', 'fill', 'stroke', 'stroke-width')))
        shapes.append((tag, attrs))
    if not shapes:
        raise ValueError(f'No hi ha traçats a {path.name}')
    return tuple(sorted(shapes))


def validate(records):
    sources = inventory()
    seen, signatures, errors = {}, {}, []
    for n, r in enumerate(records, 2):
        mod, scene, start = r['modul'], r['escena'], r['inici']
        kind, key = r['tipus'], r['id']
        where = f"Fila {n} · {mod}, escena {scene} ({key})"
        if mod not in MODULES or not re.fullmatch('[1-9][0-9]*', scene) or not re.fullmatch(r'\d{2}:[0-5]\d\.\d{3}', start):
            errors.append(f'{where}. Reviseu el mòdul, l’escena i el temps.')
        if r.get('revisio_visual') != 'sí' or not r['funcio'].strip() or None in r:
            errors.append(f'{where}. Cal revisar la imatge i descriure què explica.')
        if (kind == 'lucide' and FORBIDDEN.search(key)) or re.search(r'(?i)\b(?:estrell\w*|espurn\w*|sparkles?|stars?)\b|[★☆✨⭐🌟✦✧💫]', r['funcio']):
            errors.append(f'{where}. Es prohibeixen les estrelles i les espurnes sense excepcions.')
            continue
        if (kind, key) in seen:
            errors.append(f'{where}. El recurs ja apareix a {seen[kind, key]}.')
            continue
        seen[kind, key] = where
        if (kind, key) not in sources:
            errors.append(f'{where}. El recurs no figura a l’inventari vigent o s’ha retirat.')
            continue
        src, alt, credit, url, origin, slide = sources[kind, key]
        path = ROOT / src
        if not path.is_file() or ROOT not in path.resolve().parents:
            errors.append(f'{where}. Falta el fitxer {src}.')
            continue
        if kind == 'lucide' and FORBIDDEN.search(path.stem):
            errors.append(f'{where}. El fitxer conté un nom prohibit.')
            continue
        sig = signature(path)
        if sig in signatures:
            errors.append(f'{where}. El mateix dibuix o fitxer ja apareix a {signatures[sig]}.')
        signatures[sig] = where
        r.update(src=src, alt=alt, credit=credit, url=url, source=f'{origin} D{slide}' if slide else origin)
    # La fotografia només admet una icona per remarcar la idea principal.
    photos = {(r['modul'], r['escena']) for r in records if r['tipus'] == 'unsplash'}
    for module, scene in sorted(photos):
        icons = [r['id'] for r in records if r['tipus'] == 'lucide'
                 and (r['modul'], r['escena']) == (module, scene)]
        if len(icons) > 1:
            errors.append(f"{module}, escena {scene}. Amb fotografia només hi pot haver una icona Lucide.")
    # El registre indica quins dibuixos expliquen una acció. Cada escena compta una vegada.
    for mod in sorted(REVIEWED):
        scenes = set()
        for r in records:
            if r['modul'] != mod:
                continue
            if r.get('accio_svg') == 'sí':
                if r['tipus'] != 'imatge' or not r.get('src', '').endswith('.svg'):
                    errors.append(f"{mod}. {r['id']} ha de ser una il·lustració SVG.")
                else:
                    scenes.add(r['escena'])
            elif r.get('accio_svg') != 'no':
                errors.append(f"{mod}. Indiqueu si {r['id']} mostra una acció SVG.")
        if len(scenes) < 3:
            errors.append(f'{mod}. Calen accions SVG en tres escenes diferents. Se n’han registrat {len(scenes)}.')
    if errors:
        raise ValueError('\n'.join(errors))
    return sorted(records, key=lambda r: (MODULES.index(r['modul']), r['inici']))


# Accent de l’escena del vídeo. Els traçats i l’enllaç provenen de la font 4.14.
ACCENTS = {
    'M11': {2: '#6D28D9', 4: '#6D28D9', 5: '#48675F', 7: '#881337', 9: '#881337', 11: '#881337', 12: '#881337'},
    'M10': {2: '#465C78', 4: '#465C78', 5: '#465C78', 6: '#15803D', 8: '#15803D', 10: '#0E7C80', 11: '#0E7C80', 12: '#0E7C80'},
    'M9B': {2: '#065F46', 3: '#065F46', 5: '#065F46', 7: '#1D4ED8', 8: '#1D4ED8', 9: '#0E7490', 10: '#0E7490', 11: '#0E7490'},
    'M1': {2: '#0277B5', 8: '#3730A3', 9: '#3730A3'},
    'M9A': {2: '#065F46', 4: '#065F46', 7: '#1D4ED8', 8: '#0E7490', 10: '#0E7490', 11: '#0E7490', 12: '#0E7490'},
    'M8': {2: '#DC2626', 3: '#DC2626', 5: '#DC2626', 7: '#991B1B', 9: '#991B1B', 10: '#B45309', 11: '#B45309', 12: '#B45309'},
    'M7': {2: '#B35B05', 4: '#B35B05', 5: '#B35B05', 8: '#C2410C', 9: '#C2410C', 10: '#9F1239', 11: '#9F1239'},
    'M6': {2: '#B45309', 7: '#BE123C', 9: '#BE123C', 11: '#BE123C', 3: '#B45309', 6: '#9A3412', 10: '#BE123C'},
    'M5': {6: '#6D28D9', 7: '#881337', 8: '#881337', 9: '#881337', 10: '#881337', 11: '#881337'},
    'M4A': {3: '#6D28D9', 2: '#6D28D9', 6: '#A21CAF', 8: '#BE185D', 9: '#BE185D', 10: '#BE185D'},
    'M4B': {2: '#A21CAF', 6: '#581C87', 11: '#9D174D', 12: '#9D174D', 4: '#A21CAF', 5: '#581C87', 8: '#9D174D', 10: '#9D174D'},
    'M3': {4: '#075985', 11: '#4338CA', 6: '#0E7490', 7: '#0E7490', 8: '#0E7490', 9: '#0E7490', 10: '#4338CA'},
    'M2A': {2: '#2563EB', 7: '#0F766E', 3: '#2563EB', 5: '#3730A3', 6: '#0F766E'},
    'M2C': {9: '#3730A3', 3: '#0369A1', 4: '#0369A1', 5: '#0369A1', 7: '#3730A3'},
    'M2B': {4: '#1D4ED8', 6: '#0F766E', 9: '#0F766E', 10: '#0F766E', 3: '#1D4ED8', 5: '#1D4ED8', 7: '#0F766E', 8: '#0F766E'},
}


def lucide_preview(record):
    color = ACCENTS[record['modul']][int(record['escena'])]
    if isinstance(color, dict):
        color = color[record['id']]
    original = (ROOT / record['src']).read_text(encoding='utf-8')
    paths = original.split('</desc>')[1].split('</svg>')[0].strip()
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 24 24" '
           f'stroke="{color}" stroke-width="1.375" fill="none" stroke-linecap="round" '
           f'stroke-linejoin="round">{paths}</svg>')
    return color, 'data:image/svg+xml;base64,' + b64encode(svg.encode()).decode('ascii')


def card(record):
    r = {k: escape(v) for k, v in record.items()}
    icon = r['tipus'] == 'lucide'
    photo = r['tipus'] == 'unsplash'
    name = 'Lucide' if icon else ('Unsplash' if photo else 'Imatge')
    drawing = not icon and r['src'].endswith('.svg')
    source = 'Diapositiva de referència' if drawing else ('Fotografia original' if photo else 'Diapositiva original')
    if icon and r['source']=='Lucide':
        source = 'Icona original'
    description = r['funcio'] if icon else r['alt']
    label = r['id'] if icon else r['credit']
    note, preview = lucide_preview(record) if icon else (r['id'], r['src'])
    link = 'Obriu l’SVG original' if icon or drawing else 'Obriu la miniatura'
    if r['accio_svg'] == 'sí':
        name_label = 'Animació SVG'
    else:
        name_label = name
    time = r['inici'].replace('.', ',')
    return f'''<article data-module="{r['modul']}" data-id="{r['id']}" data-scene="{r['escena']}" data-time="{r['inici']}" data-kind="{name}">
<a class="preview" href="{r['src']}" aria-label="{link} de {r['id']}"><img src="{preview}" alt="{description}"></a>
<div class="meta"><a href="./guions.html#{r['modul']}">{r['modul']} · Escena {r['escena']}</a><span>{time}</span></div>
<h2>{label}</h2><p class="use">{r['funcio']}</p>
<p class="identity">{name_label} · <code>{note}</code></p>
<div class="bar"><a href="{r['url']}">{source}</a><span>{r['source']}</span></div>
</article>'''


def page(records, icons):
    selected = [r for r in records if (r['tipus'] == 'lucide') == icons]
    title = 'Icones Lucide dels vídeos' if icons else 'Imatges dels vídeos'
    mode = 'icons' if icons else 'photos'
    rule = ('Cada icona es pot fer servir una sola vegada en tota la sèrie. Queden prohibides les estrelles i les espurnes, inclosa la icona <code>user-star</code>.' if icons else
            'Cada imatge es pot fer servir una sola vegada en tota la sèrie, encara que en canviï el retall. Les fotografies han de ser gratuïtes, d’Unsplash i sense cares visibles.')
    query = 'Nom Lucide, escena o funció' if icons else 'Autoria, ID d’Unsplash o escena'
    license_url = './seguiment/lucide/LICENSE.txt' if icons else 'https://unsplash.com/license'
    license_name = 'Lucide' if icons else 'Unsplash'
    options = ''.join(f'<option>{m}</option>' for m in MODULES)
    reviewed = ', '.join(m for m in MODULES if m in REVIEWED)
    pending = ', '.join(m for m in MODULES if m not in REVIEWED)
    status = f'<p>Encara cal revisar els muntatges de {pending}.</p>' if pending else ''
    cards = '\n'.join(card(r) for r in selected)
    nav = navigation('icones-videos.html' if icons else 'imatges-videos.html')
    return f'''<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Formació modular CDD-IA</title>
<link rel="icon" type="image/svg+xml" href="./favicon.svg">
<link rel="stylesheet" href="./4.14/galeria.css">
<link rel="stylesheet" href="./{BASE}/auditoria-videos.css">
<script defer src="./{BASE}/auditoria-videos.js"></script>
</head>
<body class="{mode}">
<a class="jump" href="#main">Aneu al contingut</a>
{nav}
<main id="main" class="wrap">
<p class="ref">Auditoria dels vídeos introductoris · 4.14</p>
<h1>{title}</h1>
<p id="lead">{rule}</p>
<section class="coverage" aria-label="Abast de l’auditoria" data-reviewed="{','.join(sorted(REVIEWED))}">
<p><strong>S’han revisat {len(REVIEWED)} dels {len(MODULES)} mòduls</strong> ({reviewed}). Cap recurs repetit al registre.</p>
{status}
</section>
<form class="filters" hidden>
<label>Cerca<input type="search" id="q" placeholder="{query}" autocomplete="off"></label>
<label>Mòdul<select id="module"><option value="">Tots els mòduls</option>{options}</select></label>
<button class="reset" type="reset">Netegeu els filtres</button>
</form>
<div class="count"><strong role="status" id="count">{len(selected)} recursos registrats</strong>
<button hidden id="export" type="button">Descarregueu la selecció en CSV</button></div>
<div id="items">
{cards}
</div>
<p id="empty" hidden></p>
<p id="note">El temps indica quan comença l’entrada del recurs. La referència inferior indica d’on prové cada recurs. El logotip institucional es manté al final de tots els vídeos i queda fora del recompte.</p>
</main>
<footer><div class="wrap">
<a href="{GITHUB}{BASE}/Llibre-estil-videos-4.14.md">Llibre d’estil dels vídeos</a>
<a href="./{REGISTER}" download>Registre complet en CSV</a>
<a href="{license_url}">Llicència de {license_name}</a>
<a href="./{'icones' if icons else 'imatges'}.html">Consulteu la galeria de les presentacions</a>
</div></footer>
</body></html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Comprova les pàgines sense escriure-les')
    args = parser.parse_args()
    records = validate(rows(REGISTER))
    for icons, name in enumerate(('imatges-videos.html', 'icones-videos.html')):
        path = ROOT / name
        html = page(records, bool(icons))
        if args.check:
            if not path.exists() or path.read_text(encoding='utf8') != html:
                raise SystemExit(f'Cal regenerar {name}.')
        else:
            path.write_text(html, encoding='utf8', newline='\n')
        print(name, html.count('<article '), 'recursos')


if __name__ == '__main__':
    try:
        main()
    except ValueError as exc:
        raise SystemExit(str(exc))
