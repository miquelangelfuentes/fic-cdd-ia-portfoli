# Producció dels vídeos d’idees clau amb Codex

**Protocol audiovisual v1.1, 31 de desembre de 2026.** Complementa el [flux de les presentacions](FLUX_TREBALL.md) i el [llibre d’estil 4.14](llibre_d_estil_formacio_modular_cdd_ia_v4_14.md). No modifica les presentacions, les guies ni les seves diapositives comunes. La locució queda descartada per decisió de l’autor després de provar la veu de Codex en català i considerar-la massa robòtica. Els vídeos seran íntegrament visuals i silenciosos. La resta de decisions audiovisuals s’han de validar amb el pilot.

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
- Conservar cada ID de diapositiva, referència OIA i pàgina del PDF, URL i versió consultada en el manifest del guió. No mostrar URL llargues ni codis tècnics innecessaris. Mostrar referències breus quan aportin context i donar els enllaços complets en la fitxa accessible.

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
| Àudio | Sense pista d’àudio: ni locució, ni música, ni efectes sonors |
| Text | En català; missatges autosuficients, contrast mínim 4,5:1 preferentment per a tot el text; cos orientatiu de 28–36 px a la graella de 1280 × 720, adaptat a la lectura en mòbil |
| Sortida | MP4 H.264, yuv420p, faststart, sense pista d’àudio; alternativa textual HTML accessible |

Composició comuna: portada d’uns 5 s amb identificació i títol del mòdul; desenvolupament d’uns 100 s amb les idees clau en l’ordre original; tancament d’uns 5 s amb identificació de la formació i crèdits breus. Adaptar la distribució a la complexitat i el nombre d’idees, sense afegir farciment. Els 110 s inclouen les transicions. No imposar una escena per frase ni tres escenes per idea. No afegir un bloc independent de contextualització o de transferència: integrar només el context necessari en cada idea.

Composicions reutilitzables: portada, missatge tipogràfic, fotografia contextual amb missatge, procés SVG, comparativa SVG, tancament. Fer aparèixer nodes i connexions d’acord amb la seqüència conceptual i el temps de lectura; mantenir el gràfic estable quan cal llegir-lo. No copiar una diapositiva densa ni recrear-la sencera. Respectar les icones funcionals reservades, la prohibició d’estrelles i espurnes i les llicències de Lucide; no redibuixar logotips. Fer servir el pack original quan correspongui.

## 4. Guió i revisió editorial

Redactar en català central natural, per a adults, amb un registre expositiu. Conservar les condicions, restriccions, responsabilitats i grau de certesa de totes les idees. No pressupostar que s’ha cursat un altre mòdul. Evitar estructures nominals bimembres, tríades mecàniques, preguntes retòriques repetides, eslògans, fórmules de transició artificials, repeticions i guions llargs. Revisar la terminologia amb el TERMCAT i els glossaris de les guies; fer servir «indicació» i «algoritme» quan pertoqui. Aplicar la pauta amb-veu-propia / Declauding si està disponible; altrament fer una lectura editorial independent i registrar-ho.

Orientació inicial: 100–150 paraules de contingut visible per vídeo, no una quota ni un límit que justifiqui ometre matisos. Fer visible la informació indispensable per entendre cada idea sense cap suport oral. Distribuir-la en unitats breus, amb frases completes i etiquetes gràfiques explícites. Evitar paràgrafs llargs, text telegràfic ambigu i duplicar el mateix missatge en títol, cos i gràfic.

Per a cada idea: ID original, text vigent, guió visual, text visible, recurs visual, accent, indicacions d’animació, temps de lectura, fonts i justificació de fidelitat. Revisar conjuntament el guió i la seqüència visual abans del render. Un revisor independent (subagent si n’hi ha) contrasta el contingut i el llibre d’estil; només l’agent principal integra les correccions.

## 5. Ritme visual i prova de lectura

La peça ha de comunicar totes les idees clau amb text, fotografies i SVG, sense necessitat d’escoltar-la. No incloure locució, música, efectes, pistes silencioses artificials, generadors de veu ni serveis de síntesi. La manca de veu no es compensa amb més efectes ni amb una successió de diapositives massa densa.

Distribució orientativa per vídeo de 110 segons: 5 s de portada, 100 s de desenvolupament i 5 s de tancament. Això permet aproximadament 33 s per idea si n’hi ha tres, 25 s si n’hi ha quatre i 20 s si n’hi ha cinc. Ajustar segons la complexitat; ampliar la portada o els crèdits si el text requereix més temps, sense superar els 120 s. Mantenir l’ordre de les idees i un indicador discret de progrés quan ajudi a situar-se (p. ex., «2/4»).

Proposta de pressupost de lectura per a cada pantalla: calcular el temps estable mínim a 120 paraules/minut més 1,5 s d’orientació visual (mínim 4 s). Comptar també les etiquetes dels SVG i les atribucions que apareixen per primera vegada. Si cal interpretar una comparativa o un esquema, reservar temps addicional; no comptar com a lectura estable el temps en què el text encara està apareixent o desapareixent. Per exemple, 24 paraules necessiten com a mínim 13,5 s, més el temps necessari per entendre el gràfic. Aquest llindar és una pauta de disseny pendent de validació humana, no un estàndard universal.

