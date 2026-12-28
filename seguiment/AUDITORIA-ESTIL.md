# Auditoria retroactiva del llibre d’estil v4.13

S’han revisat les 396 diapositives de les nou còpies de treball completades abans del M7. S’han conservat els identificadors i les edicions manuals. El M1, el M8 i el M9 de referència no formen part de la intervenció. Tampoc s’han editat els mòduls pendents.

## Resultat per mòdul

Les columnes de puntuació i Arial compten capses i fragments de format detectats abans de corregir. Les unions compten fragments consecutius incorporats a la capsa anterior. Els peus indiquen diapositives on s’ha integrat el matís o la consigna a la introducció. El recompte d’imatges inclou icones i exclou les peces de cantonada de 10 px sense significat propi. El nombre d’elements correspon als grups amb SVG.

| Mòdul | D | Puntuació | Arial | Unions | Peus | Imatges | Títols | Descripcions | SVG | Elements |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [M10](M10.md) | 52 | 33 | 0 | 40 | 0 | 73 | 73 | 73 | 12 | 354 |
| [M2A](M2A.md) | 42 | 50 | 25 | 53 | 0 | 60 | 60 | 60 | 17 | 503 |
| [M2B](M2B.md) | 37 | 22 | 13 | 25 | 4 | 61 | 61 | 61 | 13 | 358 |
| [M2C](M2C.md) | 39 | 39 | 4 | 49 | 4 | 62 | 62 | 62 | 16 | 486 |
| [M3](M3.md) | 59 | 25 | 86 | 59 | 10 | 67 | 67 | 67 | 21 | 523 |
| [M4A](M4A.md) | 38 | 21 | 27 | 44 | 13 | 48 | 48 | 48 | 18 | 736 |
| [M4B](M4B.md) | 42 | 28 | 23 | 55 | 18 | 53 | 53 | 53 | 22 | 979 |
| [M5](M5.md) | 42 | 23 | 13 | 82 | 15 | 60 | 60 | 60 | 20 | 893 |
| [M6](M6.md) | 45 | 64 | 21 | 114 | 15 | 58 | 58 | 58 | 24 | 772 |
| Total | 396 | 305 | 212 | 521 | 79 | 542 | 542 | 542 | 163 | 5604 |

## Criteris aplicats i comprovació

1. **Text i jerarquia (apartats 2, 4, 9, 14 i 18).** S’han detectat 300 capses amb cometes angulars i 8 amb cometes corbes. Tres contenien tots dos tipus. S’han adoptat cometes dobles rectes i s’ha reformulat una citació imbricada. Cap coincidència en la lectura final. Es conserva la ela geminada. La D2 fixa manté el signe de la llegenda original. S’ha restituït Inter, la jerarquia dels títols i els diferents cossos en paràgrafs amb formats combinats. A la D31 del M2C s’ha detectat i corregit un desbordament després de la substitució. Numeració visible a 12 pt en gris #666666 sobre blanc o #888888 sobre fosc fora de les peces comunes.
2. **Composició i contingut (1, 4, 5, 7, 10, 13, 14, 17, 18 i 22).** S’han unit les línies de text continu de les infografies i s’han conservat les files, les comparacions, les llegendes i els camps de resposta independents. S’ha retirat la franja de síntesi quan duplicava o completava el text inicial. Els passos ordinaris mantenen la lectura vertical. S’han eliminat set prefixos redundants de pràctica guiada. S’han contrastat els textos dels 163 SVG amb les formes editables. L’SVG conserva els fragments de línia dins d’un únic element de text quan cal per dibuixar-lo.
3. **Estructura comuna (17 a 24).** Les D2 i D5 són idèntiques a les de partida, descomptant les adreces temporals de les imatges. D5 amb vuit files i sense introducció. Nou índexs de quatre blocs amb 36 destinacions internes. Les pràctiques tenen el tractament neutre. Cap nota d’orador amb text. La declaració d’ús d’IA és la fixa del projecte. Convindrà que l’autoria en confirmi la vigència abans de distribuir la formació.
4. **Imatges i crèdits (6, 11, 15, 20, 22 i 23).** Dues icones d’activitat incorporades al M5, D20 i D21. Les 310 icones de capçalera mesurades a l’eix x=80 són de 32 × 32 px. S’han substituït noms de fitxer i descripcions genèriques de captures. Els títols i descripcions s’han comptat separadament. S’han regularitzat els marcs de fotos i captures a 0,75 pt en #D4D4D4, sense afegir marcs als logotips ni als distintius de llicència. A la D33 del M2A l’enllaç anterior retornava 404. La [nova fotografia d’Anil Jose Xavier](https://unsplash.com/photos/a-desk-with-a-pen-notebook-and-a-laptop-on-it-pu95Yl-Qp34) consta com a gratuïta amb llicència Unsplash. L’[inventari](UNSPLASH.csv) manté 43 identificadors únics.
5. **Llegibilitat, color i navegació (3, 8, 12, 15, 16 i 19).** Enllaços negres subratllats sobre fons clar i blancs subratllats sobre fosc. S’han revisat les sortides de Slides i les exportacions de les 396 pàgines, amb ampliacions puntuals i control geomètric de les caixes dels caràcters. El control de contrast següent mesura els accents de text sobre blanc. No certifica el contrast de tots els píxels de les captures.
6. **Lectura complementària.** S’ha lliurat localment un HTML en català per mòdul amb el text, les fonts, les descripcions i les diapositives desplegables. A Chrome, a 320 píxels CSS, amb text estàndard i al 200%, no s’ha detectat desplaçament horitzontal. S’han comprovat les àncores, el salt al contingut amb teclat i la visibilitat del focus. Es manté fora del repositori públic perquè conté enllaços de treball.

