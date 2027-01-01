'use strict';
const form = document.querySelector('.filters');
const query = document.querySelector('#q');
const picker = document.querySelector('#module');
const count = document.querySelector('#count');
const empty = document.querySelector('#empty');
const download = document.querySelector('#export');
const reviewed = document.querySelector('.coverage').dataset.reviewed.split(',');
const cards = [...document.querySelectorAll('article')];
const icons = document.body.classList.contains('icons');
const fold = s => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[’']/g, "'");

function filter() {
  const words = fold(query.value.trim()).split(/\s+/);
  const selected = picker.value;
  let total = 0;
  for (const card of cards) {
    const text = fold(card.textContent + ' ' + card.dataset.time + ' ' + card.querySelector('img').alt);
    card.hidden = Boolean(selected && card.dataset.module !== selected) || !words.every(w => text.includes(w));
    if (!card.hidden) total++;
  }
  count.textContent = total + ' de ' + cards.length + ' recursos registrats';
  download.disabled = !total;
  empty.hidden = total > 0;
  if (selected && !reviewed.includes(selected)) {
    empty.textContent = 'El muntatge del ' + selected + ' encara està pendent de revisió.';
  } else {
    empty.textContent = 'Cap coincidència en aquesta selecció. Netegeu els filtres per consultar el registre complet.';
  }
}
form.hidden = download.hidden = false;
form.addEventListener('submit', event => event.preventDefault());
form.addEventListener('input', filter);
form.addEventListener('reset', event => {
  event.preventDefault();
  query.value = picker.value = '';
  filter();
});
filter();

// Es mostra el mateix enquadrament que al muntatge, també quan s’amplia.
for (const card of cards.filter(c => c.dataset.kind === 'Unsplash')) {
  const preview = card.querySelector('.preview');
  preview.setAttribute('aria-label', 'Amplieu el retall de ' + card.querySelector('img').alt);
  preview.addEventListener('click', event => {
    event.preventDefault();
    const dialog = document.createElement('dialog');
    dialog.dataset.id = card.dataset.id;
    dialog.setAttribute('aria-label', card.querySelector('img').alt);
    dialog.innerHTML = '<form method="dialog"><button>Tanqueu</button></form>';
    dialog.append(card.querySelector('img').cloneNode());
    document.body.append(dialog);
    dialog.addEventListener('close', () => dialog.remove(), {once:true});
    dialog.showModal();
  });
}

download.addEventListener('click', () => {
  const rows = [['Mòdul','Escena','Inici','Tipus','Identificador','Funció','Crèdit o color','Origen','Font','Recurs']];
  for (const card of cards.filter(c => !c.hidden)) {
    const data = card.dataset;
    rows.push([data.module, data.scene, data.time, data.kind, data.id,
      card.querySelector('.use').textContent, card.querySelector(icons ? 'code' : 'h2').textContent,
      card.querySelector('.bar span').textContent, card.querySelector('.bar a').href,
      card.querySelector('.preview').getAttribute('href')]);
  }
  const csv = rows.map(row => row.map(cell => '"' + cell.replaceAll('"', '""') + '"').join(',')).join('\r\n');
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob(['\uFEFF',csv], {type:'text/csv;charset=utf-8'}));
  link.download = (icons ? 'icones' : 'imatges') + '-videos.csv';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
});
