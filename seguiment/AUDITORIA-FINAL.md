# Auditoria final de les 14 presentacions CDD-IA

[Registre de progrés](PROGRES-MODULS.md) | [Llibre d’estil v4.13](../llibre_d_estil_formacio_modular_cdd_ia_v4_13.md) | [Matriu cromàtica](../objectius-v4.8.json)

**Revisió posterior.** [Icones Lucide i numeració](ICONES-LUCIDE.md) i [auditoria de capses de text](AUDITORIA-CAPSES.md). A M8 D26 la icona whole-word substitueix el fragment subratllat de la primera revisió.

## Tancament de les correccions inicials

S’han modificat 83 diapositives de set presentacions. Els gràfics s’han preparat en SVG i s’han convertit a formes editables de Google Slides. Les captures originals es conserven.

| Presentació | Canvis aplicats |
|---|---|
| M1 | Màscares editables de radi aproximat de 8 px sobre les captures de [D12](retocs/M1-D12.svg) i [D22](retocs/M1-D22.svg). S’ha conservat la vora grisa d’1 px. |
| [M4A](M4A.md) | D20 mostra els tres vianants des de dalt, al pas de zebra. |
| [M4B](M4B.md) | D25 varia l’alçada, la indumentària i la postura de les persones que passegen un gos. |
| [M5](M5.md) | D18 identifica empresa, veïnat i ajuntament. D20 relaciona la consulta familiar amb la revisió. D21 mostra els documents que passen a la revisió externa. |
| [M6](M6.md) | D9 mostra petjades i sol. D13 situa el punt d’observació i la protecció del parterre. D19 diferencia les converses amb fitxes numerades. D28 contrasta l’horari amb la tria de recorregut. D29 representa comparació, repetició i pluja. D31 diferencia objectiu, recompte i canvi de trajecte. |
| M8 | S’han ajustat 55 números i afegit el 59. S’han conservat D2 i D5. S’han refet 40 contenidors en 13 diapositives, incloses les tres capes de [D51](retocs/M8-D51.svg). A [D26](retocs/M8-D26.svg) el llibre queda a la capçalera i el fragment subratllat identifica el vocabulari. D24 i D54 tenen títols accessibles. |
| [M11](M11.md) | D23, D25, D33, D34 i D38 recuperen l’accent #C026D3. Les dotze consignes de tancament passen a la introducció. Es mantenen les declaracions MMM i les decisions independents sobre la carpeta personal i l’estratègia digital del centre. |

Els 30 ninots de les 11 diapositives s’han substituït. Les captures dels tres M2 i de M9 D21, D22 i D24 ja mostraven marc. S’han mantingut els patrons de comparació del M2B i les excepcions funcionals descrites a continuació.

**Comprovació posterior.** S’han tornat a llegir i exportar les set presentacions modificades. Es conserven les destinacions dels enllaços de text. El control de límits dels PDF no ha generat alertes. El comprovador d’estil ha retornat zero incidències en 14 presentacions i 227 SVG de contingut. Els [16 SVG de retoc](retocs) representen només les peces que se superposen o substitueixen els fons, sense reproduir la diapositiva completa.

## Diagnosi anterior als retocs

## Intervencions prioritàries

