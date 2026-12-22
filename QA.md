# Registre de verificació

Data: 6 de desembre de 2026. **Registre històric de les dues revisions anteriors a la publicació del codi.** Abast: prototip HTML, no les presentacions de Presentacions de Google. Entorn: Chromium amb Playwright, amb la petició de Google Fonts blocada per provar el funcionament sense connexió externa. La font Inter és disponible a l'entorn de prova.

| Prova | Resultat | Evidència / limitació |
|---|---|---|
| Abast | Correcte | 13 seccions de mòdul, 44 mostres (39 de mòdul i 5 del catàleg), 34 accents. |
| Redistribució | Correcte en les dimensions provades | 320, 390, 768, 1024 i 1440 px CSS; sense desplaçament horitzontal del document ni elements textuals fora dels límits del llenç detectats per la prova geomètrica. |
| Panoràmica gran | Correcte | Vista de 1120 × 630 px en pantalla de 1440 px; comprovació geomètrica de capçalera, contingut i font sense solapaments detectats en els elements mesurats. |
| Lectura lineal | Correcte en la prova funcional | Selecció manual i activació automàtica a pantalla estreta; comprovació de la mostra M1. |
| Filtratge | Correcte en la prova funcional | Família 3.A mostra M6, M7 i M8; restauració de totes les seccions. M9 es pot trobar a 1.A i 4.A. |
| Enllaços interns i identificadors | Correcte | 0 destinacions internes inexistents; 0 identificadors duplicats. |
| Teclat | Prova parcial correcta | Primer element amb Tab: enllaç de salt al contingut. Recorregut complet i tecnologia d'assistència real pendents. |
| Errors JavaScript | Correcte | 0 errors de pàgina durant les proves executades. |
| Contrast | Càlcul de paleta complet | 34 accents calculats contra blanc; #EA580C i #D97706 no aptes per a text normal. El contrast efectiu de tota la renderització i l'auditoria axe-core no s'han verificat. |
| Revisió visual | Parcial | Inspecció de la mostra del M1 i de la lectura a pantalla estreta; no s'han auditat visualment una per una les 44 mostres. |
| Recursos i llicències | Pendent | Recuperar logotip, segell, fotografies i captures originals, comprovar atribucions i enllaços externs, decidir llicències per a la publicació. |
| Correspondència bloc-indicador | Pendent de validació | M1 segons el llibre d'estil. La resta són propostes basades en els codis del tancament de cada presentació. 1.A.3.3 apareix al M3 però no té color a la paleta v4.3; s'utilitza gris provisional. |
| Publicació | Pendent | La connexió GitHub disponible no permet crear repositoris nous ni activar Pages. No s'ha publicat el prototip. |

No s'assigna cap puntuació VCER ni es declara conformitat WCAG completa. Les proves de navegador s'han fet amb el contingut HTML carregat directament a Chromium, no sobre un desplegament públic.

## Segona revisió editorial i d'interfície

Proves repetides en Chromium amb el document carregat directament, sense connexió a Google Fonts:

- Mode automàtic a 320, 390, 768, 1024 i 1440 px: amplada del document igual a la finestra; cap element textual fora del llenç detectat en les 44 mostres.
- Modes panoràmic gran i lineal a 390 i 1440 px: cap desbordament detectat per la mateixa prova.
- Filtre 3.A: tres presentacions; selecció M7: una; enllaç directe M6: tres presentacions de la família i navegació a M6. Canviar a una família incompatible restableix la selecció a tots els mòduls compatibles.
- 0 errors de JavaScript, 0 destinacions internes inexistents i 0 identificadors duplicats.
- Comparació amb el prototip anterior: 44 mostres i 34 accents conservats; mateix conjunt d'enllaços externs; mateix text de les mostres llevat del peu provisional de portada, que identifica els recursos pendents.
- Inspecció visual directa de capçalera, M1 i paleta en escriptori; capçalera i M1 en mòbil. L'auditoria visual individual de les 44 mostres, el lector de pantalla i la conformitat WCAG completa continuen pendents.

La connexió GitHub no ha publicat aquesta revisió. No s'han modificat les presentacions originals.

## Consolidació cromàtica i pujada del codi

