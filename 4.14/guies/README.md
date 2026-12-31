# Com revisar una guia docent 4.14

La [pauta de les guies](Llibre-estil-guies-4.14.md) fixa l’ordre dels apartats, el format i els criteris de redacció. El [patró dels 15 mòduls](Patro-guies-4.14.json) conserva els títols, els enunciats oficials de les orientacions i dels indicadors, i els colors de cada bloc. El títol del glossari permet localitzar-lo. Cada paràgraf posterior té una empremta SHA-256 per detectar canvis sense publicar les definicions.

El camp `parcials` permet declarar els indicadors addicionals de nivell A al costat dels B i C. El validador comprova que figurin sota "Tractament parcial d’altres indicadors" i que cada enunciat coincideixi amb el patró.

## Format del document natiu

Obteniu el JSON complet de Google Docs amb les pestanyes i els estils. Conserveu-lo en una carpeta privada. Des del directori que conté aquest fitxer, executeu el validador amb Node.js. No cal instal·lar cap paquet addicional.

```sh
node valida-guies-414.mjs M1 "/ruta/privada/document.json"
```

Canvieu M1 pel codi que correspongui. Una llista buida indica que el document passa les comprovacions programades. Si el glossari difereix del patró, contrasteu la guia amb l’original i preserveu el text validat.

## Paginació del PDF

La comprovació del PDF requereix Python 3.10 o posterior i PDFium. El fitxer ha de contenir text que es pugui extreure.

```sh
python -m pip install "pypdfium2>=5,<6"
python valida-pdf.py "/ruta/privada/guia.pdf"
python valida-pdf.py --json "/ruta/privada/guia.pdf"
```

El control detecta si hi ha text fora de la pàgina. Revisa els vuit segments de la taula de desenvolupament, la continuïtat dels rangs, les línies del cos de cada segment i la durada de la sessió guiada. Els temps només pertanyen a la guia. Els dos validadors tornen 0 si no hi ha avisos, 1 si cal revisar el document i 2 si hi ha un error d’execució.

## Lectura independent

Llegiu la guia en ordre, sense consultar la presentació. Comproveu que la finalitat de cada activitat s’entén abans de demanar cap material i que els tres primers apartats no donen cap cas per sabut. Després, contrasteu els segments amb les diapositives reals i comproveu visualment els salts de pàgina, les capses de referència i les files de les taules. La validació automàtica pot dependre de l’ordre d’extracció del text.

