function comprova(doc, ref) {
  const tab = doc?.tabs?.[0]
  const body = tab?.body ?? tab?.documentTab?.body
  if (!Array.isArray(body?.content)) return ["No s’ha trobat el cos de la primera pestanya."]
  if (!ref?.titol || !ref.blocs || !Array.isArray(ref.orientacions) ||
      !Array.isArray(ref.indicadors) || !ref.glossari?.length) return ["Falta el patró del mòdul."]

  const errors = new Set()
  const apartats = [
    "1. Introducció",
    "2. Connexions amb les Orientacions",
    "3. Indicadors del marc de competència digital docent en IA",
    "4. Sessió guiada (2 hores)",
    "5. Pràctiques del mòdul (1 hora)"
  ]
  const parcial = "Tractament parcial d’altres indicadors"
  const subseccions = new Set([
    parcial, "Objectius de la sessió", "Materials de la sessió",
    "Preparació per a les persones formadores", "Conceptes que cal preparar",
    "Desenvolupament de la sessió (temps orientatius)", "Documentació del procés d’aprenentatge"
  ])
  const blocs = Object.keys(ref.blocs)
  const retols = ["Coneixements previs", ...blocs, (Math.max(...blocs.map(t => parseInt(t, 10))) + 1) + ". Pràctiques del mòdul", "Tancament"]
  const estils = tab.documentTab?.namedStyles ?? tab.namedStyles ?? doc.namedStyles
  const estilsPerNom = new Map((estils?.styles ?? []).map(s => [s.namedStyleType, s]))
  const normal = estilsPerNom.get("NORMAL_TEXT")
  const paragrafs = []
  const taules = []
  function recorre(elements, cella = null) {
    for (const element of elements) {
      if (element.paragraph) {
        const { elements: parts = [], paragraphStyle: ps = {} } = element.paragraph
        const runs = parts.map(e => e.textRun).filter(Boolean)
        const text = runs.map(r => r.content).join("").replace(/\n$/, "")
        const nom = ps.namedStyleType ?? "NORMAL_TEXT"
        const estil = estilsPerNom.get(nom)
        const p = {
          text, runs, nom, cella, lloc: element.startIndex ?? paragrafs.length + 1,
          ps: { ...normal?.paragraphStyle, ...estil?.paragraphStyle, ...ps },
          base: { ...normal?.textStyle, ...estil?.textStyle }
        }
        paragrafs.push(p)
        if (cella) cella.paragrafs.push(p)
      }
      if (element.table) {
        const taula = { inici: paragrafs.length, files: [], pare: cella, estils: element.table.tableRows.map(r => r.tableRowStyle) }
        taules.push(taula)
        for (const [f, fila] of element.table.tableRows.entries()) {
          const celles = []
          taula.files.push(celles)
          for (const [c, valor] of fila.tableCells.entries()) {
            const nova = { taula, f, c, paragrafs: [], estil: valor.tableCellStyle }
            celles.push(nova)
            recorre(valor.content, nova)
          }
        }
      }
    }
  }
  recorre(body.content)
  const ambText = p => Boolean(p.text.trim())
  const iniciGlossari = paragrafs.findIndex(p => !p.cella && p.text === ref.glossari[0])
  const final = iniciGlossari < 0 ? paragrafs.length : iniciGlossari
  const glossari = paragrafs.slice(final).filter(ambText).map(p => p.text)
  const canvi = ref.glossari.findIndex((t, i) => t !== glossari[i])
  if (canvi !== -1 || glossari.length !== ref.glossari.length) {
    errors.add("El text del glossari difereix del patró a partir del paràgraf " +
      ((canvi < 0 ? ref.glossari.length : canvi) + 1) + ".")
  }

  const cos = paragrafs.slice(0, final).filter(ambText)
  const fora = cos.filter(p => !p.cella)
  const titol = fora[0]
  if (titol?.text !== ref.titol || titol !== cos[0]) errors.add("El primer paràgraf ha de ser " + ref.titol)
  if (fora[1]?.text !== apartats[0]) errors.add("La introducció ha de seguir el títol.")
  const inicis = apartats.map(t => fora.findIndex(p => p.text === t))
  for (const [i, t] of apartats.entries()) {
    if (fora.filter(p => p.text === t).length !== 1) errors.add("Falta o es repeteix l’apartat " + t)
    else if (i && inicis[i] < inicis[i - 1]) errors.add("L’apartat està fora d’ordre. " + t)
  }
  function seccio(n) {
    const inici = inicis[n - 1]
    return inici < 0 ? [] : fora.slice(inici + 1, inicis.slice(n).find(i => i > inici) ?? fora.length)
  }
  const intro = seccio(1)
  const sessioGuiada = seccio(4)
  const preparacio = sessioGuiada.findIndex(p => p.text === "Preparació per a les persones formadores")
  if (preparacio < 0 || !sessioGuiada[preparacio+1]?.text ||
      sessioGuiada[preparacio+2]?.text !== "Conceptes que cal preparar") {
    errors.add("La preparació ha d’incloure un paràgraf propi abans dels conceptes.")
  }
  if (intro.length !== 2) errors.add("La introducció ha de tenir dos paràgrafs.")
  if (!/^En aquest mòdul(?:\s|[.,]|$)/u.test(intro[0]?.text ?? "")) errors.add('La introducció ha de començar amb "En aquest mòdul".')
  const pregunta = ref.titol.replace(/^Mòdul \d+[A-Z]?\.\s+/, "")
  if (intro.some(p => p.text.includes(pregunta))) errors.add("La introducció repeteix la pregunta del títol.")

  function avisa(p, missatge) {
    errors.add("Posició " + p.lloc + ' ("' + p.text + '"). ' + missatge)
  }
  const enunciats = new Map()
  const comentaris = new Set()
  for (const [n, oficials] of [[2, ref.orientacions], [3, ref.indicadors]]) {
    const contingut = seccio(n)
    const esCodi = p => /^(?:\[?OIA-|\d+\.[ABC]\.\d+\.\d+)/.test(p.text)
    const codis = contingut.filter(esCodi)
    const parcials = oficials.filter(t => /^\d+\.[BC]\./.test(t) || ref.parcials?.includes(t.split(" ")[0]))
    const iniciParcials = contingut.findIndex(p => p.text === parcial)
    if (n === 3 && contingut.filter(p => p.text === parcial).length !== Number(parcials.length > 0)) {
      errors.add("La subsecció d’indicadors parcials no correspon al patró.")
    }
    for (const [i, t] of oficials.entries()) {
      const codi = t.split(" ")[0]
      const p = codis[i]
      if (p?.text !== t) errors.add("Apartat " + n + ". L’enunciat " + codi + " falta, ha canviat o està fora d’ordre.")
      if (!p) continue
      enunciats.set(p, codi)
      const pos = contingut.indexOf(p)
      if (iniciParcials >= 0 && (pos > iniciParcials) !== parcials.includes(t)) avisa(p, "Indicador fora de la subsecció corresponent.")
      const seguent = contingut[pos + 1]
      if (!seguent || esCodi(seguent) || seguent.text === parcial) avisa(p, "Falta el paràgraf de desenvolupament.")
      else {
        comentaris.add(seguent)
        const despres = contingut[pos + 2]
        if (despres && !esCodi(despres) && despres.text !== parcial) avisa(despres, "El desenvolupament ocupa més d’un paràgraf.")
      }
    }
    for (const p of codis.slice(oficials.length)) avisa(p, "Enunciat addicional.")
  }

  function color(valor) {
    const rgb = valor?.color?.rgbColor
    if (!rgb) return undefined
    return "#" + ["red", "green", "blue"].map(k =>
      Math.round((rgb[k] ?? 0) * 255).toString(16).padStart(2, "0")).join("").toUpperCase()
  }
  const negre = "#111111"
  const taulesCos = taules.filter(t => t.inici < final && !t.pare)
  const [oia, marc, conceptes, sessio] = taulesCos
  if (taulesCos.length !== 4) errors.add("Calen dues capses de fonts i dues taules de sessió.")
  const fonts = [
    ["Orientacions per a l’ús de la intel·ligència artificial als centres educatius", 2026, "8382/ORIENTACIONS_US_IA.pdf"],
    ["Competència digital docent en intel·ligència artificial", 2025, "7714/"]
  ]
  for (const [j, t] of [oia, marc].entries()) {
    const [nom, any, cami] = fonts[j]
    const cel = t?.files[0]?.[0]
    const p = cel?.paragrafs[0]
    if (!p || t.files.length !== 1 || t.files[0]?.length !== 1 ||
       cos[cos.indexOf(p)-1]?.text !== apartats[j+1] ||
       p.text !== nom+" (Departament d’Educació i Formació Professional, "+any+")." ||
       color(cel.estil?.backgroundColor) !== "#F2F2F2" ||
       !p.runs.some(r => r.textStyle?.link?.url?.includes(cami))) errors.add("Reviseu la capsa de font de l’apartat "+(j+2)+".")
  }
  const nSegments = ref.segments ?? 8
  if (sessio?.files.length !== nSegments + 1) errors.add("Calen " + nSegments + " segments de desenvolupament.")
  if (!sessio?.estils[0]?.tableHeader) errors.add("La capçalera del desenvolupament s’ha de repetir a cada pàgina.")
  if (sessio?.estils.slice(1).some(fila => !fila?.preventOverflow)) errors.add("Una fila del desenvolupament es podria partir entre pàgines.")
  const dins = t => cos.filter(p => p.cella?.taula === t)
  const sessioText = sessio ? dins(sessio) : []
  const trobats = sessioText.filter(p => retols.includes(p.text)).map(p => p.text)
  if (trobats.length !== retols.length || retols.some((t, i) => trobats[i] !== t)) {
    errors.add("Els blocs de la sessió no coincideixen amb els de l’índex o estan fora d’ordre.")
  }
  const rang = /^Diapositiv(?:a \d+|es \d+-\d+)$/
  let minuts = 0
  let primera = 1
  for (const fila of sessio?.files.slice(1) ?? []) {
    const esquerra = fila[0]?.paragrafs ?? []
    const trams = esquerra.filter(p => rang.test(p.text))
    const temps = fila[1]?.paragrafs.filter(ambText).map(p => p.text).join(" ") ?? ""
    if (!/^\d+ min$/.test(temps)) errors.add("Durada no identificada a la fila de la diapositiva " + primera + ".")
    else minuts += parseInt(temps, 10)
    if (trams.length !== 1) {
      errors.add("Falta un rang únic a la fila que comença a la diapositiva " + primera + ".")
      continue
    }
    const p = trams[0]
    const [a, b] = p.text.match(/\d+/g).map(Number)
    if (a !== primera || b <= a) avisa(p, "El rang no és consecutiu o no té el format correcte.")
    primera = (b ?? a) + 1
    const descripcio = esquerra[esquerra.indexOf(p) + 1]
    if (!descripcio || !ambText(descripcio)) avisa(p, "La descripció ha d’anar just després del rang.")
  }
  if (sessio && minuts !== 120) errors.add("La sessió suma " + minuts + " minuts en lloc de 120.")

  const practiques = new Set(seccio(5))
  for (const p of cos) {
    const { text, cella } = p
    const font = Boolean(cella) && (cella.taula === oia || cella.taula === marc)
    const cap = !font && cella?.f === 0
    const bloc = cella?.taula === sessio && Boolean(cella) && retols.includes(text)
    const pas = practiques.has(p) && /^\d+\. /.test(text)
    const sub = !cella && (subseccions.has(text) || /^Opció \d+\. /.test(text))
    const h = p === titol ? 1 : !cella && apartats.includes(text) ? 2 : sub ? 3 : bloc ? 4 : 0
    const nom = h ? "HEADING_" + h : "NORMAL_TEXT"
    if (p.nom !== nom) avisa(p, "Estil " + p.nom + " en lloc de " + nom + ".")
    if (p.ps.lineSpacing !== 115) avisa(p, "Interlineat diferent d’1,15.")
    const mida = cella ? ((font || cap || bloc) ? 10 : 9) : [11, 18, 14, 12][h]
    const codi = enunciats.get(p)
    const negreta = Boolean(h || cap || codi || pas || rang.test(text) ||
      (cella && cella.taula === conceptes && cella.c === 0))
    const accent = Object.hasOwn(ref.blocs, text) && bloc ? ref.blocs[text].toUpperCase() : undefined
    const prefix = accent ? text.match(/^\d+[ab]?\. /)?.[0].length ?? 0 : 0
    const fons = color(cella?.estil?.backgroundColor)
    if (cap && fons && fons !== negre) avisa(p, "El fons de la capçalera ha de ser " + negre + ".")
    let inici = 0
    for (const r of p.runs) {
      const fi = Math.min(text.length, inici + r.content.length)
      if (fi <= inici) break
      const estil = { ...p.base, ...r.textStyle }
      const rgb = color(estil.foregroundColor)
      const fragment = text.slice(inici, fi)
      if (fragment.trim()) {
        if (estil.weightedFontFamily?.fontFamily !== "Inter") avisa(p, "La família tipogràfica ha de ser Inter.")
        if ((estil.fontSize?.magnitude ?? 11) !== mida) avisa(p, "La mida ha de ser " + mida + " pt.")
        if (negreta && !estil.bold) avisa(p, "Falta la negreta.")
        if ((comentaris.has(p) || intro.includes(p)) && estil.bold) avisa(p, "El paràgraf ha d’anar en rodona sense negreta.")
        if (estil.link && estil.underline === false) avisa(p, "L’enllaç no està subratllat.")
        if (codi && inici < codi.length) {
          const url = estil.link?.url
          if (!url) avisa(p, "Falta l’enllaç del codi " + codi + ".")
          else if ((codi.startsWith("[OIA-") || /^\d+\.[BC]\./.test(codi)) && !/#page=\d+/.test(url)) {
            avisa(p, "L’enllaç del codi no identifica la pàgina de la font.")
          }
        }
      }
      if (accent) {
        if (inici < prefix && rgb !== negre) avisa(p, "El número, el punt i l’espai han de ser " + negre + ".")
        if (fi > prefix && rgb !== accent) avisa(p, "El nom del bloc ha de tenir el color " + accent + ".")
      } else if (fragment.trim() && rgb !== (cap ? "#FFFFFF" : negre)) {
        avisa(p, "El color del text ha de ser " + (cap ? "#FFFFFF" : negre) + ".")
      }
      inici = fi
    }
  }
  return [...errors]
}
// FI COMPROVA

import { readFileSync } from "node:fs"
import { pathToFileURL } from "node:url"
export { comprova }

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  try {
    const [, , modul, fitxer] = process.argv
    if (!modul || !fitxer) throw new Error("Ús: node valida-guies-414.mjs M1 document.json")
    const llegeix = ruta => JSON.parse(readFileSync(ruta, "utf8").replace(/^\uFEFF/, ""))
    const patrons = llegeix(new URL("./Patro-guies-4.14.json", import.meta.url))
    if (!Object.hasOwn(patrons, modul)) throw new Error("Mòdul sense patró. " + modul)
    const errors = comprova(llegeix(fitxer), patrons[modul])
    console.log(JSON.stringify(errors, null, 2))
    if (errors.length) process.exitCode = 1
  } catch (error) {
    console.error(error.message)
    process.exitCode = 2
  }
}
