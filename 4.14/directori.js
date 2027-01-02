function showDirectory(initial, query, modules) {
  const {data,files} = modulsFIC;
  const get = key => document.getElementById('dir-'+key);
  const search = get('q');
  const fold = s => s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').trim();
  const drive = name => 'https://drive.google.com/drive/search?q='+encodeURIComponent('title:"'+name+'"');
  const ids = new Map(modules.map(([id])=>[id.toUpperCase(),id]));
  const names = new Map(modules.map(([id,title])=>[id.toUpperCase(),title]));
  const address = (m,n) => data[m].presentacio+'#slide=id.'+data[m].pagines[n-1];
  const link = (label,url) => {
    const a = document.createElement('a');
    a.textContent = label;
    a.href = url;
    return a;
  };
  const path = m => '#directori/'+m+(search.value?'?'+new URLSearchParams({q:search.value}):'');
  let active = initial;
  const changing = document.activeElement?.closest('#dir-codes');
  search.value = query;
  function draw() {
    const q = fold(search.value);
    const matches = Object.keys(data).filter(m => {
      const x = data[m];
      if (ids.has(q.toUpperCase())) return m===q.toUpperCase();
      return fold([m,names.get(m),x.titol,...x.termes,...x.segments.map(r=>r[2]),x.material[1],...files[m]].join(' ')).includes(q);
    });
    if (matches.length && !matches.includes(active)) active = matches[0];
    const m = active, x = data[m];
    get('return').href = '#'+ids.get(m);
    get('return').textContent = 'Torna al visor del '+m;
    get('count').textContent = matches.length+(matches.length===1?' mòdul':' mòduls');
    get('panel').hidden = !matches.length;
    get('empty').hidden = !!matches.length;
    get('codes').replaceChildren(...matches.map(code => {
      const a = link(code,path(code));
      a.title = names.get(code);
      a.setAttribute('aria-label',code+'. '+names.get(code));
      if (code===m) a.setAttribute('aria-current','page');
      return a;
    }));
    if (!matches.length) return;
    get('heading').textContent = m+'. '+x.titol;
    get('actions').replaceChildren(link('Presentació 4.14',x.presentacio),
      link('Cerca la guia a Drive',drive(m+' - Guia docent 4.14')),link('Cerca el ZIP a Drive',drive(x.zip)));
    if (x.fitxa) get('actions').append(link('Cerca les fitxes editables a Drive',drive(x.fitxa)));
    get('d').max = x.diapositives;
    get('d').value = 1;
    get('max').textContent = 'de '+x.diapositives;
    get('material').textContent = x.material[1]+' '+x.material[0]+'.';
    get('fname').textContent = x.zip+' ('+x.n+' fitxers)';
    get('files').open = false;
    for (const [id,arr] of [['terms',x.termes],['list',files[m]]]) {
      get(id).replaceChildren(...arr.map(t=>{
        const li = document.createElement('li');
        li.textContent = t;
        return li;
      }));
    }
    get('blocks').replaceChildren(...x.segments.map(([i,j,t,range,color])=>{
      const li = document.createElement('li'), name = document.createElement('span');
      const num = document.createElement('b');
      num.textContent = t.match(/^\d+[ab]?\. /)?.[0]||'';
      name.style.color = color;
      name.append(num,t.slice(num.textContent.length));
      li.append(link(range,address(m,i)),name);
      return li;
    }));
    const next = x.segments.at(-1)[1]+1;
    get('tail').replaceChildren();
    if (next<=x.diapositives) get('tail').append(link('Continua la presentació a partir de la D'+next,address(m,next)));
    get('related').textContent = 'Recursos del '+m;
    get('resources').replaceChildren(link('Pràctiques','./practiques.html#'+m),link('Idees clau','./idees-clau.html#'+m),
      link('Guió i locució','./guions.html#'+m),link('Guió gràfic','./storyboards.html#'+m),
      link('Vídeo','./videos.html#'+m),link('Imatges','./imatges.html?m='+m),link('Icones Lucide','./icones.html?m='+m));
    get('series').replaceChildren(...x.icones.map(i=>link('D'+i,
      'https://github.com/miquelangelfuentes/fic-cdd-ia-portfoli/blob/main/seguiment/lucide/4.14/'+m+'/'+m+'-D'+(x.series?.[i]??i)+'.svg')));
  }
  search.oninput = () => {
    draw();
    history.replaceState(history.state,'',path(active));
    document.dispatchEvent(new CustomEvent('fic-module',{detail:active}));
  };
  get('reset').onclick = () => {search.value=''; search.oninput(); search.focus();};
  get('form').onsubmit = e => {e.preventDefault();location.href=address(active,Number(get('d').value));};
  draw();
  if (changing) get('codes').querySelector('[aria-current]')?.focus({preventScroll:true});
  else window.scrollTo({top:0,behavior:'instant'});
}
