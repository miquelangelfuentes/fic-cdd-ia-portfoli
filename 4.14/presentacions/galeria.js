(()=>{
 const $=s=>document.querySelector(s), section=$('main section'),slides=[...section.querySelectorAll('button.slide')],views=[...document.querySelectorAll('.views button')],isDeck=slides.length>0;
 const key='fic-vista-'+(isDeck?'diapositives':'moduls');
 function setView(v){
  section.classList.toggle('list',v==='llista');
  for(const b of views)b.setAttribute('aria-pressed',String(b.dataset.view===v));
  try{localStorage.setItem(key,v)}catch{}
 }
 let view='graella';try{if(localStorage.getItem(key)==='llista')view='llista'}catch{}setView(view);
 for(const b of views)b.onclick=()=>setView(b.dataset.view);
 if(!isDeck)return;
 document.body.dataset.currentModule=section.dataset.code;
 const d=$('dialog'),pic=$('#full'),q=$('#query'),prev=$('#prev'),next=$('#next'),title=$('#position'),src=$('#original'),body=$('#transcript'),filter=$('#block');
 let current=null,shown=slides;
 const fold=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’‘]/g,"'");
 function search(){
  const s=fold(q.value.trim()),num=s.match(/^(?:d\s*)?(\d+)$/);
  shown=slides.filter((b,i)=>{
   let match=(!filter.value||b.dataset.block===filter.value)&&(num?Number(num[1])===i+1:fold(b.textContent).includes(s));
   b.hidden=!match;return match;
  });
  $('#total').textContent=shown.length+' de '+slides.length;
  $('#empty').hidden=!!shown.length;
 }
 q.oninput=filter.onchange=search;$('#reset').onclick=()=>{filter.value=q.value='';search();q.focus()};
 $('#text').onchange=e=>section.classList.toggle('with-text',e.target.checked);
 function open(b){
  if(!b)return;
  current=b;let i=shown.indexOf(b);pic.src=b.firstElementChild.src;pic.alt=b.querySelector('.scene-title').textContent;
  title.textContent=section.dataset.code+' · D'+b.dataset.n+' de '+slides.length;
  src.href=b.dataset.url;body.textContent=b.querySelector('.desc').textContent;
  prev.disabled=i<=0;next.disabled=i>=shown.length-1;
  if(!d.open)d.showModal();
  history.replaceState(null,'','#D'+b.dataset.n);
 }
 slides.forEach(b=>b.onclick=()=>open(b));prev.onclick=()=>open(shown[shown.indexOf(current)-1]);next.onclick=()=>open(shown[shown.indexOf(current)+1]);
 d.onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();(e.key==='ArrowRight'?next:prev).click()}};
 $('#close').onclick=()=>d.close();d.onclick=e=>{if(e.target===d&&e.clientX<d.getBoundingClientRect().left||e.target===d&&e.clientX>d.getBoundingClientRect().right)d.close()};
 d.onclose=()=>{history.replaceState(null,'',location.pathname+location.search);current?.focus({preventScroll:true});current?.scrollIntoView({block:'nearest'})};
 function loadSlide(){const m=location.hash.match(/^#D(\d+)$/i);if(m)open(slides[+m[1]-1])}loadSlide();window.addEventListener('hashchange',loadSlide);
})();