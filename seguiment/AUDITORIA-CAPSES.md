# Mida de les capses de text

[Registre](PROGRES-MODULS.md) | [123 capses per revisar](CAPSES-PRIORITATS.csv) | [Llibre d'estil](../llibre_d_estil_formacio_modular_cdd_ia_v4_13.md)

S'han contrastat 7.370 elements amb text de les 654 diapositives de les 14 presentacions amb els PDF exportats. S'hi inclouen 7.277 capses de text i 93 formes amb text. Les sis taules natives contenen 110 cel·les amb text, excloses del recompte de capses. L'auditoria no ha modificat les presentacions.

## Ordre de revisió

- **Límits del llenç.** A M1 D15 i D40 i a M9 D47, nou capses sobrepassen el límit en 30 px. A M10 D37 la diferència és de 4 px. Cal ajustar el contorn editable encara que el text es vegi sencer.
- **Alçada insuficient.** Comenceu per M7 D6, M6 D24 i M10 D12 i D36. El text mesurat supera la capsa entre 19 i 24 px. Reviseu el salt de línia i l'espai disponible abans de moure el bloc següent.
- **Interseccions.** A M5 D22, la capsa de "Valor afectat" envaeix la columna de "Decisió del centre". Ajusteu les amplades a les columnes. Una intersecció de capses no implica necessàriament que les lletres se superposin.
- **Plantilles comunes.** D2 i D5 acumulen 42 dels 123 avisos prioritaris. Reviseu la plantilla una vegada i preserveu les còpies comunes fins que s'hagi validat la solució.
- **Espai sobrant.** Manteniu els límits compartits de files i columnes. Reduïu les capses que dificulten seleccionar, moure o editar altres elements. No ajusteu automàticament totes les amplades a la llargada de la frase.

## Resultats

| Mòdul | Capses | Fora del llenç | Text fora | Intersecció | Altes | Amples | Diapositives amb algun dels tres primers avisos |
|---|---:|---:|---:|---:|---:|---:|---|
| M1 | 408 | 6 | 9 | 0 | 58 | 53 | 2, 5, 6, 8, 9, 15, 20, 35, 37, 40 |
| M2A | 490 | 0 | 7 | 4 | 64 | 74 | 2, 5, 15, 16, 19, 33, 36, 39 |
| M2B | 385 | 0 | 6 | 3 | 46 | 53 | 2, 5, 7, 21, 26, 31, 35 |
| M2C | 421 | 0 | 4 | 3 | 31 | 57 | 2, 5, 8, 9, 14, 24 |
| M3 | 699 | 0 | 9 | 1 | 140 | 74 | 2, 5, 31, 33, 52, 57 |
| M4A | 476 | 0 | 4 | 5 | 51 | 49 | 2, 5, 6, 8, 14, 21, 22, 27 |
| M4B | 489 | 0 | 5 | 3 | 57 | 47 | 2, 5, 6, 10, 23, 24, 34 |
| M5 | 464 | 0 | 3 | 4 | 64 | 49 | 2, 5, 8, 10, 22, 28 |
| M6 | 501 | 0 | 5 | 0 | 62 | 53 | 2, 5, 6, 24 |
| M7 | 543 | 0 | 5 | 3 | 46 | 76 | 2, 5, 6, 9, 24, 38 |
| M8 | 637 | 0 | 4 | 2 | 83 | 125 | 2, 5, 22, 43, 52 |
| M9 | 535 | 3 | 4 | 0 | 78 | 81 | 2, 5, 44, 47 |
| M10 | 585 | 1 | 5 | 12 | 72 | 60 | 2, 5, 8, 12, 30, 31, 32, 33, 34, 35, 36, 37, 40, 44, 45, 46 |
| M11 | 737 | 0 | 3 | 0 | 56 | 87 | 2, 5 |
| Total | 7370 | 10 | 73 | 40 | 908 | 938 |  |

## Mètode i límits

Coordenades sobre 1280 × 720 px, amb les transformacions dels grups aplicades. S'ha comparat cada text amb la posició dels caràcters corresponents al PDF. Els llindars següents serveixen per seleccionar candidats. No són noves dimensions obligatòries del llibre.

- Fora del llenç indica més d'1 px. Text fora indica més de 3 px entre el límit de la capsa i la mesura tipogràfica del PDF. La mètrica de la font pot incloure espai sense tinta.
- Intersecció indica que una capsa cobreix més del 60 % de la superfície de cadascun d'almenys tres caràcters d'un altre text. S'han exclòs les interseccions de simples marges buits.
- Altes indica almenys 48 px lliures i més del 55 % de l'alçada. Amples indica almenys 200 px lliures i més del 65 % de l'amplada. Aquests dos filtres s'apliquen a capses de text simples. Les categories es poden solapar.
- Les mesures assenyalen riscos d'edició. No acrediten retalls visibles ni substitueixen una comprovació en mode de presentació. Després dels ajustos, cal tornar a exportar i comprovar els salts, les fonts, els enllaços i l'alineació.