## Contrast de text sobre blanc

- M10 #578016 (4.66:1), #15803d (5.02:1), #0e7c80 (4.98:1)
- M2A #2563eb (5.17:1), #3730a3 (9.93:1), #0f766e (5.47:1)
- M2B #1d4ed8 (6.70:1), #0f766e (5.47:1)
- M2C #0369a1 (5.93:1), #3730a3 (9.93:1)
- M3 #075985 (7.56:1), #4338ca (7.90:1), #0e7490 (5.36:1)
- M4A #6d28d9 (7.10:1), #a21caf (6.32:1), #be185d (6.04:1)
- M4B #a21caf (6.32:1), #581c87 (10.88:1), #9d174d (7.88:1)
- M5 #c026d3 (4.71:1), #6d28d9 (7.10:1), #881337 (9.57:1)
- M6 #b45309 (5.02:1), #9a3412 (7.31:1), #be123c (6.29:1)

## Verificació dels enllaços

S’han revisat 156 destinacions úniques. S’han obert els tres documents de Drive. De les 153 adreces públiques, 140 van respondre amb HTTP 200 i l’autor ha confirmat manualment les dotze de la llista següent. Els codis reflecteixen la prova automàtica inicial.

A la D16 del M4B s’ha canviat l’enllaç de Nature per la [fitxa de PubMed](https://pubmed.ncbi.nlm.nih.gov/39838050/). Europe PMC confirma que el PMID 39838050 correspon al DOI 10.1038/d41586-025-00068-5. El crèdit de la revista es conserva.

### Dotze destinacions confirmades per l’autor

- [raco.cat](https://raco.cat/) HTTP 403
- [www.nfer.ac.uk](https://www.nfer.ac.uk/publications/lesson-planning-using-ai-lesson-assistant-aila-a-teacher-choices-trial/) HTTP 403
- [www.sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S2666920X2500178X) HTTP 403
- [eur-lex.europa.eu](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02024R1689-20260727) HTTP 202
- [www.science.org](https://www.science.org/doi/10.1126/science.aaf2654) HTTP 403
- [termcat.cat](https://termcat.cat/ca/diccionaris-en-linia/347) HTTP 401
- [www.washingtonpost.com](https://www.washingtonpost.com/technology/interactive/2023/ai-generated-images-bias-racism-sexism-stereotypes/) sense resposta
- [www.bloomberg.com](https://www.bloomberg.com/graphics/2023-generative-ai-bias/) HTTP 403
- [www.termcat.cat](https://www.termcat.cat/ca/diccionaris-en-linia/347/fitxa/NDg3NDU0OA%3D%3D) HTTP 401
- [www.termcat.cat](https://www.termcat.cat/ca/cercaterm/fitxa/NTA4NTkyMA%3D%3D) HTTP 403
- [doi.org](https://doi.org/10.1080/00405841.2019.1702393) HTTP 403
- [www.tandfonline.com](https://www.tandfonline.com/doi/abs/10.1080/00405841.2019.1702393) HTTP 403

## Comprovacions pendents

Falten les proves amb lector de pantalla real, l’ordre anunciat dels grups, el recorregut complet de teclat al visor de Slides i la projecció física. Les captures i imatges de tercers es mantenen com a documentació, sense alterar-ne el text incrustat. Les comprovacions automàtiques no validen per si soles la comprensió del material.

## Abans del següent lliurament

- Llegiu les 24 seccions del [llibre vigent](../llibre_d_estil_formacio_modular_cdd_ia_v4_13.md), respectant les esmenes i els criteris posteriors de l’autoria.
- Prepareu el disseny SVG i llegiu-lo abans de convertir-lo. Utilitzeu un sol element per paràgraf, cometes rectes, guions curts, Inter i cap punt volat com a separador.
- Executeu `python seguiment/comprova_estil.py` sobre el repositori. Podeu afegir fitxers JSON locals de presentacions de Slides com a arguments. No els publiqueu al repositori. L’script comprova puntuació, família tipogràfica i subratllat. Completeu la resta del control amb la llista anterior.
- Torneu a llegir la còpia vigent i contrasteu els SVG amb les formes. Renderitzeu totes les diapositives i repetiu la prova després de cada correcció. Documenteu els límits abans de marcar el mòdul com a revisat.

El M7 continua pendent a la D1 de 44.
