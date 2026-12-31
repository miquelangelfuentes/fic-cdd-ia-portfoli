# Flux de treball per transformar les presentacions CDD-IA (v4.14)

El protocol del 31 de desembre de 2026 s’aplica a les 15 presentacions dels 11 mòduls. Seguiu el [llibre d’estil 4.14](llibre_d_estil_formacio_modular_cdd_ia_v4_14.md) i la [matriu d’objectius](objectius-v4.8.json). Treballeu sobre una còpia i conserveu l’original.

Abans de triar les icones, consulteu l’[auditoria de Lucide](seguiment/ICONES-LUCIDE.md). Verifiqueu el nom i el traçat. L’[apartat 25](llibre_d_estil_formacio_modular_cdd_ia_v4_14.md#25-icones-de-contingut-i-numeració) prohibeix les estrelles i les espurnes amb l’única excepció de `user-star`.

## Punt de partida de la versió 4.14

Obriu el [directori de treball](4.14/README.md). Localitzeu la presentació, la guia i el ZIP corresponents al mòdul. L’[inventari de diapositives](4.14/diapositives.csv) permet distingir la numeració actual de la que figura a les propostes gràfiques. Abans d’afegir una imatge, consulteu el [registre de fotografies](4.14/imatges/README.md) i el [de captures i altres recursos](4.14/imatges/recursos.csv).

## Lots per presentació

| Lot | Fase | Tasca i lliurable |
|---|---|---|
| 1 | 1. Inventari | Llegir la presentació original: objectius, indicadors, seqüència didàctica, notes, imatges, gràfics, enllaços i llicències. |
| 1 | 2. Revisió editorial | Revisar amb Declauding quan correspongui i amb el TERMCAT; evitar «hipòtesi» en consignes genèriques, reformular amb verbs concrets i mantenir el significat. |
| 1 | 3. Planificació visual | Assignar l'accent de cada objectiu i una composició a cada diapositiva. Mantenir l'índex de quatre blocs horitzontal; prioritzar quatre unitats de contingut en vertical quan sigui útil; valorar tres fases ascendents quan hi ha un procés. |
| 1 | 4. Selecció de candidates a infografia | Inventariar les diapositives que guanyarien comprensió amb una infografia. Lliurar una taula amb número/ID, contingut, motiu, tipus d'infografia, proposta i prioritat. Distingir candidates, aprovades i descartades. No convertir automàticament totes les diapositives en infografies. |
| 2 | 5. Transformació visual | Maquetar en Presentacions de Google segons v4.14, reforçant les etiquetes funcionals, amb portada de 33 pt i declaració fixa a la diapositiva 2, i crear els enllaços interns de l'índex horitzontal als separadors dels blocs. |
| 2 | 6. Recuperació de recursos | Incorporar fotografies, captures, atribucions, fonts, notes i hipervincles originals; conservar les proporcions i llicències. Aplicar cantonades lleument arrodonides i contorn gris #D4D4D4 d’1 px a les captures; revisar la visualització. |
| 3 | 7. Infografies i organitzadors | Prototipar en SVG, validar les opcions en context i desenvolupar les infografies aprovades; no generar imatges amb IA sense petició expressa. Reconstruir els organitzadors amb formes, línies i textos natius, agrupats per unitat. Conservar les fonts i els equivalents textuals. |
| 3 | 8. Ajust geomètric | Recalcular capses, espais, alineacions i ordre de lectura; comprovar que les composicions verticals i ascendents són llegibles i aprofiten el llenç. |
| 4 | 9. Accessibilitat | Revisar contrast, alternatives textuals, unitat de paràgraf, teclat, ordre de lectura, ampliació, pantalla estreta i format distribuït. Registrar proves no executades. |
| 4 | 10. Revisió didàctica i documental | Verificar contingut, índex, notes d'orador, fonts, llicències, activitats del bloc Pràctiques del mòdul i espai de documentació segons la finalitat, sense imposar lliurament o PDF quan no correspongui, i declarar la transparència amb la diapositiva 2 intacta. |
| 5 | 11. Validació del mòdul | Revisió visual de totes les diapositives i comprovacions estructurals i funcionals, inclosos la numeració, la identitat de la declaració fixa, els grups d'infografia, les icones i tots els enllaços de l'índex; registrar resultats, incidències i límits. |
| 5 | 12. Consolidació | Si apareix una composició o una norma generalitzable, actualitzar el llibre d'estil i el portfoli; documentar les excepcions sense generalitzar-les. |

## Registre de candidates a infografia

| Diapositiva/ID | Idea que cal comunicar | Motiu de la proposta | Tipus i esbós | Prioritat | Estat |
|---|---|---|---|---|---|
| — | — | — | — | Alta / mitjana / baixa | Candidata / aprovada / descartada / implementada / verificada |

Prioritzar relacions, processos, cicles, jerarquies, comparatives o dades que requereixen una representació visual. Conservar el text quan és més directe, i les captures quan cal mostrar una interfície. Validar la selecció abans de construir les infografies; si una proposta no s'aprova, conservar una maquetació textual funcional. No inventar dades ni relacions. La infografia ha de facilitar la comprensió, no decorar; usar elements editables natius quan sigui viable.

## Tancament global (fora dels lots per presentació)

Quan s'hagin transformat les 15 presentacions, fer una revisió transversal de coherència visual, terminològica, didàctica i d'accessibilitat. Aplicar llavors la rúbrica VCER a tot el lot, corregir les incidències i reavaluar. No fer auditoria ni assignar puntuacions VCER per mòdul durant els cinc lots; les comprovacions tècniques i d'accessibilitat continuen essent obligatòries. Una verificació estructural no substitueix la visual ni les proves reals amb tecnologia d'assistència.

## Protecció de les diapositives comunes

Les diapositives 2 i 5 són còpies íntegres de les [declaració MMM](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit#slide=id.h7ff9a0a4ab4f0563_0_0) i [llegenda](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit#slide=id.fic_v411_legend) del M10, amb fons `#F3F3F3`. Excloure-les de substitucions globals. Verificar que la portada i l'índex segueixin els criteris de la v4.13 i que els encapçalaments i el separador de la carpeta personal coincideixin. No eliminar notes d'altres mòduls sense autorització; al M8 es van suprimir per petició expressa.


**Portfoli (criteri de selecció).** Mantenir deu mostres representatives per presentació, no reproduir totes les diapositives. Prioritzar la portada, l'índex, els objectius i set mostres didàctiques representatives del mòdul. Excloure les diapositives comunes 2 i 5 de les deu mostres de cada presentació i documentar-les una sola vegada a Criteris de disseny. La diapositiva 2 de les presentacions natives es manté íntegra i inalterada. Substituir les mostres anteriors quan es revisa un mòdul, en comptes d'acumular-ne de noves. Les mostres web han de ser netes i llegibles, sense capes superposades ni reconstruccions automàtiques defectuoses. Quan calgui, simplificar la representació, conservar les dades, els textos essencials i les fonts, i enllaçar la diapositiva original. No confondre les mostres web amb la declaració fixa nativa, que es conserva íntegra. Comprovar la renderització abans de donar-la per validada.


Les captures de pantalla tenen cantonades subtilment arrodonides i contorn continu gris `#D4D4D4` d'1 px del llenç de referència de 1280 × 720 px (0,75 pt; 9.525 EMU), sense ombra. En HTML s'adopta un radi de 8 px a escala del llenç. Es manté la proporció, el retall útil, la llegibilitat, el text alternatiu i els enllaços originals. Fotografies i icones MMM: marc existent, sense arrodoniment obligatori. Logotips i segell CC: sense marc. No modificar la declaració fixa.


En les noves transformacions, el bloc final d'activitats s'anomena **Pràctiques del mòdul**, amb la descripció d'índex **Transferència dels aprenentatges a la pràctica docent**. Utilitzar el mateix títol al separador i a les etiquetes de les activitats; conservar el tractament neutre, la navegació interna i la intencionalitat didàctica. La carpeta d'aprenentatge personal pot continuar sent l'espai on es documenten les pràctiques, però no és el títol del bloc. No imposar nous lliuraments, formats ni requisits de compartició. Els exemplars històrics es mantenen com a documentació de les versions anteriors.


## Capçalera i síntesi (v4.13)

Els peus de text de síntesi, matís o instrucció es fusionen amb la introducció en una única unitat textual, sense repetir el mateix missatge. Si el contingut ja és a la introducció, eliminar-ne la repetició; si hi aporta un matís, integrar-lo amb una redacció fluida. Es conserva tota la informació didàctica rellevant i els hipervincles, i es reajusten les capses. No confondre els peus de síntesi amb les fonts, atribucions, llicències, dates de captura, numeració, llegendes necessàries de gràfics o camps d'una activitat: aquests es mantenen.

Les etiquetes funcionals de text sobre el títol se substitueixen per icones originals de [Lucide](https://lucide.dev/) del pack comú. La icona precedeix el títol a l'esquerra i s'alinea amb la primera línia; usa l'accent local de l'objectiu, o `#111111` a les diapositives transversals i de pràctiques. No duplicar la funció amb una etiqueta textual visible. A la graella de 1280 × 720 px, mida de la icona 32 × 32 px (24 pt), separació de 16 px (12 pt), traç original Lucide de 2 unitats sobre `viewBox 0 0 24 24`, sense contenidor ni ombra. Capçalera habitual: icona x=80, y=62; títol x=128, y=56, amb amplada útil 1072 px, i introducció ajustada segons alçada real. Quan el missatge és el títol (idea clau), la icona acompanya la primera línia del missatge. Mantenir l'accessibilitat amb el nom de la funció com a text alternatiu de la icona; al web, recurs SVG amb `role="img"` i `aria-label`. El color no identifica per si sol la funció.

Incloure la diapositiva comuna 5 «Llegenda d'icones de les diapositives» amb fons `#F3F3F3` després dels objectius i abans de la primera activitat o bloc. La portada, la declaració fixa de la diapositiva 2 i l'índex mantenen la seva posició. Llegenda en vuit files, una per icona: icones negres `#000000`, nom i descripció de cada funció. És una composició genèrica que es pot duplicar sense alterar-la en cada mòdul; recalcular només la numeració i conservar els enllaços interns. El pack es conserva a `icones-funcionals/`; utilitzar els SVG originals al web i, si cal, exportar PNG transparents d'alta resolució a Presentacions de Google, mantenint el traçat de Lucide i el text alternatiu. Llicència ISC i llicència MIT de les contribucions originals segons `LUCIDE-LICENSE.txt`.


## Actualització v4.13 (21 de desembre de 2026)

Els vuit pictogrames Lucide del pack funcional són exclusius: cadascun identifica una sola funció didàctica i només es pot utilitzar a la capçalera corresponent o a la llegenda comuna. No reutilitzar-los per representar conceptes, accions, elements d'una infografia, recursos, botons ni altres funcions, encara que canviïn de color o mida. Inventariar també les icones existents, incloses les integrades en grups natius, SVG i imatges; substituir les coincidències per altres pictogrames originals de Lucide no reservats, semànticament adequats. No alterar les icones de tercers, les captures originals ni la declaració fixa de la diapositiva 2.

Mida única de totes les icones de capçalera en totes les presentacions: 24 × 24 pt (32 × 32 px de referència; 1/3 de polzada), relació 1:1, sense deformació ni ajust individual al títol. Separació horitzontal mínima de 12 pt (16 px) respecte de la capsa del títol; reservar una franja exclusiva per a la icona i alinear-la amb la primera línia. Si el títol ocupa més línies, reajustar la capsa, el contingut i la composició, mai reduir o superposar la icona. Comprovar les interseccions de les caixes, inclosos grups i imatges, i revisar en projecció i en les composicions web responsives. La llegenda és l'única excepció dimensional: les vuit icones negres tenen 0,36 × 0,36 polzades (25,92 × 25,92 pt; 34,56 × 34,56 px al llenç de referència); mai canviar-ne una individualment.

Aplicació: llegenda del M10, vuit imatges redimensionades de 36 a 25,92 pt i centrades verticalment a la franja original; les 42 icones de capçalera mantenen 24 pt. Mostra `mostres/m8-v2/d42.svg`, «Orientar la tasca»: substitució de `compass` per `route`, Lucide original. La revisió dels SVG del portfoli ha identificat aquesta coincidència literal de traçat. La resta de presentacions natives i els pictogrames sense identificador o convertits en primitives requereixen inventari visual; no es declara completada una auditoria visual global.


## 24. Diapositives comunes amb fons gris clar (v4.13, 21 de desembre de 2026)

A les 15 presentacions dels 11 mòduls, les diapositives 2 i 5 són comunes i es copien íntegrament dels exemplars vigents del M10. Ambdues tenen fons uniforme `#F3F3F3` (RGB 243, 243, 243; opacitat 100 %). És una excepció explícita al fons blanc de les diapositives ordinàries, no un nou color d'accent. Es mantenen la resta de fons i la paleta per objectius.

| Posició | Exemplar natiu de referència | Composició |
|---|---|---|
| 2 | [Ús de la IA en el procés de creació del mòdul](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit#slide=id.h7ff9a0a4ab4f0563_0_0) | Declaració fixa MMM, cinc graus i assignació de tasques originals; sense recolorir els pictogrames ni canviar textos, atribució, enllaços o geometria. |
| 5 | [Llegenda d'icones de les diapositives](https://docs.google.com/presentation/d/1eEeEq5o0hzJtEV-THRfhN5xDltKp0JDgZZonHnISE1c/edit#slide=id.fic_v411_legend) | Vuit funcions en files horitzontals, una per icona, pictogrames negres de 25,92 pt, amb el redactat revisat amb Declauding de l'apartat 22. |

La D2 del M10 substitueix l'exemplar històric del M8 v2 com a plantilla comuna. La D5 ocupa sempre la cinquena posició, després dels objectius i abans de l'autoavaluació o del primer bloc. No s'han d'adaptar els textos o colors de les dues diapositives a cada objectiu. Conservar les descripcions alternatives coherents amb el redactat visible; si la declaració de transparència no reflecteix el procés real en una futura producció, registrar la discrepància per a revisió humana.

Al portfoli es documenten una sola vegada a [Criteris de disseny](https://miquelangelfuentes.github.io/fic-cdd-ia-portfoli/#criteris), fora de les deu mostres de cada presentació. Es conserva la selecció didàctica i les mostres històriques. El fons s'ha comprovat a les propietats natives del M10; les mostres web són reconstruccions, no captures de la diapositiva. Pendent de comprovació visual en navegador i projecció.

### 24.1. Llegenda comuna en vuit files (variant B aprovada el 22 de desembre de 2026)

La variant B substitueix la composició anterior de dues columnes de quatre entrades i disposa les vuit funcions en una sola columna, amb una fila per icona, el nom a l'esquerra i la descripció a la dreta. Conserva l'ordre, el títol i el fons `#F3F3F3` i els vuit pictogrames Lucide negres de 25,92 pt (34,56 px al llenç de referència). No incorpora text introductori ni numeració de les funcions. Les descripcions vigents són les de l'apartat 24.2.

| Paràmetre | Variant B (vigent) |
|---|---|
| Llenç | 1280 × 720 px |
| Eix de les files | y = 181,254 + 62 × i, amb i de 0 a 7 |
| Icona | x = 84,776; centrada verticalment a l'eix de cada fila |
| Nom de la funció | x = 152,776; Inter 22 px (16,5 pt), negreta |
| Descripció | x = 509,776; Inter 18 px (13,5 pt) |
| Separació | Filet gris `#D4D4D4` d'1 px entre files |

[Variant A: dues columnes](mostres/comunes/llegenda-icones.svg) · [Variant B: vuit files](mostres/comunes/llegenda-icones-files.svg). La B és el model comú vigent i ocupa la diapositiva 5 de totes les presentacions. La variant A es conserva exclusivament com a precedent històric. El [portfoli](https://miquelangelfuentes.github.io/fic-cdd-ia-portfoli/#icones-funcionals) prioritza la B. Aplicació nativa al M10 i ajust final documentat a l'apartat 24.2: vuit icones originals de 25,92 pt, capses alineades i set filets d'1 px. Text alternatiu harmonitzat amb les descripcions visibles. Verificació estructural feta; pendent de revisió visual en projecció i navegador. La resta de presentacions s'han d'adaptar quan es transformin.

### 24.2. Ajust final de la llegenda comuna (22 de desembre de 2026)

La revisió manual del M10 és l'exemplar definitiu de la variant B. S'elimina el text introductori de la diapositiva 5: es manté únicament el títol «Llegenda d’icones de les diapositives» i les vuit files. El significat del color d'accent dels encapçalaments es conserva com a norma general del llibre d'estil, sense tornar a afegir-lo a aquesta diapositiva.

| Funció | Redactat actualitzat |
|---|---|
| Objectius | Cada objectiu està vinculat a un indicador del marc CDD-IA. |
| Pràctica guiada | Demostracions o procediments pas a pas. |
| Idea clau | Missatge essencial per comprendre els continguts. |

Geometria nativa mesurada en el llenç de referència de 1280 × 720 px: x de la icona 84,776; x de la capsa del nom 152,776; x de la capsa de descripció 509,776. Eix vertical de la primera fila 181,254 px, amb pas de 62 px; capses de text de 40 px d'alçada, amplades de 345,008 i 694,992 px i alineació vertical centrada. Els set filets comencen a x=84,776, tenen amplada de 1120 px i gruix nominal d'1 px. El títol i la numeració es mantenen. Fons #F3F3F3, icones de 34,56 px (25,92 pt) i tipografia Inter sense canvis. Revisió nativa `krBc-AAvfNOgOA`, amb els tres textos alternatius harmonitzats. No es modifica el contingut visible de l'exemplar manual. La mostra SVG, el pack i la representació HTML reprodueixen la revisió vigent; la variant A continua sent històrica.


## Producció audiovisual amb Codex

Per crear els quinze vídeos educatius de 100–120 segons, seguiu el [protocol audiovisual específic](FLUX_TREBALL_VIDEOS.md). Aquest flux parteix de les 53 idees clau vigents, prioritza la prova de locució nativa en català i un pilot M1, i no modifica les presentacions ni les guies. La producció es fa en un projecte local separat, sense Remotion ni serveis de pagament addicionals no autoritzats.
