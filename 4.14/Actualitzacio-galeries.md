# Com s’actualitzen les galeries de la versió 4.14

La sincronització s’executa a petició de l’equip autor. Google Slides conserva els originals. L’script treballa en una còpia del repositori i no modifica Drive.

1. Després de la revisió, exporteu les presentacions que han canviat en PDF i obteniu-ne el JSON natiu amb Google Slides. Deseu-los fora del repositori en una carpeta privada amb els noms `postM4B.pdf` i `postM4B.json` per al M4B, i així successivament. Feu servir la mateixa revisió per als dos fitxers.
2. En aquesta carpeta, indiqueu a `visible.json` quines diapositives s’han de regenerar. Per al canvi de la D27 del M4B, el contingut és `{"M4B":[27]}`. Si ha canviat l’ordre o el nombre de pàgines, primer cal ajustar el mapa de diapositives, els segments i les galeries dels mòduls afectats.
3. Actualitzeu les dades de procedència i els recursos aprovats. Les fotografies es registren a `imatges/fotografies.csv`, les captures i altres imatges a `imatges/recursos.csv` i les icones a `../seguiment/ICONES-LUCIDE.csv`. Manteniu els SVG de cada sèrie, les miniatures i els registres de retirades. Si una captura no té miniatura pública, conserveu el camp buit. El mapa de `diapositives.csv` identifica cada diapositiva pel seu ID natiu.
4. Executeu l’actualització des de l’arrel del repositori amb Python 3.10 o posterior. El renderitzat requereix Pillow i pypdfium2.

```sh
python 4.14/actualitza-galeries.py --entrada "carpeta privada"
python 4.14/actualitza-galeries.py --entrada "carpeta privada" --comprova
```

Sense `--entrada` es processen només els inventaris. L’script actualitza les galeries dels mòduls, la portada si ha canviat la D1 i les dues auditories. Conserva els usos compartits d’una imatge. Comprova els resultats amb `4.14/comprova.py` i desfà les escriptures d’aquesta execució si falla la validació. Amb `--comprova` informa de les pàgines pendents sense escriure-les.

Reviseu les pàgines generades, els enllaços i la disposició de les diapositives. Publiqueu els canvis validats en una sola revisió i comproveu el desplegament a GitHub Pages. Manteniu els PDF, els JSON natius i les credencials fora del repositori públic.
