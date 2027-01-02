(() => {
  const nav = document.getElementById('fic-nav');
  const menu = nav.querySelector('details');
  const summary = menu.querySelector('summary');
  const home = nav.querySelector('.fic-brand').href;
  const root = new URL('.', home);
  const portfolio = !!document.getElementById('module-select');
  const original = new URLSearchParams(location.search).get('origen');
  const code = value => /^M(?:1[01]?|2[ABC]|3|4[AB]|[5-8]|9[AB])$/i.test(value) ? value.toUpperCase() : '';
  const viewerId = m => m.startsWith('M9') ? m.toLowerCase() : 'm' + m.slice(1);
  function closeMenu() {
    menu.open = false;
    summary.focus({preventScroll:true});
  }
  nav.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menu.open) closeMenu();
  });
  document.addEventListener('click', e => {
    if (!menu.open) return;
    if (!nav.contains(e.target)) menu.open = false;
    else if (e.target.closest('a')) closeMenu();
  });
  const end = document.createElement('div');
  end.id = 'fic-end';
  end.innerHTML = '<a href="#fic-nav">Índex del web</a><a data-path="index.html">Torna al portfoli</a>';
  document.querySelector('main,body>article').after(end);
  end.firstChild.addEventListener('click', e => {
    e.preventDefault();
    menu.open = true;
    summary.focus({preventScroll:true});
    window.scrollTo({top:0,behavior:'instant'});
  });
  nav.addEventListener('click', e => {
    const link = e.target.closest('a');
    if (link && link.href === location.href && !e.ctrlKey && !e.metaKey) {
      e.preventDefault();
      window.scrollTo({top:0,behavior:'instant'});
    }
  });
  menu.addEventListener('toggle', () => {
    if (menu.open) nav.querySelector('.fic-map').scrollTop = 0;
  });
  menu.addEventListener('focusout', e => {
    if (e.relatedTarget && !menu.contains(e.relatedTarget)) menu.open = false;
  });
  const block = Array.from(nav.querySelectorAll('.fic-map strong')).find(e=>e.textContent==='Presentacions');
  if(block&&!block.parentElement.querySelector('[data-path="presentacions.html"]')){
    const gallery=document.createElement('a');
    gallery.dataset.path='presentacions.html';
    gallery.textContent='Galeries de diapositives';
    block.after(gallery);
  }
  const links = [...nav.querySelectorAll('[data-path]'),end.lastChild];
  function update() {
    const hash = location.hash.slice(1).split('?')[0];
    const filter = document.querySelector('select#m,select#module');
    const m = code(hash.replace(/^directori\//,'').split('-')[0]) ||
      code(filter?.value) || code(document.body.dataset.currentModule) || code(original);
    const section = hash.split('/')[0];
    const active = portfolio && ['moduls','directori','composicions','criteris','paleta','flux','verificacio'].includes(section)
      ? 'index.html#'+section : 'index.html';
    for (const a of links) {
      const path = a.dataset.path;
      const url = new URL(path, root);
      if (portfolio) {
        if (path === active) a.setAttribute('aria-current','page');
        else a.removeAttribute('aria-current');
      }
      if (m) {
        if (path === 'index.html') url.hash = viewerId(m);
        else if (path === 'index.html#directori') url.hash += '/' + m;
        else if (!portfolio || hash) url.searchParams.set('origen',m);
      }
      a.href = portfolio && path.startsWith('index.html') && url.hash ? url.hash : url.href;
    }
    end.lastChild.hidden = portfolio && active === 'index.html';
    end.lastChild.textContent = m ? 'Torna al visor del '+m : 'Torna al portfoli';
  }
  window.addEventListener('hashchange', update);
  window.addEventListener('pageshow', update);
  document.addEventListener('change', update);
  document.addEventListener('reset', () => requestAnimationFrame(update));
  document.addEventListener('fic-module', update);
  document.addEventListener('fic-filter', update);
  update();
})();