| Prioritat | On | Què s’ha observat | Què convé fer |
|---|---|---|---|
| Alta | M8 D26 | El llibre obert de Lucide identifica el marc conceptual a la capçalera i es repeteix com a il·lustració a la primera fila. | Reservar la icona per a la capçalera. A la fila, mostrar un fragment amb una expressió destacada. |
| Alta | M8 D3, D4 i D6 a D58 | 55 números de 10 pt en gris `#555555`. A la D59 no hi ha el número final. | Unificar la numeració en Inter 12 pt i `#666666` sobre blanc. Afegir el 59 en `#888888` sobre fosc. Respectar D2 i D5. |
| Alta | M11 D23, D25, D33, D34 i D38 | Els gràfics tenen l’accent `#A21CAF`. Al segon objectiu li correspon `#C026D3`. | Aplicar el color de la matriu als elements d’autoria pròpia, inclosos els SVG. Conservar les etiquetes MMM i les imatges originals. |
| Alta | M8 D8, D9, D12, D16, D18, D23, D31, D32, D39, D40, D45, D51 i D52 | 40 rectangles arrodonits grans amb proporcions diferents. El radi creix amb l’alçada. Es nota sobretot a les tres capes de D51 i als panells de D9 i D32. | Ajustar per comparació amb M1 D18 i M9 D33. Conservar línies discontínues i jerarquia. No cal refer els 40 elements si el resultat ja és subtil. |
| Mitjana | M8 D24 i D54 | Les fotografies tenen descripció però no tenen títol accessible. | Afegir els títols "Organització de les idees" i "Camins possibles". |
| Mitjana | M11 D25, D33, D38, D42, D45, D46, D52 a D56 i D58 | Dotze franges grises de tancament amb una consigna. La reiteració fa que les activitats acabin visualment igual. | Passar la pregunta central a la introducció o al costat de la prova. Conservar les instruccions que calen per fer l’activitat, especialment la declaració MMM. |

## Formes repetides

El patró de cap circular, cos vertical, braços horitzontals i dues cames apareix **30 vegades en 11 diapositives**. La cerca en la geometria de les presentacions i en els 227 SVG locals assenyala les mateixes diapositives. Els casos del M7, M10 i M11 ja no contenen aquest patró.

| Mòdul | Diapositives | Figures | Decisió proposada |
|---|---|---:|---|
| M4A | D20 | 3 | Conservar els vianants del pas de zebra. La posició determina qui corre el risc. |
| M4B | D25 | 3 | Conservar el vincle entre la indicació i les variants d’imatge. Diferenciar les siluetes o els enquadraments. |
| M5 | D18 | 3 | Representar els tres punts de vista amb una cita de cada font i destacar el fet que falta comprovar. |
| M5 | D20 | 4 | Fer visible el recorregut d’una consulta de la família fins a la revisió humana. |
| M5 | D21 | 3 | Mostrar què passa amb una sol·licitud quan el centre activa la revisió externa. |
| M6 | D9 | 2 | Contraposar una pregunta sobre la llum i una sobre la humitat amb els indicis del pati. |
| M6 | D13 | 2 | Mantenir l’observador si ajuda a entendre la distància. Fer més visible la zona de protecció. |
| M6 | D19 | 2 | Superposar dues versions del fitxer de referència i marcar el canvi entre converses. |
| M6 | D28 | 2 | Distingir qui tria la pregunta i qui tria el procediment amb anotacions sobre una mateixa activitat. |
| M6 | D29 | 3 | Fer visible com canvia la hipòtesi amb cada intervenció del diàleg. |
| M6 | D31 | 3 | Vincular cada decisió a una mostra de planificació, tria o revisió de l’alumne. |

La geometria agrupada de M2B D14, D15 i D20 coincideix quan s’exclouen text i imatges. La repetició facilita comparar funcions de la mateixa eina. Convé mantenir també la coherència de l’escala MMM i dels símbols, les taules i els eixos que representen dades equivalents.

## Cantonades i captures

El llibre demana un arrodoniment lleu i coherent. La referència de 8 px orienta la comparació visual. No hi ha un radi numèric obligatori per a totes les formes natives. Els rectangles interiors que completen un marc de peces editables no són incidències per si sols.

- **Contenidors.** Contrastar M8 D51 amb M1 D18. M9 D33 i D44 mostren com conservar els contorns, la direcció dels connectors i els símbols rectangulars de document. M10 D23 il·lustra per què les barres de calendari han de continuar rectes.
- **Captures.** M1 D12 i D22 mostren cantonades rectes visibles. Comparar-les amb M9 D16 i M10 D31 abans d’aplicar una màscara subtil i un contorn gris d’1 px. M2A, M2B i M2C combinen imatges i marcs. Cal jutjar el retall visible i evitar duplicar-ne la vora. Comprovar també M9 D21, D22 i D24, sense contorn natiu actiu, abans d’afegir-hi cap marc.
- **Excepcions.** Preservar fotografies, icones MMM, logotips, documents representats com a fulls, barres, cel·les i filets. No tocar les dues diapositives grises comunes.