Prioritzar una sola unitat de significat per pantalla. Una idea pot desenvolupar-se en dues pantalles si és necessari; conservar els antecedents visuals quan s’afegeix una relació. Fer servir aparicions de frases completes, no efecte màquina d’escriure, text que es desplaça, karaoke o animació de cada paraula. Evitar text sobre fotografies que comprometi el contrast. La persona espectadora ha de poder comprendre el missatge a la primera reproducció; la pausa és un suport, no una condició per entendre’l.

Prova V01: construir i renderitzar una seqüència silenciosa de 20 s basada en la idea vigent M1 D33 (entrenament i generalització). Mostrar el missatge en català i una representació SVG de la diferència entre exemples d’entrenament i exemples de prova. No afegir contingut aliè a la font. Revisar el resultat a velocitat normal, a mida de projecció i en pantalla estreta; ajustar temps, mida del text i moviment. Registrar durada, finestres de lectura i incidències. El format definitiu s’aprova amb el pilot complet V03.

## 6. Motor de vídeo local gratuït

Codex en local (Windows o entorn equivalent), amb Node.js LTS, HTML/CSS/JavaScript o TypeScript, SVG, Playwright/Chromium i FFmpeg/ffprobe. Sense Remotion. No construir un editor de vídeo complet. Crear un visor local amb selecció de mòdul, reproducció, barra temporal, navegació per escena i estat de renderització. Previsualització i render han de compartir el mateix codi visual.

Usar una línia temporal explícita basada en fotogrames: el renderitzador ha de poder fixar qualsevol instant de manera determinista, sense dependre del rellotge real, de temporitzadors del navegador ni de descàrregues en el moment del render. Esperar que fonts i imatges locals estiguin carregades. Renderitzar cada fotograma en Chromium a resolució final (o canalitzar-los directament a FFmpeg) segons els temps de lectura i els esdeveniments d’animació. Exportar a 30 fps sense pista d’àudio (FFmpeg `-an`); comprovar que totes les frases es mantenen visibles el temps previst, inclosa la darrera. No estirar o deformar fotografies. Fixar dependències i documentar instal·lació, versions i comandes. Calcular durada real amb ffprobe.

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
  src/tema/
  src/escenes/
  src/visor/
  scripts/
  tests/
  sortides/M1/
