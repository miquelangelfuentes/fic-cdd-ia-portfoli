"""Actualitza la capçalera compartida de les pàgines estàtiques. Admet --check."""
from html import escape
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    'Mòduls': [
        ('index.html#moduls', 'Vista general'),
        ('index.html', 'Visor de mòdul'),
        ('index.html#directori', 'Directori 4.14'),
        ('practiques.html', 'Pràctiques'),
        ('idees-clau.html', 'Idees clau'),
    ],
    'Presentacions': [
        ('imatges.html', 'Imatges de les presentacions'),
        ('icones.html', 'Icones Lucide de les presentacions'),
        ('index.html#composicions', 'Composicions'),
        ('index.html#criteris', 'Criteris de disseny'),
    ],
    'Vídeos': [
        ('videos.html', 'Vídeos a YouTube'),
        ('guions.html', 'Guions i locucions'),
        ('storyboards.html', 'Guions gràfics'),
        ('imatges-videos.html', 'Imatges dels vídeos'),
        ('icones-videos.html', 'Icones dels vídeos'),
    ],
    'Disseny i revisió': [
        ('index.html#paleta', 'Paleta i contrast'),
        ('4.14/contrast.html', 'Contrast dels colors'),
        ('index.html#flux', 'Flux de treball'),
        ('index.html#verificacio', 'Verificació'),
    ],
}
QUICK = [('index.html', 'Portfoli'), ('index.html#directori', 'Directori 4.14'),
         ('practiques.html', 'Pràctiques'), ('idees-clau.html', 'Idees clau'),
         ('guions.html', 'Guions'), ('videos.html', 'Vídeos')]


def navigation(page):
    prefix = '../' * page.count('/') or './'

    def link(path, label):
        current = ' aria-current="page"' if path == page else ''
        return f'<a href="{prefix}{path}" data-path="{path}"{current}>{escape(label)}</a>'

    quick = ''.join(link(*pair) for pair in QUICK)
    groups = []
    for name, items in GROUPS.items():
        anchors = ''.join(link(*pair) for pair in items)
        groups.append(f'<div><strong>{name}</strong>{anchors}</div>')
    return f'''<!-- navegacio -->
<link rel="stylesheet" href="{prefix}4.14/navegacio.css">
<script defer src="{prefix}4.14/navegacio.js"></script>
<nav id="fic-nav" aria-label="Navegació del portfoli">
<div class="fic-row">
<a class="fic-brand" href="{prefix}index.html">Formació modular CDD-IA</a>
<div class="fic-quick">{quick}</div>
<details><summary>Índex</summary><div class="fic-map">
{chr(10).join(groups)}
</div></details>
</div>
</nav>
<!-- /navegacio -->'''


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    pages = {url.split('#')[0] for group in GROUPS.values() for url, _ in group}
    for page in sorted(pages):
        path = ROOT / page
        src = path.read_text(encoding='utf-8')
        updated, count = re.subn(r'<!-- navegacio -->.*?<!-- /navegacio -->',
                                 navigation(page), src, flags=re.S)
        if count != 1:
            raise SystemExit(f'{page} requereix una capçalera.')
        if updated != src:
            if args.check:
                raise SystemExit(f'Cal actualitzar {page}.')
            path.write_text(updated, encoding='utf-8')
    print(f'S’han comprovat les capçaleres de {len(pages)} pàgines.')