## Resultats per presentació

Les destinacions són els números de diapositiva dels quatre blocs. La columna de títols identifica mides diferents de 27 pt que convé revisar abans de canviar-les. Les adaptacions a un títol llarg poden ser justificades. Les icones comptades són les de capçalera a partir de D6, sense les de les idees clau situades a mitja pàgina.

| Mòdul | Diapositives | Destinacions | Icones | Fotos | Figura humana | Títols de mida adaptada |
|---|---:|---|---:|---:|---|---|
| M1 | 46 | 7, 17, 33, 42 | 29 | 8 | Cap | D25, D26 |
| M2A | 42 | 6, 12, 18, 37 | 30 | 3 | Cap | Cap |
| M2B | 37 | 6, 13, 19, 32 | 26 | 0 | Cap | Cap |
| M2C | 39 | 6, 13, 18, 34 | 28 | 0 | Cap | Cap |
| M3 | 59 | 6, 21, 29, 53 | 42 | 2 | Cap | Cap |
| M4A | 38 | 7, 16, 25, 34 | 25 | 3 | D20 | D13, D28, D32, D36 |
| M4B | 42 | 7, 19, 28, 38 | 29 | 3 | D25 | D6 |
| M5 | 42 | 6, 19, 24, 38 | 28 | 5 | D18, D20, D21 | D9, D11 |
| M6 | 45 | 7, 17, 27, 41 | 31 | 4 | D9, D13, D19, D28, D29, D31 | D6 |
| M7 | 44 | 7, 17, 29, 40 | 31 | 3 | Cap | D6, D13 |
| M8 | 59 | 7, 25, 47, 55 | 46 | 3 | Cap | D15, D17, D42 |
| M9 | 50 | 7, 14, 28, 46 | 37 | 3 | Cap | D6 |
| M10 | 52 | 7, 15, 39, 48 | 39 | 3 | Cap | Cap |
| M11 | 59 | 7, 22, 40, 51 | 46 | 3 | Cap | Cap |

## Controls superats i límits

- **Estructura.** Les 14 còpies s’han llegit directament a Google Slides, inclosos els grups, i s’han exportat de nou. Els 56 salts de l’índex tenen destinació. Tots els índexs i separadors finals diuen "Pràctiques del mòdul". No s’ha detectat text a les notes d’orador.
- **Comunes.** D2 i D5 tenen fons `#F3F3F3`. Les imatges renderitzades a 800 px d’amplada coincideixen píxel a píxel amb les del M10. Les 14 llegendes tenen vuit icones.
- **Tipografia i llengua.** Fora de D2 i D5, els fragments de text natius comprovats utilitzen Inter. Cap cometa angular o corba, guió llarg ni punt volat com a separador en els textos i alternatives inspeccionats. Es preserva la ela geminada. No s’han interpretat les files de les escales de resposta com a paràgrafs tallats.
- **Icones i enllaços.** 467 icones de capçalera identificades a partir de D6, totes de 32 × 32 px arrodonint a píxels de referència. Cap separació horitzontal inferior a 16 px en les parelles de capçalera identificades. Els 424 fragments de text enllaçats fora de D2 i D5 estan subratllats i respecten els colors previstos. S’ha revisat el format, sense tornar a provar la disponibilitat de tots els webs.
- **Color.** El contrast calculat dels colors de text cromàtics inspeccionats sobre blanc arriba a 4,5:1. Aquesta comprovació no cobreix les combinacions internes de les captures ni cada fons no uniforme.
- **Fotografies.** 43 enllaços fotogràfics d’Unsplash amb 43 identificadors diferents a l’inventari. L’absència d’identificadors duplicats no descarta retalls equivalents publicats amb identificadors diferents.
- **Composició i accessibilitat.** El control automàtic de límits i solapaments de caràcters a les 654 pàgines no ha generat alertes. Revisió visual dirigida als patrons assenyalats i als exemples de referència. No equival a una lectura manual exhaustiva de cada línia ni certifica l’ordre d’anunci amb lector de pantalla o la llegibilitat en projecció real.
