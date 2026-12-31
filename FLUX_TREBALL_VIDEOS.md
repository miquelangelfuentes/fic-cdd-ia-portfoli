# Producció dels vídeos d’idees clau amb Codex

**Protocol audiovisual v1.0, 31 de desembre de 2026.** Complementa el [flux de les presentacions](FLUX_TREBALL.md) i el [llibre d’estil 4.14](llibre_d_estil_formacio_modular_cdd_ia_v4_14.md). No modifica les presentacions, les guies ni les seves diapositives comunes. Les decisions audiovisuals d’aquest document són la proposta inicial que cal validar amb el pilot.

## 1. Finalitat i abast

Crear una col·lecció de 15 vídeos educatius per a docents i persones formadores (11 mòduls amb subdivisions), autònoms i útils per consolidar els aprenentatges al final de la sessió. Cada vídeo tracta exclusivament les idees clau vigents de la seva presentació. No és una versió abreujada de tota la sessió, ni un tutorial d’eines, ni un vídeo promocional. Incloure les dues idees d’ampliació del catàleg, identificant-ne el caràcter optatiu quan correspongui.

Durada obligatòria de cada MP4 complet: **100–120 segons**, incloent-hi portada i tancament. Objectiu: 110 segons. Durada total de la col·lecció: 25–30 minuts.

| Vídeo | Idees de partida | Estat inicial |
|---|---:|---|
| M1 | 4 | Pendent |
| M2A | 4 | Pendent |
| M2B | 4 | Pendent |
| M2C | 4 | Pendent |
| M3 | 5 | Pendent |
| M4A | 3 | Pendent |
| M4B | 3 | Pendent |
| M5 | 3 | Pendent |
| M6 | 3 | Pendent |
| M7 | 3 | Pendent |
| M8 | 3 | Pendent |
| M9A | 3 | Pendent |
| M9B | 3 | Pendent |
| M10 | 4 | Pendent |
| M11 | 4 | Pendent |
| Total | 53 | Pendent |

El recompte reflecteix el CSV del commit `c3e3860713d135dec0d3a57f25c45eb1c4094953`. Recalcular-lo abans de produir qualsevol vídeo i registrar canvis; no recuperar redaccions arxivades com a vigents.

## 2. Fonts i traçabilitat