Comprovacions estructurals sobre el fitxer HTML del repositori: 13 seccions de mòdul; 44 mostres; 35 accents; 13 desplegables de correspondència; 26 espais de logotip/segell (dos per portada). El nou #075985 dona 7,56:1 sobre blanc. Els dos taronges amb contrast inferior a 4,5:1 mantenen les restriccions. S’han conservat els espais per a fotografia i captura. Les verificacions de navegador documentades a les seccions anteriors són precedents, no una nova auditoria visual del commit. Per indicació de l’autor, es deixen per a més endavant l’auditoria visual exhaustiva, axe-core, la prova amb lector de pantalla i les llicències definitives. El codi s’ha pujat al repositori; l’activació de Pages requereix la configuració del repositori.


## Ampliació del catàleg i numeració

S’han incorporat 27 mostres de les 13 famílies del llibre d’estil (66 mostres HTML en total) i un selector agrupat per seccions. Les numeracions de bloc i procediment segueixen el format 1., 2., 3., sense zeros inicials. Vegeu `COMPOSICIONS.md` per a les mesures i els precedents. La verificació ha estat estructural, sense una nova auditoria visual en navegador.


## Actualització v4.4 (7 de desembre de 2026)

Prevalen les seccions 3.4 i 16 del [llibre d’estil v4.4](llibre_d_estil_formacio_modular_cdd_ia_v4_4.md) i la [paleta didàctica](PALETA_OBJECTIUS.md). Els 37 objectius de les 13 presentacions tenen accents locals diferents dins de cada mòdul; els 35 accents d’indicadors es conserven com a referència competencial. El portfoli té 91 mostres (64 de mòdul, 27 de catàleg). Els accents locals donen contrast calculat de 4,71:1 a 10,88:1 sobre blanc. La revisió és estructural i documental; no s’han modificat les presentacions originals ni executat l’auditoria visual en navegador o en projecció.


## Actualització v4.5 (8 de desembre de 2026)

El [llibre d’estil v4.5](llibre_d_estil_formacio_modular_cdd_ia_v4_5.md) i la [matriu v4.5](objectius-v4.5.json) eren les referències de la v4.5. Incorporen el M11, darrer mòdul: 14 presentacions d’11 mòduls, 40 objectius, 35 accents de referència. El portfoli té 175 mostres (140 de mòdul i 35 de catàleg, en 19 famílies). Els tres accents nous en el M11 es trien dins la gamma 2.A; no s’altera la paleta de referència ni els accents de M1–M10. La declaració d’ús de la IA per tasques de la diapositiva 33 de l’M11 és un exemple fictici; no descriu l’elaboració del mòdul ni del portfoli. Les composicions 10.14–10.19 són propostes basades en l’estructura textual del M11; la geometria original i la renderització en navegador no s’han verificat. No s’han modificat les presentacions originals.


## Ampliació de les mostres per presentació (8 de desembre de 2026)

Totes les 14 presentacions tenen exactament 10 mostres, 140 en total, més 35 composicions del catàleg (175 mostres HTML). Es mantenen les paletes i el llibre d’estil v4.5. Els mòduls amb tres blocs segueixen habitualment portada, índex, objectius, separador i contingut de cada bloc, i una tasca del Banc del centre. El M11 inclou l’exemple fictici de la diapositiva 33; M2A, M2B i M2C prioritzen la diversitat de funcions i pràctiques. Les mostres són reconstruccions abreujades basades en els textos consultats, amb els recursos originals reservats. Verificació estructural: 10 mostres i 10 números de diapositiva diferents per presentació; 175 en total; 35 accents de referència, 40 objectius; sintaxi JavaScript vàlida, cap ID duplicat ni enllaç intern sense destinació. No s’ha fet una auditoria visual en navegador ni s’han modificat les presentacions originals.

| Presentació | Diapositives de referència |
|---|---|
| M1 | 1, 2, 3, 5, 8, 15, 19, 31, 32, 41 |
| M2A | 1, 2, 3, 4, 8, 12, 17, 26, 27, 36 |
| M2B | 1, 2, 3, 4, 8, 11, 18, 23, 24, 25 |
| M2C | 1, 2, 3, 6, 10, 14, 18, 22, 27, 28 |
| M3 | 1, 2, 3, 4, 19, 20, 22, 28, 41, 53 |
| M4A | 1, 2, 3, 5, 8, 14, 18, 23, 28, 33 |
| M4B | 1, 2, 3, 5, 14, 17, 24, 26, 34, 37 |
| M5 | 1, 2, 3, 4, 11, 17, 20, 22, 24, 37 |
| M6 | 1, 2, 3, 5, 12, 15, 23, 25, 34, 40 |
| M7 | 1, 2, 3, 5, 9, 15, 18, 27, 33, 39 |
| M8 | 1, 2, 3, 5, 14, 23, 25, 32, 37, 47 |
| M9 | 1, 2, 3, 5, 10, 12, 21, 26, 31, 45 |
| M10 | 1, 2, 3, 5, 11, 13, 24, 37, 39, 47 |
| M11 | 1, 2, 3, 5, 11, 20, 25, 33, 38, 42 |


