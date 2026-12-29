# Mida de les capses de text

[Registre](PROGRES-MODULS.md) | [123 correccions prioritàries](CAPSES-PRIORITATS.csv) | [Tots els ajustos](CAPSES-REVISADES.csv) | [Llibre d'estil](../llibre_d_estil_formacio_modular_cdd_ia_v4_13.md)

## Resultat de la intervenció

S'han ajustat 1.590 capses en 534 diapositives de les 14 presentacions. La comprovació posterior cobreix els 7.370 elements amb text de les 654 diapositives. Els 438 fragments enllaçats mantenen les destinacions. S'han conservat la tipografia, els textos, les imatges i les sis taules natives.

| Control | Abans | Després |
|---|---:|---:|
| Capses fora del llenç | 10 | 0 |
| Text que supera la capsa segons la mètrica del PDF | 73 | 0 |
| Capses que envaeixen el text veí | 40 | 0 |
| Alçada potencialment excessiva | 908 | 0 |
| Amplada potencialment excessiva | 938 | 334 |

Les 334 amplades que superen el filtre es mantenen per conservar l'alineació o l'espai funcional de la composició. Hi ha 56 casos en les plantilles comunes, 69 en la franja superior i 209 en la resta del llenç. Per exemple, al M8 D9 els títols "Docent" i "Alumnat" conserven la mateixa amplada i el centre de cada columna. Al M8 D26 les etiquetes de les files mantenen una columna comuna. El filtre d'espai sobrant orienta la revisió i no és un límit obligatori.

## Dimensions per mòdul

Cada enllaç obre un mapa SVG amb les capses modificades. El traç discontinu correspon a la capsa original i el continu a la final. Les columnes d'amplada i alçada se solapen quan s'han ajustat totes dues dimensions.

| Mòdul | Diapositives modificades | Capses ajustades | Canvis d'amplada | Canvis d'alçada | Amplades conservades sobre el llindar |
|---|---:|---:|---:|---:|---:|
| [M1](capses/M1.svg) | 27 | 87 | 25 | 67 | 29 |
| [M2A](capses/M2A.svg) | 35 | 120 | 60 | 71 | 21 |
| [M2B](capses/M2B.svg) | 27 | 78 | 29 | 53 | 26 |
| [M2C](capses/M2C.svg) | 25 | 71 | 36 | 35 | 25 |
| [M3](capses/M3.svg) | 48 | 194 | 53 | 149 | 22 |
| [M4A](capses/M4A.svg) | 33 | 93 | 37 | 56 | 12 |
| [M4B](capses/M4B.svg) | 39 | 99 | 37 | 63 | 11 |
| [M5](capses/M5.svg) | 34 | 104 | 37 | 67 | 13 |
| [M6](capses/M6.svg) | 36 | 102 | 35 | 67 | 18 |
| [M7](capses/M7.svg) | 39 | 107 | 56 | 51 | 23 |
| [M8](capses/M8.svg) | 56 | 178 | 90 | 88 | 38 |
| [M9](capses/M9.svg) | 36 | 114 | 40 | 82 | 43 |
| [M10](capses/M10.svg) | 50 | 131 | 47 | 85 | 17 |
| [M11](capses/M11.svg) | 49 | 112 | 53 | 59 | 36 |
| Total | 534 | 1590 | 635 | 993 | 334 |

## Verificació

S'han tornat a llegir els elements natius i les transformacions dels grups. S'ha comparat la renderització dels PDF anteriors i posteriors. La revisió ha permès restaurar la línia de resposta del M11 D37 i evitar que el signe de percentatge del M4A D21 passés a la línia següent. Les D2 i D5 comparteixen la correcció a totes les còpies. No s'ha reduït cap cos de lletra.

Els 152 SVG de contingut afectats incorporen les dimensions finals de 294 capses a l'atribut `data-box` en l'ordre x, y, amplada i alçada, en píxels de referència. L'atribut `data-width` indica l'amplada útil del text. Els elements externs al gràfic, com els títols i les fonts, queden recollits als mapes i al CSV.

## Diagnosi prèvia

S'han contrastat 7.370 elements amb text de les 654 diapositives de les 14 presentacions amb els PDF exportats. S'hi inclouen 7.277 capses de text i 93 formes amb text. Les sis taules natives contenen 110 cel·les amb text, excloses del recompte de capses. L'auditoria no ha modificat les presentacions.

### Prioritats inicials

- **Límits del llenç.** A M1 D15 i D40 i a M9 D47, nou capses sobrepassen el límit en 30 px. A M10 D37 la diferència és de 4 px. Cal ajustar el contorn editable encara que el text es vegi sencer.
- **Alçada insuficient.** Comenceu per M7 D6, M6 D24 i M10 D12 i D36. El text mesurat supera la capsa entre 19 i 24 px. Reviseu el salt de línia i l'espai disponible abans de moure el bloc següent.
- **Interseccions.** A M5 D22, la capsa de "Valor afectat" envaeix la columna de "Decisió del centre". Ajusteu les amplades a les columnes. Una intersecció de capses no implica necessàriament que les lletres se superposin.
- **Plantilles comunes.** D2 i D5 acumulen 42 dels 123 avisos prioritaris. Reviseu la plantilla una vegada i preserveu les còpies comunes fins que s'hagi validat la solució.
- **Espai sobrant.** Manteniu els límits compartits de files i columnes. Reduïu les capses que dificulten seleccionar, moure o editar altres elements. No ajusteu automàticament totes les amplades a la llargada de la frase.

### Resultats inicials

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

### Mètode i límits

Coordenades sobre 1280 × 720 px, amb les transformacions dels grups aplicades. S'ha comparat cada text amb la posició dels caràcters corresponents al PDF. Els llindars següents serveixen per seleccionar candidats. No són noves dimensions obligatòries del llibre.

- Fora del llenç indica més d'1 px. Text fora indica més de 3 px entre el límit de la capsa i la mesura tipogràfica del PDF. La mètrica de la font pot incloure espai sense tinta.
- Intersecció indica que una capsa cobreix més del 60 % de la superfície de cadascun d'almenys tres caràcters d'un altre text. S'han exclòs les interseccions de simples marges buits.
- Altes indica almenys 48 px lliures i més del 55 % de l'alçada. Amples indica almenys 200 px lliures i més del 65 % de l'amplada. Aquests dos filtres s'apliquen a capses de text simples. Les categories es poden solapar.
- Les mesures assenyalen riscos d'edició. No acrediten retalls visibles ni substitueixen una comprovació en mode de presentació. Després dels ajustos, cal tornar a exportar i comprovar els salts, les fonts, els enllaços i l'alineació.