- [Idees clau vigents](https://miquelangelfuentes.github.io/fic-cdd-ia-portfoli/idees-clau.html) i [CSV estructurat](4.14/idees-clau.csv): font principal. Llegir la columna «Idea clau vigent», el bloc, el tipus, l’aplicació, els codis OIA i les pàgines, els enllaços a les diapositives i, si escau, la segona orientació. Les versions anteriors només serveixen per contrastar.
- [Directori de treball 4.14](4.14/README.md), [mapa de diapositives](4.14/diapositives.csv) i [carpeta Drive](https://drive.google.com/drive/u/0/folders/1gP526tf5L3BfLLJNxID3UtMRCn2lzuv2): consultar la presentació i la guia vigents de cada mòdul per aclarir el context, els matisos i l’accent. Si Codex local no té accés al Drive, demanar una còpia local autoritzada o utilitzar els connectors disponibles; no inventar dades.
- [Llibre d’estil](llibre_d_estil_formacio_modular_cdd_ia_v4_14.md), [paleta](PALETA_OBJECTIUS.md), [matriu](objectius-v4.8.json), [icones](seguiment/ICONES-LUCIDE.md) i [fotografies](4.14/imatges/README.md). La matriu històrica pot no reflectir les subdivisions M9A/M9B: prevalen el llibre vigent i el material natiu.
- Conservar cada ID de diapositiva, referència OIA i pàgina del PDF, URL i versió consultada en el manifest del guió. No llegir en veu alta codis tècnics o URL. Mostrar referències breus quan aportin context i donar els enllaços complets en la fitxa accessible.

Si hi ha discrepàncies entre el CSV i la presentació, registrar-les abans de tancar el guió. No modificar els originals per adaptar-los al vídeo.

## 3. Format audiovisual comú

| Paràmetre | Especificació inicial |
|---|---|
| Llenç | 1920 × 1080, 16:9, 30 fps constants |
| Graella | Referència 1280 × 720, escalada uniformement ×1,5; marges de referència 80 px horitzontals i 56 px verticals |
| Tipografia | Inter local, pesos 400/700; interlineat 1,15; sense majúscules sostingudes |
| Superfícies | Blanc #FFFFFF; portada i tancament neutres, amb #111111 com a base; grisos funcionals del llibre |
| Accents | Un accent local de l’objectiu corresponent; els elements equivalents mantenen igual jerarquia |
| Fotografies | Unsplash gratuïtes, sense cares visibles, no generades amb IA; proporció preservada i atribució |
| Gràfics | SVG de traç net; animació al servei del significat; Lucide només si té una funció |
| Transicions | Tall net o fosa discreta de 0,3–0,5 s; evitar moviments ornamentals, parpelleig i zoom intens |
| Àudio | Veu femenina adulta en català central; sense música ni efectes |
| Text | Missatges curts, contrast mínim 4,5:1 preferentment per a tot el text; reservar espai per subtítols |
| Sortida | MP4 H.264, yuv420p, AAC a 48 kHz, faststart; VTT i SRT, transcripció HTML o Markdown |

Composició comuna: portada d’uns 5 s amb identificació i títol del mòdul; desenvolupament d’uns 100 s amb les idees clau en l’ordre original; tancament d’uns 5 s amb identificació de la formació i crèdits breus. Adaptar la distribució a la complexitat i el nombre d’idees, sense afegir farciment. Els 110 s inclouen les transicions. No imposar una escena per frase ni tres escenes per idea. No afegir un bloc independent de contextualització o de transferència: integrar només el context necessari en cada idea.

Composicions reutilitzables: portada, missatge tipogràfic, fotografia contextual amb missatge, procés SVG, comparativa SVG, tancament. Fer aparèixer nodes i connexions al ritme de la veu; mantenir el gràfic estable quan cal llegir-lo. No copiar una diapositiva densa ni recrear-la sencera. Respectar les icones funcionals reservades, la prohibició d’estrelles i espurnes i les llicències de Lucide; no redibuixar logotips. Fer servir el pack original quan correspongui.

## 4. Guió i revisió editorial

Redactar en català central natural, per a adults, amb un registre expositiu. Conservar les condicions, restriccions, responsabilitats i grau de certesa de totes les idees. No pressupostar que s’ha cursat un altre mòdul. Evitar estructures nominals bimembres, tríades mecàniques, preguntes retòriques repetides, eslògans, fórmules de transició artificials, repeticions i guions llargs. Revisar la terminologia amb el TERMCAT i els glossaris de les guies; fer servir «indicació» i «algoritme» quan pertoqui. Aplicar la pauta amb-veu-propia / Declauding si està disponible; altrament fer una lectura editorial independent i registrar-ho.

Orientació inicial: 190–230 paraules per vídeo, no una quota. Ajustar al ritme real i a les pauses naturals. El text en pantalla no ha de duplicar tota la locució; els subtítols sí que han de reproduir-la fidelment. Explicar oralment el significat dels elements gràfics indispensables.

Per a cada idea: ID original, text vigent, guió oral, text visible, recurs visual, accent, indicacions d’animació, fonts i justificació de fidelitat. Revisar conjuntament el guió i la seqüència visual abans de generar l’àudio. Un revisor independent (subagent si n’hi ha) contrasta el contingut i el llibre d’estil; només l’agent principal integra les correccions.

## 5. Prova obligatòria de veu

Prioritzar la [generació nativa de so de ChatGPT i Codex](https://help.openai.com/ca-es/articles/20001764-generating-sound-in-chatgpt-and-codex), disponible en plans de pagament elegibles segons la documentació consultada el 31/12/2026, subjecta a límits. No és una API automatitzable documentada. No donar per garantits el català central, l’exportació WAV, un ID de veu fix, la generació de 110 segons seguits ni la disponibilitat a totes les interfícies de Codex. Comprovar-ho a l’aplicació d’escriptori abans de programar dependències. No clonar veus ni utilitzar una gravació de referència com a entrada.

Prova: generar tres mostres d’uns 20 segons amb veus femenines diferenciades, si la funcionalitat ho permet. Text comú:

> Durant l’entrenament, un model d’intel·ligència artificial aprèn a identificar patrons a partir de les dades. Però això no garanteix que funcioni bé davant de situacions noves. Per comprovar-ho, cal posar-lo a prova amb exemples nous.

Indicació de locució comuna:

> Narradora adulta de vídeos educatius per a docents i persones formadores. Parla en català central amb pronunciació genuïna, entonació orgànica, ritme conversacional moderat i pauses semàntiques. To proper, serè i professional, sense cadència robòtica, interferències fonètiques del castellà, to publicitari ni sobreactuació. Respecta íntegrament el text. Sense música ni efectes.

Desar els fitxers obtinguts localment si és possible, en el format disponible; convertir a WAV PCM amb FFmpeg si cal. Si només es pot obtenir àudio dins del projecte, verificar una via d’exportació autoritzada abans de continuar. Mesurar la durada, comparar els textos escoltats amb el guió, comprovar la pronúncia (vocals neutres, elisions, esses sonores), la prosòdia i la consistència. Fer una segona mostra amb la mateixa configuració en una sessió diferent i comparar el timbre. L’autor ha d’escoltar i aprovar la veu. Registrar el proveïdor, la configuració disponible, la indicació, el fitxer, la data i els límits observats. No inventar identificadors ni afirmar que una veu és idèntica sense verificar-la.

Generar les locucions completes per mòdul sempre que sigui possible, per mantenir la continuïtat del discurs. Si cal generar per fragments, comprovar el timbre i l’entonació als punts d’unió. Conservar els àudios aprovats i no regenerar-los en canviar únicament la part visual. No accelerar artificialment una veu massa llarga: revisar el guió i regenerar quan calgui.

Si la funció nativa no està disponible o el català no convenç, aturar la producció en massa i documentar el bloqueig. Es poden provar alternatives amb quota gratuïta (p. ex., Azure Joana/Alba, prèvia comprovació de condicions) o una locució humana autoritzada. No utilitzar Ona High/Piper com a substitució automàtica: la prova anterior no va satisfer el criteri de naturalitat. No contractar Remotion ni cap API, subscripció o servei de pagament sense aprovació expressa. No extreure ni automatitzar endpoints privats de la funció de so. La veu orgànica és un criteri de qualitat, no un requisit que s’hagi de rebaixar per complir la durada.

## 6. Motor de vídeo local gratuït

Codex en local (Windows o entorn equivalent), amb Node.js LTS, HTML/CSS/JavaScript o TypeScript, SVG, Playwright/Chromium i FFmpeg/ffprobe. Sense Remotion. No construir un editor de vídeo complet. Crear un visor local amb selecció de mòdul, reproducció, barra temporal, navegació per escena i estat de renderització. Previsualització i render han de compartir el mateix codi visual.

Usar una línia temporal explícita basada en fotogrames: el renderitzador ha de poder fixar qualsevol instant de manera determinista, sense dependre del rellotge real, de temporitzadors del navegador ni de descàrregues en el moment del render. Esperar que fonts i imatges locals estiguin carregades. Renderitzar cada fotograma en Chromium a resolució final (o canalitzar-los directament a FFmpeg) i sincronitzar amb la locució real. Exportar a 30 fps amb durada comuna d’àudio i vídeo; comprovar inici i final sense tallar la darrera paraula. No estirar o deformar fotografies. Fixar dependències i documentar instal·lació, versions i comandes. Calcular durada real amb ffprobe.

Proposta de directori en un repositori de producció independent o carpeta local separada del portfoli públic:

```text
fic-cdd-ia-videos/
  AGENTS.md
  README.md
  FLUX_TREBALL_VIDEOS.md
  SEGUIMENT.md
  package.json
  package-lock.json
  fonts/manifest.json
  guions/M1.json
  recursos/atribucions.json
  recursos/fotografies/
  recursos/svg/
  recursos/locucions/
  src/tema/
  src/escenes/
  src/visor/
  scripts/
  tests/
  sortides/M1/
```

Definir un esquema JSON validable amb `moduleId`, `sourceRevision`, `title`, `ideas[]` (ID, text, fonts, accent), `scenes[]` (ideaId, tipus, text, recursos, inici i final en fotogrames, animacions), `narration` (guió, fitxer, configuració de veu), `captions`, `credits` i `durationFrames`. Si una escena serveix a diverses idees, explicitar-ne les correspondències. El motor ha de permetre regenerar un mòdul, totes les escenes d’un mòdul o la col·lecció amb els mateixos components.

Comandes que cal implementar i documentar (són contractes proposats, no scripts existents): `npm run validate`, `npm run preview`, `npm run render -- M1`, `npm run render -- M1 --draft`, `npm run render:all`, `npm run qa -- M1`. Render de prova a resolució reduïda; render final a Full HD. Informar de percentatge i nombre de fotogrames processats, mòdul actual i errors; conservar la memòria cau per reprendre sense repetir feina. Excloure secrets, exportacions privades, àudios no aprovats, models, fotogrames temporals i MP4 pesants de Git. No publicar dades personals. No necessitar connexió a la xarxa per renderitzar si els recursos i locucions aprovats ja són locals.

## 7. Fotografies, llicències i accessibilitat

Reutilitzar les fotografies originals del portfoli si no hi ha cares visibles. Si cal substituir-ne una, escollir una fotografia gratuïta d’Unsplash (no Unsplash+) amb una funció didàctica, no només decorativa. Verificar visualment el retall i l’absència de cares, recuperar l’original amb resolució suficient i registrar autor, pàgina original, llicència, data i descripció. No generar fotografies amb IA. Atribució breu sota la imatge quan sigui llegible; crèdits complets i enllaços actius en la fitxa complementària. No donar una llicència de contingut global per suposada: verificar la del mòdul, les autoritzacions dels logotips i la separació dels drets de tercers.

Subtítols catalans VTT i SRT amb sincronització verificada contra l’àudio; màxim dues línies com a pauta, sense tapar elements essencials. No fixar-los sobre el vídeo principal si el reproductor permet activar-los; es pot lliurar una còpia amb subtítols integrats si l’EVA ho requereix. Transcripció lineal accessible, amb descripció dels elements gràfics necessaris, fonts i llicències. No confiar únicament en el color o el moviment. Comprovar contrast, llegibilitat en projecció i mòbil, absència de flaixos i navegació del visor amb teclat. Oferir control de reproducció, pausa i velocitat quan el reproductor ho permeti.

Normalització orientativa de la locució: -16 LUFS integrats i pic real màxim -1 dBTP; no afegir música o sons de fons. Verificar audibilitat, absència de talls, saturació i silencis inadequats. Documentar la participació de la IA en guió, codi i locució segons les tasques realment efectuades, diferenciant les decisions i revisions humanes. No copiar la declaració MMM de les diapositives com si descrivís la producció del vídeo.

## 8. Lots de treball amb Codex

| Lot | Tasca | Lliurable i condició de tancament |
|---|---|---|
| V01 | Preparar el projecte, llegir les fonts, inventariar les 53 idees i fer les proves de veu de 20 s | Manifest, entorn verificat, mostres i registre. Porta de validació: aprovació humana de la veu. |
| V02 | Redactar i revisar el guió M1, construir la línia temporal i els components mínims | Guió traçable, storyboard, visor i prova de render amb àudio real. |
| V03 | Completar el pilot M1 | MP4 de 100–120 s, subtítols, transcripció i crèdits; revisió visual, lingüística i sonora; aprovació humana del format. |
| V04–V17 | Produir un vídeo per lot en ordre M2A, M2B, M2C, M3, M4A, M4B, M5, M6, M7, M8, M9A, M9B, M10 i M11 | Guió, fitxa de fonts, render, QA i fitxers finals per mòdul. No tornar a dissenyar el format. |
| V18 | Auditoria transversal i correccions | 15 vídeos i 53 idees cobertes, durades verificades, coherència de veu, estil, fonts, llicències i accessibilitat. |
| V19 | Publicació autoritzada | Allotjament dels MP4 a Drive o EVA, permisos verificats, fitxes accessibles i enllaços comprovats. No publicar sense aprovació. |

V01–V03 són portes de qualitat: no iniciar la producció dels altres 14 vídeos fins que s’hagi aprovat el pilot. Els lots es poden subdividir si hi ha límits d’ús o problemes de render. Cada torn de Codex ha d’executar el lot assignat i registrar evidències reals; no limitar-se a anunciar intencions. Quan l’autor digui «continua», executar el primer lot pendent, excepte quan calgui aprovació de veu, pilot o publicació. Si una tasca es bloqueja, resoldre les parts independents sense afirmar que el lot s’ha tancat.

## 9. Verificació per vídeo

- Cobertura exacta de les idees vigents, amb la seva correspondència a fonts i diapositives; contrast independent del guió.
- Durada real entre 100 i 120 s; resolució, 30 fps, codecs, pista d’àudio, sincronia i absència de fotogrames negres accidentals.
- Comparació del text parlat amb el guió i subtítols; escolta íntegra humana abans de l’aprovació definitiva. No declarar escolta si només s’ha inspeccionat la forma d’ona o una transcripció automàtica.
- Revisió visual de tots els canvis d’escena, fotogrames intermedis i vídeo complet: desbordaments, retalls, encavalcaments, contrast, animacions i temps de lectura. Inspecció automàtica de caixes del DOM i proves de captures complementàries.
- Fotografies sense cares visibles i atribucions verificades, llicències, contrast gràfic, subtítols, transcripció i declaració real d’ús de la IA.
- Registrar versió de les fonts, hash dels fitxers aprovats, durada, incidències, comprovacions executades i pendents. No confondre comprovacions automatitzades amb aprovació humana.

Fitxers de lliurament per mòdul: `M1-idees-clau.mp4`, `M1.ca.vtt`, `M1.ca.srt`, `M1-transcripcio.html`, `M1-guio.json`, `M1-credits.md` i `M1-QA.md`. Adaptar el prefix a l’ID del mòdul. Conservar la locució aprovada en local.

## 10. Seguiment i instrucció inicial

Crear `SEGUIMENT.md` amb lot, mòdul, estat (pendent, en curs, bloquejat, renderitzat, verificat, aprovat), durada real, cobertura, fonts, veu, QA, decisió humana i següent acció. Actualitzar-lo després de cada lot. No confondre «renderitzat» amb «aprovat». Si s’usa Git, fer commits atòmics i verificar el commit publicat; no modificar els materials originals.

Copiar aquest protocol al projecte local de producció, amb accés de lectura al portfoli. Iniciar Codex amb aquesta indicació:

> Llegeix FLUX_TREBALL_VIDEOS.md, AGENTS.md i el llibre d’estil vigent del portfoli FIC CDD-IA. Executa V01: configura un projecte local gratuït sense Remotion, inventaria les idees clau vigents dels quinze vídeos i prova la generació nativa de locució femenina en català central d’OpenAI amb el fragment indicat. Genera mostres escoltables si la funció ho permet. No facis servir Piper com a alternativa automàtica, no contractis cap servei i no generis els quinze vídeos abans de validar la veu i el pilot. Documenta els resultats i els bloquejos reals a SEGUIMENT.md. Quan et digui «continua», executa el lot següent d’acord amb les portes de validació.

**Estat inicial:** protocol redactat; motor, proves d’àudio, vídeo pilot i producció encara no executats. La disponibilitat de català central, la consistència de veu i el mecanisme d’exportació de la funció nativa queden pendents de verificació. Els valors tècnics i la composició audiovisual són propostes fins que l’autor aprovi el pilot.