## Actualització v4.6 (14 de desembre de 2026)

Referència vigent: [llibre d'estil v4.6](llibre_d_estil_formacio_modular_cdd_ia_v4_6.md) i [flux de treball](FLUX_TREBALL.md). S'hi estableix una fase de selecció de candidates a infografia abans de maquetar, quatre unitats en files verticals, tres fases ascendents quan expressen una progressió, etiquetes de contingut de 15 pt i identificació de mòdul de 18 pt, consignes concretes i enllaços interns de l'índex als separadors. La paleta v4.5 es conserva. L'auditoria VCER queda reservada al tancament global. El portfoli incorpora dues variants noves (10.20 i 10.21): 177 mostres totals, 140 de mòdul i 37 de catàleg en 21 famílies. Les mesures anteriors de quatre columnes són precedents històrics. No s'han modificat les presentacions originals; pendent de prova de navegador, projecció i implementació dels enllaços natius. Els enllaços de demostració de l'índex del M1 utilitzen els identificadors documentats al llibre d'estil.


## Actualització v4.7 (20 de desembre de 2026)

Referència vigent: [llibre d'estil v4.7](llibre_d_estil_formacio_modular_cdd_ia_v4_7.md), apartat 18; [M8 v2](https://docs.google.com/presentation/d/1EZPQtFn7lrMr917lhFo0t_GZfLidwuLzp4TchXyEDa4/edit). Nova portada (identificació del mòdul blanca de 33 pt), declaració d'ús de la IA fixa i íntegra en la diapositiva 2, índex de quatre columnes horitzontals amb enllaços, objectius a la 4, carpeta d'aprenentatge personal quan es documenta la formació dels participants, registre més expositiu i infografies diferenciades, prototipades en SVG i implementades amb elements natius editables. Icones originals Lucide funcionals amb l'accent del bloc; contenidors lleugerament arrodonits. Sense imatges generades amb IA tret de petició expressa. El M8 no exigeix lliurament ni PDF i no té notes d'orador de contingut segons la decisió específica del mòdul. La paleta didàctica v4.5 es manté. La numeració del M8 a partir de la posició 36 està desalineada i queda pendent de correcció; la validació visual, proves de navegador i VCER global no s'han executat en aquesta consolidació.

### Verificació posterior de la v4.7

S'han contrastat els títols i les mesures de portada i índex amb l'apartat 18, els enllaços interns del M8 i les 43 referències SVG del portfoli. En la reconstrucció de la declaració s'ha corregit la fletxa horitzontal. El favicon s'adapta al tema clar o fosc del navegador. La visualització i el desplegament de Pages no s'han pogut comprovar amb navegador en aquesta sessió.

S'han recuperat les deu icones originals Lucide de D7 i D12. A la mostra web de D2 s'han incorporat cinc recursos MMM de la variant color-transparent amb atribució CC BY 4.0, sense afirmar que siguin binàriament idèntics als de la diapositiva. S'han ajustat 4 formes de fletxa/triangle de les mostres D40, D44 i D45. Els recursos originals no recuperats tenen espais reservats. Pendent de comprovació visual.


## Selecció del portfoli M8 v2 (20 de desembre de 2026)

Es recupera el límit de deu mostres per presentació. S'han substituït les 43 reconstruccions per deu mostres editorials netes (D1, D2, D3, D4, D5, D9, D14, D30, D39 i D52), amb enllaços a les diapositives originals. Es conserven els precedents del llibre d'estil, sense necessitat de reproduir-los tots al portfoli. Les noves imatges utilitzen SVG de geometria explícita i text SVG natiu, sense foreignObject; la declaració conserva els cinc pictogrames MMM de la variant adaptada. El portfoli torna a tenir 140 mostres de mòdul i 37 de catàleg (177 totals). La verificació visual en navegador queda pendent.


### Selecció definitiva de les deu mostres del M8 v2 (20 de desembre de 2026)

La declaració fixa d'ús de la IA queda exclosa del mostrari de cada mòdul: és una diapositiva comuna i no aporta varietat a la selecció. Se substitueix D2 per D42 (taula amb icones Lucide originals: cerca, brúixola, gràfic de columnes i llista de verificació). Selecció vigent: D1, D3, D4, D5, D9, D14, D30, D39, D42 i D52. Es mantenen deu mostres per presentació (140 de mòdul i 37 de catàleg). La declaració de la presentació nativa no s'ha modificat. La mostra de D42 es representa amb SVG de text i geometria explícits, sense capes superposades, i taula HTML en la versió de lectura. Pendent de comprovació visual en el web desplegat.


## Actualització v4.8 (21 de desembre de 2026)

Revisió cromàtica del M10 aprovada per millorar la lluminositat i la diferenciació dels tres objectius en projecció. Objectiu 1: `#578016` (4,66:1 sobre blanc); objectiu 2: `#15803D` (5,02:1, sense canvis); objectiu 3: `#0E7C80` (4,98:1). Substitueixen els accents locals anteriors `#3F6212` i `#065F46` només al M10. Es mantenen la paleta de referència dels indicadors, els altres mòduls, la declaració fixa i els elements neutres. La [matriu vigent](objectius-v4.8.json) i les mostres web reflecteixen aquest canvi. [Presentació M10 actualitzada](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit). Contrast calculat segons la luminància relativa WCAG; mínim dels accents didàctics sobre blanc: 4,66:1. Verificació estructural de la presentació: 50 diapositives, cap dels dos accents locals antics fora de la declaració fixa. Pendent de comprovació visual en projecció i navegador.


## Actualització v4.9 (21 de desembre de 2026)

Les captures de pantalla tenen cantonades subtilment arrodonides i contorn continu gris `#D4D4D4` d'1 px del llenç de referència de 1280 × 720 px (0,75 pt; 9.525 EMU), sense ombra. En HTML s'adopta un radi de 8 px a escala del llenç. Es manté la proporció, el retall útil, la llegibilitat, el text alternatiu i els enllaços originals. Fotografies i icones MMM: marc existent, sense arrodoniment obligatori. Logotips i segell CC: sense marc. No modificar la declaració fixa.

A Presentacions de Google, prioritzar una màscara arrodonida o una imatge preparada amb el contorn integrat, sense modificar el contingut informatiu. Si l'API no permet aplicar la màscara nativa, reproduir el patró del M9 amb quatre peces decoratives de cantonada de 10 × 10 px (7,5 pt; 95.250 EMU), situades a sobre del contorn original amb 1 px de marge exterior. Han de conservar el fons real, el contorn gris i la transparència necessària, sense duplicar el traç; no afegir descripcions informatives repetides. Aquesta alternativa només és adequada si el fons és uniforme i no es tapa informació. Revisar l'ordre de superposició, les quatre cantonades i l'absència d'artefactes en mode presentació; la verificació estructural no substitueix la visual ni la del lector de pantalla.

Referència: [M9 v2](https://docs.google.com/presentation/d/1FaFfXibPD5SAPqw-q8l8B7DStwra7sJAT2Jt1BdImwo/edit), revisió `8zWlCn2cA6mwUw` (exemplar D15); aplicació al [M10](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit), revisió `AEGaYGR9p11epA`: 12 captures en 11 diapositives (10, 17, 20, 29–34, 41 i 44), amb 48 peces de cantonada. Les 3 fotografies del M10 i la declaració fixa no s'han modificat. Verificació estructural completada; pendent de revisió visual en mode presentació, de la lectura assistida i del desplegament web. La matriu cromàtica v4.8 es manté sense canvis.


### M10: carpeta d'aprenentatge personal (21 de desembre de 2026)

El quart bloc es denomina «Carpeta d'aprenentatge personal», amb la descripció «Documentació del vostre procés d'aprenentatge». Aplicat a l'índex, el separador, les etiquetes de les dues activitats i les notes de la presentació M10, i a les mostres HTML del M10. Es manté el lliurament original en PDF i el tractament neutre. D29: substituïda la captura del botó Quadern nou per la imatge aportada de 697 × 322 px, convertida de WebP a PNG sense redimensionar; marc gris d'1 px i cantonades conservats. Peu actualitzat amb les dues dates de captura. Revisió estructural de Presentacions de Google `BVhJtqyez0GVcQ`: proporcions X/Y iguals, text alternatiu, enllaç de l'índex al separador p47. Pendent de verificació visual en mode presentació i del desplegament web. No es modifica el criteri general del llibre d'estil v4.9 ni els blocs d'altres mòduls.


## Actualització v4.10 (21 de desembre de 2026)

En les noves transformacions, el bloc final d'activitats s'anomena **Pràctiques del mòdul**, amb la descripció d'índex **Transferència dels aprenentatges a la pràctica docent**. Utilitzar el mateix títol al separador i a les etiquetes de les activitats; conservar el tractament neutre, la navegació interna i la intencionalitat didàctica. La carpeta d'aprenentatge personal pot continuar sent l'espai on es documenten les pràctiques, però no és el títol del bloc. No imposar nous lliuraments, formats ni requisits de compartició. Els exemplars històrics es mantenen com a documentació de les versions anteriors.

Aplicació al M10: índex (D3), separador (D47), etiquetes de D48–49 i notes de l'orador; descripció de l'índex ampliada verticalment per donar cabuda al text. Es conserven els enunciats actuals de les activitats, inclosa la indicació d'incorporar la proposta a la carpeta d'aprenentatge. La paleta v4.8 i el tractament de captures v4.9 es mantenen. La presentació M10 i les seves mostres HTML s'han actualitzat; els altres mòduls no s'han modificat en aquesta operació. Pendent de verificació visual en mode presentació i del desplegament web.


## Actualització v4.11 (21 de desembre de 2026)

Els peus de text de síntesi, matís o instrucció es fusionen amb la introducció en una única unitat textual, sense repetir el mateix missatge. Si el contingut ja és a la introducció, eliminar-ne la repetició; si hi aporta un matís, integrar-lo amb una redacció fluida. Es conserva tota la informació didàctica rellevant i els hipervincles, i es reajusten les capses. No confondre els peus de síntesi amb les fonts, atribucions, llicències, dates de captura, numeració, llegendes necessàries de gràfics o camps d'una activitat: aquests es mantenen.

Les etiquetes funcionals de text sobre el títol se substitueixen per icones originals de [Lucide](https://lucide.dev/) del pack comú. La icona precedeix el títol a l'esquerra i s'alinea amb la primera línia; usa l'accent local de l'objectiu, o `#111111` a les diapositives transversals i de pràctiques. No duplicar la funció amb una etiqueta textual visible. A la graella de 1280 × 720 px, mida de la icona 32 × 32 px (24 pt), separació de 16 px (12 pt), traç original Lucide de 2 unitats sobre `viewBox 0 0 24 24`, sense contenidor ni ombra. Capçalera habitual: icona x=80, y=62; títol x=128, y=56, amb amplada útil 1072 px, i introducció ajustada segons alçada real. Quan el missatge és el títol (idea clau), la icona acompanya la primera línia del missatge. Mantenir l'accessibilitat amb el nom de la funció com a text alternatiu de la icona; al web, recurs SVG amb `role="img"` i `aria-label`. El color no identifica per si sol la funció.

Incloure una diapositiva comuna «Icones de les diapositives» després dels objectius i abans de la primera activitat o bloc. La portada, la declaració fixa de la diapositiva 2 i l'índex mantenen la seva posició. Llegenda en dues columnes de quatre entrades: icones negres `#000000`, nom i descripció de cada funció. És una composició genèrica que es pot duplicar sense alterar-la en cada mòdul; recalcular només la numeració i conservar els enllaços interns. El pack es conserva a `icones-funcionals/`; utilitzar els SVG originals al web i, si cal, exportar PNG transparents d'alta resolució a Presentacions de Google, mantenint el traçat de Lucide i el text alternatiu. Llicència ISC i llicència MIT de les contribucions originals segons `LUCIDE-LICENSE.txt`.

| Funció | Icona Lucide | Significat |
|---|---|---|
| Objectius | `target` | Capacitats que es treballaran durant el mòdul. |
| Marc conceptual | `book-open` | Conceptes, criteris i coneixements de referència. |
| Activitat | `clipboard-list` | Tasques de reflexió, interacció o aplicació. |
| Exploració pràctica | `compass` | Exploració de recursos, eines i possibilitats. |
| Pràctica guiada | `list-ordered` | Demostració o procediment pautat pas a pas. |
| Idea clau | `lightbulb` | Missatge essencial per comprendre el contingut. |
| Per a les persones formadores | `presentation` | Orientacions per conduir o modelar la sessió. |
| Pràctiques del mòdul | `notebook-pen` | Transferència dels aprenentatges a la pràctica docent. |

Aplicació al [M10](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit): 42 etiquetes substituïdes per icones, 16 peus de síntesi integrats, nova llegenda D5 i numeració ajustada a 51 diapositives. Els recursos informatius i les fonts es conserven; la icona és una imatge PNG transparent exportada del traçat SVG original, amb text alternatiu. Mostres HTML del portfoli harmonitzades, sense modificar els fitxers SVG històrics del M8. Les altres presentacions natives queden pendents d'adaptar a la nova norma. Pendent de comprovació visual, ordre de lectura assistida i desplegament web.


## Actualització v4.12 (21 de desembre de 2026)

Els vuit pictogrames Lucide del pack funcional són exclusius: cadascun identifica una sola funció didàctica i només es pot utilitzar a la capçalera corresponent o a la llegenda comuna. No reutilitzar-los per representar conceptes, accions, elements d'una infografia, recursos, botons ni altres funcions, encara que canviïn de color o mida. Inventariar també les icones existents, incloses les integrades en grups natius, SVG i imatges; substituir les coincidències per altres pictogrames originals de Lucide no reservats, semànticament adequats. No alterar les icones de tercers, les captures originals ni la declaració fixa de la diapositiva 2.

Mida única de totes les icones de capçalera en totes les presentacions: 24 × 24 pt (32 × 32 px de referència; 1/3 de polzada), relació 1:1, sense deformació ni ajust individual al títol. Separació horitzontal mínima de 12 pt (16 px) respecte de la capsa del títol; reservar una franja exclusiva per a la icona i alinear-la amb la primera línia. Si el títol ocupa més línies, reajustar la capsa, el contingut i la composició, mai reduir o superposar la icona. Comprovar les interseccions de les caixes, inclosos grups i imatges, i revisar en projecció i en les composicions web responsives. La llegenda és l'única excepció dimensional: les vuit icones negres tenen 0,36 × 0,36 polzades (25,92 × 25,92 pt; 34,56 × 34,56 px al llenç de referència); mai canviar-ne una individualment.

Aplicació: llegenda del M10, vuit imatges redimensionades de 36 a 25,92 pt i centrades verticalment a la franja original; les 42 icones de capçalera mantenen 24 pt. Mostra `mostres/m8-v2/d42.svg`, «Orientar la tasca»: substitució de `compass` per `route`, Lucide original. La revisió dels SVG del portfoli ha identificat aquesta coincidència literal de traçat. La resta de presentacions natives i els pictogrames sense identificador o convertits en primitives requereixen inventari visual; no es declara completada una auditoria visual global.


## Verificació v4.13

Fons natiu D2 i D5 del M10: RGB 243/243/243, opacitat 100 %. Redactat de la D5 verificat en les vuit capses originals; actualitzat en el pack, l'SVG i el criteri web. D2 representada amb els cinc SVG de la variant color-transparent del projecte Transparència en IA, sense afirmar identitat binària amb les imatges de la presentació. Pendent de verificació visual en navegador, en projecció i desplegament.

## Variant B de la D5 (22 de desembre de 2026)

Verificació estructural: vuit pictogrames copiats de la mostra A amb les mateixes dimensions i traç, vuit textos i títols originals, fons #F3F3F3 i comparativa HTML amb dues imatges SVG i enllaços. Pendent de validació visual en navegador i projecció. No s'ha modificat la presentació nativa.

## Aprovació i aplicació de la variant B (22 de desembre de 2026)

Variant B aprovada com a model comú. D5 del M10, revisió `EKiXJuSrVO8cFg`: verificats vuit pictogrames originals de 34,56 px en una sola columna, set filets, capses alineades i vuit descripcions alternatives actualitzades. No s'han alterat els textos ni el fons. Miniatura sol·licitada, però no inspeccionada visualment. Pendent de revisió visual en projecció i navegador, i d'adaptació dels altres mòduls.

## Ajust manual de la D5 (22 de desembre de 2026)

Revisió del M10 `RxoTCHFbu4iCZw`: sense introducció, tres descripcions modificades i desplaçament uniforme de les files (+4,776 px en x, −10,746 px en y). S'han actualitzat les tres descripcions alternatives a la revisió `krBc-AAvfNOgOA`. Verificació de les propietats natives; pendent de comprovació visual en projecció i navegador.