```

Definir un esquema JSON validable amb `moduleId`, `sourceRevision`, `title`, `ideas[]` (ID, text, fonts, accent), `scenes[]` (ideaId, tipus, text, recursos, inici i final en fotogrames, animacions), `readingWindows` (intervals estables de lectura, recompte de paraules i temps mínim), `textAlternative`, `credits` i `durationFrames`. Si una escena serveix a diverses idees, explicitar-ne les correspondències. El motor ha de permetre regenerar un mòdul, totes les escenes d’un mòdul o la col·lecció amb els mateixos components.

Comandes que cal implementar i documentar (són contractes proposats, no scripts existents): `npm run validate`, `npm run preview`, `npm run render -- M1`, `npm run render -- M1 --draft`, `npm run render:all`, `npm run qa -- M1`. Render de prova a resolució reduïda; render final a Full HD. Informar de percentatge i nombre de fotogrames processats, mòdul actual i errors; conservar la memòria cau per reprendre sense repetir feina. Excloure secrets, exportacions privades, fotogrames temporals i MP4 pesants de Git. No publicar dades personals. No necessitar connexió a la xarxa per renderitzar si els recursos aprovats ja són locals.

## 7. Fotografies, llicències i accessibilitat

Reutilitzar les fotografies originals del portfoli si no hi ha cares visibles. Si cal substituir-ne una, escollir una fotografia gratuïta d’Unsplash (no Unsplash+) amb una funció didàctica, no només decorativa. Verificar visualment el retall i l’absència de cares, recuperar l’original amb resolució suficient i registrar autor, pàgina original, llicència, data i descripció. No generar fotografies amb IA. Atribució breu sota la imatge quan sigui llegible; crèdits complets i enllaços actius en la fitxa complementària. No donar una llicència de contingut global per suposada: verificar la del mòdul, les autoritzacions dels logotips i la separació dels drets de tercers.

Els textos en pantalla constitueixen el contingut principal, no subtítols. No generar VTT o SRT de locució inexistent. Proporcionar una alternativa textual HTML accessible per a cada vídeo, amb el contingut complet en ordre temporal, descripció dels elements gràfics necessaris, fonts i llicències. En vídeo preenregistrat només visual, aquesta alternativa cobreix la informació visual rellevant sense exigir una pista de veu (WCAG 2.2, 1.2.1). No confiar únicament en el color o el moviment. Comprovar contrast, llegibilitat en projecció i mòbil, absència de flaixos i navegació del visor amb teclat. Oferir control de reproducció, pausa i velocitat quan el reproductor ho permeti.

Verificar amb ffprobe que no hi ha cap flux d’àudio. Documentar la participació de la IA en guió, codi i recursos visuals segons les tasques realment efectuades, diferenciant les decisions i revisions humanes. No copiar la declaració MMM de les diapositives com si descrivís la producció del vídeo.

## 8. Lots de treball amb Codex

| Lot | Tasca | Lliurable i condició de tancament |
|---|---|---|
| V01 | Preparar el projecte, llegir les fonts, inventariar les 53 idees i construir una prova visual d’uns 20 s | Manifest, entorn verificat, prova silenciosa amb una idea clau del M1 i registre de llegibilitat. |
| V02 | Redactar i revisar el guió M1, construir la línia temporal i els components mínims | Guió traçable, storyboard, visor i prova de render sense àudio. |
| V03 | Completar el pilot M1 | MP4 silenciós de 100–120 s, alternativa textual i crèdits; revisió visual, lingüística i de ritme de lectura; aprovació humana del format. |
| V04–V17 | Produir un vídeo per lot en ordre M2A, M2B, M2C, M3, M4A, M4B, M5, M6, M7, M8, M9A, M9B, M10 i M11 | Guió, fitxa de fonts, render, QA i fitxers finals per mòdul. No tornar a dissenyar el format. |
| V18 | Auditoria transversal i correccions | 15 vídeos i 53 idees cobertes, durades verificades, coherència visual i de ritme, fonts, llicències i accessibilitat. |
| V19 | Publicació autoritzada | Allotjament dels MP4 a Drive o EVA, permisos verificats, fitxes accessibles i enllaços comprovats. No publicar sense aprovació. |

V01–V03 són portes de qualitat: no iniciar la producció dels altres 14 vídeos fins que s’hagi aprovat el pilot. Els lots es poden subdividir si hi ha límits d’ús o problemes de render. Cada torn de Codex ha d’executar el lot assignat i registrar evidències reals; no limitar-se a anunciar intencions. Quan l’autor digui «continua», executar el primer lot pendent, excepte quan calgui aprovació del pilot o de la publicació. Si una tasca es bloqueja, resoldre les parts independents sense afirmar que el lot s’ha tancat.

## 9. Verificació per vídeo

- Cobertura exacta de les idees vigents, amb la seva correspondència a fonts i diapositives; contrast independent del guió.
- Durada real entre 100 i 120 s; resolució, 30 fps, còdec, absència de pista d’àudio, temps de lectura i absència de fotogrames negres accidentals.
- Comparació del text visible amb el guió i l’alternativa textual; lectura íntegra del vídeo a velocitat normal abans de l’aprovació definitiva. Verificar que les animacions no obliguen a llegir més ràpid ni oculten informació essencial.
- Revisió visual de tots els canvis d’escena, fotogrames intermedis i vídeo complet: desbordaments, retalls, encavalcaments, contrast, animacions i temps de lectura. Inspecció automàtica de caixes del DOM i proves de captures complementàries.
- Fotografies sense cares visibles i atribucions verificades, llicències, contrast gràfic, alternativa textual i declaració real d’ús de la IA.
- Registrar versió de les fonts, hash dels fitxers aprovats, durada, incidències, comprovacions executades i pendents. No confondre comprovacions automatitzades amb aprovació humana.

Fitxers de lliurament per mòdul: `M1-idees-clau.mp4`, `M1-alternativa-textual.html`, `M1-guio.json`, `M1-credits.md` i `M1-QA.md`. Adaptar el prefix a l’ID del mòdul.

## 10. Seguiment i instrucció inicial

Crear `SEGUIMENT.md` amb lot, mòdul, estat (pendent, en curs, bloquejat, renderitzat, verificat, aprovat), durada real, cobertura, fonts, temps de lectura, QA, decisió humana i següent acció. Actualitzar-lo després de cada lot. No confondre «renderitzat» amb «aprovat». Si s’usa Git, fer commits atòmics i verificar el commit publicat; no modificar els materials originals.

Copiar aquest protocol al projecte local de producció, amb accés de lectura al portfoli. Iniciar Codex amb aquesta indicació:

> Llegeix FLUX_TREBALL_VIDEOS.md, AGENTS.md i el llibre d’estil vigent del portfoli FIC CDD-IA. Executa V01: configura un projecte local gratuït sense Remotion, inventaria les idees clau vigents dels quinze vídeos i genera una prova visual silenciosa d’uns 20 segons amb una idea del M1. No generis veu, música ni efectes; no contractis cap servei i no generis els quinze vídeos abans de validar el pilot. Documenta els resultats i els bloquejos reals a SEGUIMENT.md. Quan et digui «continua», executa el lot següent d’acord amb les portes de validació.

**Estat:** protocol v1.1 redactat. L’autor ha descartat la veu sintètica de Codex per la seva qualitat percebuda en català. La prova visual, el motor, el pilot i la producció dels vídeos silenciosos encara no s’han verificat. Els valors tècnics i la composició audiovisual són propostes fins que l’autor aprovi el pilot.
