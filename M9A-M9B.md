# M9A i M9B. Què podem delegar i com ho comprovem?

[Presentació M9A](https://docs.google.com/presentation/d/1H_2G_ag-_biBKFpVaVwXkl8eMtroxttHZVxvboRG9-o/edit) · [Presentació M9B](https://docs.google.com/presentation/d/1cXTMUvGUrR5aGwSrvdUlAJKc0k0JUIhgQaWSzV1SRtM/edit) · [Matriu d’objectius i accents](llibre_d_estil_formacio_modular_cdd_ia_v4_13.md) · [Fitxes de pràctica](https://miquelangelfuentes.github.io/fic-cdd-ia-portfoli/practiques.html#M9A)

## Decisió didàctica

A l’M9A, cada docent produeix i comprova una nota i una taula. A l’M9B, decideix si permetria una operació que afecta documents. El canvi de responsabilitat entre les dues sessions es pot presentar amb una pregunta. Què canvia entre suggerir el nom d’un fitxer i poder canviar-lo?

L’[indicador 1.A.2.1](https://projectes.xtec.cat/ia/competencia-digital-docent-intelligencia-artificial/d1-comprensio-us-segur-ia/d1-etapa-basica/) requereix utilitzar eines. La prova directa és el treball amb Gemini i Gemini Notebook. L’[indicador 4.A.2.1](https://projectes.xtec.cat/ia/competencia-digital-docent-intelligencia-artificial/dimensio-4-desenvolupament-professional-ia/d4-etapa-basica/) requereix reflexionar sobre beneficis, limitacions i riscos per a la pràctica docent i el desenvolupament professional. Les dues sessions demanen una decisió argumentada. Les associacions per objectiu són una proposta didàctica local.

## M9A

**Pregunta inicial.** Una docent visitant sap anglès i arriba per primer cop al centre. Què ha de saber per trobar el grup i respondre a les consultes dels tallers? Feu una primera versió sense IA. Anoteu el temps estimat i marqueu quines expressions i xifres comprovareu.

### Gemini. Una traducció que serveixi per arribar al lloc correcte

1. Doneu els fragments ficticis N1-N7. Demaneu una síntesi de tres frases, una ampliació sobre les places i una redacció alternativa en forma de preguntes i respostes. Identifiqueu la font de cada informació afegida.
2. Traduïu N1 sense donar cap pista sobre els rètols. Després afegiu que els taulells del vestíbul diuen "Consergeria" i "Secretaria". Conserveu les dues versions encara que coincideixin.
3. Per evitar que el grup conegui la resposta, reserveu abans de la demostració dues persones que no hagin vist N1. Mostreu a cadascuna una versió i els mateixos dos rètols. Pregunteu "On aniries i quina paraula t’ho indica?". Si tothom coneix el cas, canvieu el punt de trobada i els rètols abans de fer la prova.
4. Escolliu la versió final. Si totes dues funcionen, expliqueu què fa innecessari el canvi. Si cap funciona, reviseu la indicació i torneu-la a provar. Dues respostes orienten la revisió del text, però no permeten comparar el rendiment general dels models.

**Exemple acceptable.** "Meet us on Friday at 9 am in the entrance hall, at the desk marked ‘Consergeria’." També és vàlida qualsevol versió que permeti reconèixer el lloc i conservi el dia i l’hora.

### Gemini Notebook. Quantes peticions podem atendre?

Introduïu l’oferta i la demanda per separat. Demaneu el saldo de cada taller i la font de les xifres. Abans d’afegir un canvi, anticipeu quines files modificarà. Recalculeu-les sense l’eina. El saldo és el nombre de places menys el de peticions.

| Moment | Ràdio | Teatre | Ciència | Art | Total |
|---|---:|---:|---:|---:|---:|
| A i B. Oferta i peticions | 12 − 18 = −6 | 12 − 12 = 0 | 12 − 12 = 0 | 6 − 6 = 0 | −6 |
| C. Quatre places més de ràdio | 16 − 18 = −2 | 0 | 0 | 0 | −2 |
| D. Dues places més d’art i dos canvis voluntaris de ràdio a art | 16 − 16 = 0 | 0 | 0 | 8 − 8 = 0 | 0 |

La simulació de la diapositiva 40 és una alternativa a D. Si només s’afegeixen les dues places d’art, sobren dues places d’art i falten dues de ràdio. El total també és zero. Pregunteu què es pot comunicar abans de conèixer les preferències. Una plaça disponible no equival a una assignació individual confirmada.

**Transferència.** Sense IA, repetiu la decisió amb 20 places de música i 10 de teatre, i 17 i 13 peticions, respectivament. S’obtenen +3 i −3. Abans de canviar ningú de taller cal consultar les persones afectades. Un company revisa la justificació i indica una dada que l’avala o que hi falta.

## M9B

**Pregunta inicial.** Un equip vol obtenir còpies de trenta documents amb noms descriptius. Quines decisions corresponen al docent en cada modalitat? Treballeu només amb el cas fictici, sense activar agents ni connectar comptes.

| Modalitat | Què fa l’eina? | Què comprova el docent? |
|---|---|---|
| Assistent | Proposa noms en una resposta de text. | Contrasta les propostes amb els documents. |
| Regla fixa | Aplica una convenció definida prèviament. | Revisa la selecció, les excepcions i les coincidències de noms. |
| Agent simulat | Proposa una seqüència i pot requerir permisos per executar-la. | Decideix què pot llegir, on podria escriure i en quin moment s’hauria d’aturar. |

### Pràctica individual de 60 minuts

Escolliu l’auditoria d’un cas o el redisseny d’un procés. En tots dos itineraris feu explícits el resultat esperat, l’accés mínim, un criteri d’aturada i la manera de verificar la recuperació.

1. **Necessitat.** Justifiqueu per què caldria delegar la tasca. Què es podria resoldre amb una regla fixa?
2. **Abast.** Distingiu la lectura dels documents, la proposta de noms i la creació de còpies. Manteniu els originals fora de les operacions d’escriptura.
3. **Incidència.** Dues còpies tindrien el mateix nom. Abans de veure el model de resposta, trieu si cal continuar, aturar o demanar una decisió. Indiqueu quina evidència us faria canviar d’opinió.
4. **Decisió.** Justifiqueu l’alternativa. Expliqueu com comprovaríeu que els originals es mantenen intactes i que cada còpia té un origen identificable. Incloeu el cost de supervisió i una habilitat que voleu continuar exercint.

**Proposta per a la posada en comú.** Intercanvieu les decisions. Canvieu una sola condició del cas, per exemple, la carpeta de destinació passa a ser compartida. Reviseu l’autorització i expliqueu què ha canviat. La simulació permet observar el raonament sobre riscos. Si l’M9B es cursa de manera independent, per recollir també evidència directa de l’1.A.2.1 es pot demanar a una eina autoritzada que sintetitzi el registre fictici de la prova i contrastar-lo amb l’original, sense accés a fitxers reals.

## Com valorar les evidències

| Evidència | Criteri observable | Pregunta de retorn |
|---|---|---|
| Nota bilingüe | Conserva dia, hora, lloc i estat de les places. Justifica una tria amb la prova dels rètols. | Quina paraula ha ajudat a trobar el taulell? |
| Taula de saldos | Relaciona fonts, conserva les 48 peticions i detecta un dèficit encara que el total sigui zero. | Quina fila obliga a revisar el missatge? |
| Auditoria o redisseny | Delimita permisos, concreta una aturada i descriu com recuperar i comprovar el resultat. | Què faríeu abans que el canvi afectés altres persones? |
| Reflexió professional | Identifica un benefici o la seva absència, una limitació, una persona afectada, una mesura i una habilitat que cal mantenir. | En quina tasca real comprovareu si la decisió funciona? |

Si falta evidència, demaneu una revisió concreta. Per exemple, si només consta el saldo total, feu comparar ràdio i art. En una sessió posterior, recupereu una decisió i pregunteu què ha canviat. Separeu sempre temps estimat, temps observat i qualitat del resultat.

## Fonament i límits de la proposta

- **Temps de treball.** L’[assaig de l’EEF sobre preparació de classes de ciències](https://educationendowmentfoundation.org.uk/projects-and-evaluation/projects/choices-in-edtech-using-generative-ai-chatgpt-for-ks3-science-lesson-preparation-2024-teacher-choices-trial) va observar una reducció del 31 % del temps de preparació en el grup amb ChatGPT i una guia. El resultat correspon a aquella tasca i població. Els minuts de l’M9A són simulats i no prediuen l’estalvi amb Gemini.
- **Pràctica i retorn.** La [guia de desenvolupament professional de l’EEF](https://d2tic4wvo1iusb.cloudfront.net/eef-guidance-reports/effective-professional-development/EEF-Effective-Professional-Development-Guidance-Report.pdf#page=8) destaca la recuperació d’aprenentatges, l’assaig, el retorn i la planificació. D’aquí ve la seqüència de prova inicial, comprovació entre iguals i nova aplicació.
- **Traducció.** La [recerca sobre el context en traducció automàtica](https://aclanthology.org/2023.acl-long.36/) estudia quan el context lingüístic condiciona la interpretació. El cas dels rètols és una adaptació didàctica sobre el context físic. No pressuposa cap errada de Gemini.
- **Autonomia.** [Bastani i col·laboradors](https://hamsabastani.github.io/education_llm.pdf#page=1) van estudiar l’ús de tutors generatius en matemàtiques de secundària. El rendiment amb ajuda i el posterior sense ajuda poden divergir. La prova de transferència és una decisió prudent de disseny, no una extrapolació dels efectes a docents.
- **Supervisió.** El [marc docent de la UNESCO](https://www.unesco.org/en/articles/ai-competency-framework-teachers?hub=365) i les [orientacions de la Comissió Europea](https://education.ec.europa.eu/focus-topics/digital-education/actions/plan/ethical-guidelines-for-educators-on-using-artificial-intelligence) emmarquen la responsabilitat humana i l’ús crític de la IA. La col·lisió de noms és un cas proposat per concretar aquests principis.
