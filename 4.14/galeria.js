"use strict";
const $=id=>document.getElementById(id);
const {tabs,rows,modules}=JSON.parse($("data").textContent);
const params=new URLSearchParams(location.search);
const icons=document.body.classList.contains("icons");
const fold=s=>String(s??"").toLocaleLowerCase("ca").normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim();
const node=(tag,text,cls)=>{const a=document.createElement(tag);if(cls)a.className=cls;if(text)a.textContent=text;return a};
const link=(text,url)=>{const a=node("a",text);a.href=url;return a};
const label=r=>r.m?r.m+" D"+r.d:"";
const makeImg=r=>{const img=node("img");img.alt=r.alt||r.t;img.loading="lazy";img.decoding="async";img.src=r.src;return img};
const color=c=>{const span=node("span"),swatch=node("i",null,"dot");swatch.style.setProperty("--color",c);swatch.setAttribute("aria-hidden","true");span.append(swatch,node("code",c));return span};
let selected=tabs.find(t=>t.id===params.get("tipus"))||tabs[0],shown=[];
for(const m of modules)$("m").add(new Option(m,m));
$("m").value=modules.includes(params.get("m"))?params.get("m"):"";
$("q").value=params.get("q")||"";
if(["title","name"].includes(params.get("ordre")))$("order").value=params.get("ordre");
function copyId(r,b){
 const previous=b.textContent;
 if(!navigator.clipboard){window.prompt("Copia l’identificador",r.id);return}
 navigator.clipboard.writeText(r.id).then(()=>{b.textContent="Copiat";setTimeout(()=>{b.textContent=previous},1700)}).catch(()=>window.prompt("Copia l’identificador",r.id));
}
function detail(r){
 const body=$("body");body.replaceChildren();
 const img=makeImg(r);if(r.type==="captures")img.classList.add("capture");img.loading="eager";body.append(img);
 const title=node("h2",r.t);title.id="modalTitle";body.append(title);
 if(r.desc&&r.desc!==r.t)body.append(node("p",r.desc));
 const id=node("p");id.append(node("code",r.id));if(r.color)id.append("  ",color(r.color));body.append(id);
 if(r.name)body.append(node("p",r.name));
 if(r.msg)body.append(node("p",r.msg));
 const nav=node("div",null,"links");
 if(r.slide)nav.append(link("Obre "+label(r),r.slide));
 for(const use of r.uses||[])nav.append(link("Obre "+r.m+" D"+use.d,use.url));
 if(r.original)nav.append(link("Veure l’original",r.original));
 if(r.serie)nav.append(link("Veure la sèrie",r.serie));
 if(r.license)nav.append(link("Llicència",r.license));
 const cp=node("button","Copia l’identificador","inline");cp.onclick=()=>copyId(r,cp);nav.append(cp);
 body.append(nav);$("detail").showModal();$("detail").scrollTop=0;
}
function item(r){
 if(!r.src){
  const div=node("div",null,"record");div.append(node("code",r.id));
  const p=node("p");p.append(r.t);
  if(r.original)p.append(" ",link("Original",r.original));
  if(r.slide)p.append(" ",link("Veure el canvi a "+label(r),r.slide));
  div.append(p);return div;
 }
 const a=node("article"),open=node("button",null,"preview");
 if(r.type==="captures")open.classList.add("screenshot");open.type="button";open.setAttribute("aria-label","Amplia "+r.t+(r.m?" a "+label(r):""));open.append(makeImg(r));
 open.onclick=()=>detail(r);a.append(open);
 const meta=node("div",null,"meta");meta.append(r.slide?link(label(r),r.slide):node("span","Ús funcional"));
 if(r.color)meta.append(color(r.color));
 a.append(meta,node("h2",r.t));
 if(r.uses?.length){const also=node("p");also.append("També a ");r.uses.forEach((v,i)=>{if(i)also.append(" i ");also.append(link("D"+v.d,v.url))});a.append(also)}
 if(r.name)a.append(node("p",r.name));
 const bar=node("div",null,"bar");bar.append(node("code",r.id));
 if(r.original)bar.append(link(icons?"SVG":r.type==="unsplash"?"Unsplash":"Font",r.original));
 else if(r.serie)bar.append(link("Sèrie",r.serie));
 a.append(bar);return a;
}
function render(){
 const free=selected.global;const m=free?"":$("m").value;
 $("m").disabled=!!free;if(free)$("m").value="";
 const q=fold($("q").value),parts=q.split(/\s+/).filter(Boolean);
 const matches=r=>{
   if(m&&r.m!==m&&!["retirades","funcionals"].includes(r.type))return false;
   const body=fold([label(r),r.t,r.id,r.name,r.desc,r.color].join(" "));
   return parts.every(w=>/^m\d+[abc]?$/.test(w)?fold(r.m)===w:/^d\d+$/.test(w)?("d"+r.d===w||r.uses?.some(v=>"d"+v.d===w)):body.includes(w));
 };
 const filtered=rows.filter(matches);
 for(const [j,t] of tabs.entries()){
   const b=$("cats").children[j];b.setAttribute("aria-pressed",String(t===selected));
   b.lastChild.textContent=String(rows.filter(r=>r.type===t.id&&(matches(r))).length);
 }
 shown=filtered.filter(r=>r.type===selected.id);
 const order=$("order").value;
 if(order!=="d")shown.sort((a,b)=>(order==="title"?a.t:a.name||a.id).localeCompare(order==="title"?b.t:b.name||b.id,"ca",{numeric:true}));
 $("note").textContent=selected.note;
 $("count").textContent=shown.length+" de "+rows.filter(r=>r.type===selected.id).length+" "+selected.count;
 $("empty").hidden=!!shown.length;
 $("export").disabled=!shown.length;
 $("items").classList.toggle("historical",selected.id==="retirades");
 $("items").replaceChildren(...shown.map(item));
 const u=new URL(location.href);u.search="";u.searchParams.set("tipus",selected.id);
 if(params.has("origen"))u.searchParams.set("origen",params.get("origen"));
 if(q)u.searchParams.set("q",$("q").value);if(m)u.searchParams.set("m",m);if(order!=="d")u.searchParams.set("ordre",order);
 try{history.replaceState(null,"",u)}catch{}
 document.dispatchEvent(new Event("fic-filter"));
}
for(const t of tabs){
 const b=node("button",t.name);b.append(node("span"));b.onclick=()=>{selected=t;render()};$("cats").append(b)
}
$("q").addEventListener("input",render);$("m").onchange=$("order").onchange=render;
$("reset").onclick=()=>{$("q").value="";$("m").value="";$("order").value="d";render();$("q").focus()};
$("detail").onclick=e=>{if(e.target===$("detail")){const b=e.target.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)e.target.close()}};
$("export").onclick=()=>{
 const table=[["Categoria","Mòdul","Diapositiva","Identificador","Títol","Crèdit","Color","Descripció","Estat o posició","Diapositiva de Google","Original","Miniatura"]];
 const url=s=>s?new URL(s,location.href).href:"";
 for(const r of shown)table.push([selected.name,r.m,r.d,r.id,r.t,r.name,r.color,r.desc,r.msg,[r.slide,...(r.uses||[]).map(u=>u.url)].filter(Boolean).join(" "),url(r.original),url(r.src)]);
 const quote=s=>'"'+String(s??"").replaceAll('"','""')+'"';
 const file=new Blob(["\uFEFF"+table.map(r=>r.map(quote).join(",")).join("\r\n")+"\r\n"],{type:"text/csv;charset=utf-8"});
 const a=link("CSV",URL.createObjectURL(file));a.download="FIC-4.14-"+selected.id+".csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
render();
