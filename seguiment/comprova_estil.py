"""Comprova fonts SVG i, opcionalment, respostes locals de presentations.get."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

errors = []
prohibit = re.compile(r'[«»“”„‟—–]|(?<![lL])·|·(?![lL])')


def revisa(lloc, text):
    if prohibit.search(text or ''):
        errors.append(f"{lloc}: puntuació")


def elements(pagina):
    for e in pagina:
        yield e
        yield from elements(e.get('elementGroup', {}).get('children', []))


def presentacio(path):
    dades = json.loads(path.read_text(encoding="utf-8-sig"))
    slides = dades['slides']
    for i, pagina in enumerate(slides, 1):
        for e in elements(pagina.get('pageElements', [])):
            lloc = f"{path.name} D{i} {e['objectId']}"
            runs = [t['textRun'] for t in e.get('shape', {}).get('text', {}).get('textElements', []) if 'textRun' in t]
            text = ''.join(t.get('content', '') for t in runs).strip()
            if i == 2 and text == chr(8212):
                continue
            revisa(lloc, text)
            for k in ('title', 'description'):
                revisa(lloc, e.get(k))
            if i in (2, 5):
                continue
            for t in runs:
                if not t.get('content', '').strip():
                    continue
                estil = t.get('style', {})
                if estil.get('fontFamily') not in ('Inter', None):
                    errors.append(f"{lloc}: família")
                if estil.get('link') and not estil.get('underline'):
                    errors.append(f"{lloc}: enllaç sense subratllar")


def svg(path):
    for e in ET.parse(path).iter():
        if e.tag.split('}')[-1] in ('title', 'desc', 'text'):
            revisa(path.name, ''.join(e.itertext()))
        if e.get('font-family') not in ('Inter', None):
            errors.append(f"{path.name}: família")


if __name__ == '__main__':
    fonts = sorted(Path(__file__).parent.glob('M*/M*-D*.svg'))
    for path in fonts:
        svg(path)
    for path in sys.argv[1:]:
        presentacio(Path(path))
    print(f"{len(fonts)} SVG, {len(sys.argv)-1} presentacions, {len(errors)} incidències")
    for error in errors:
        print(error)
    sys.exit(bool(errors))
