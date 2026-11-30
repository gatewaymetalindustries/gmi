// Catalogue: a plain grid with filters, and a lightbox with three photos per tin.
import { PRODUCTS, USES, byId, fmtDims } from './data.js';

const grid = document.querySelector('[data-grid]');
const lb = document.getElementById('lightbox');
const photo = (p, v, size = 'lg') => `img/p/${size}/${p.img}.${v}.jpg`;
// lid types shown only where the photos make them certain
const lidOf = p => p.use === 'paint' ? 'Lever lid' : (p.id === 'gmi-02' || p.id === 'gmi-04') ? 'Slip lid' : null;

grid.innerHTML = PRODUCTS.map(p => `
  <button class="card" type="button" data-id="${p.id}" data-use="${p.use}" aria-label="View photos of ${p.name}">
    <span class="card-img"><img src="${photo(p, 1, 'sm')}" alt="" loading="lazy" width="540" height="720"></span>
    <span class="card-body"><b>${p.name}</b><span class="mono">${fmtDims(p)}</span><small>${USES[p.use]}${p.fill ? ' · ' + p.fill : ''}</small></span>
  </button>`).join('');

// filters
document.querySelectorAll('[data-u]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('[data-u]').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  grid.querySelectorAll('.card').forEach(c => { c.hidden = b.dataset.u !== 'all' && c.dataset.use !== b.dataset.u; });
}));

// lightbox
let cur = null, view = 1;
const $ = s => lb.querySelector(s);
function show(v) {
  view = ((v - 1 + 3) % 3) + 1;
  $('.lb-main img').src = photo(cur, view);
  lb.querySelectorAll('.lb-thumbs button').forEach((b, i) => b.setAttribute('aria-current', String(i + 1 === view)));
}
function open(id) {
  cur = byId(id); if (!cur) return;
  $('[data-code]').textContent = `${cur.id.toUpperCase()} · ${USES[cur.use]}`;
  $('[data-name]').textContent = cur.name;
  const rows = [['Size', fmtDims(cur), true]];
  if (cur.fill) rows.push(['Holds', cur.fill]);
  const lid = lidOf(cur); if (lid) rows.push(['Lid', lid]);
  rows.push(['Finish', 'Plain tinplate or lacquered']);
  rows.push(['Used for', USES[cur.use]]);
  $('[data-specs]').innerHTML = rows.map(r => `<dt>${r[0]}</dt><dd${r[2] ? ' class="mono"' : ''}>${r[1]}</dd>`).join('');
  const msg = `Hi Gateway, I'd like a price for the ${cur.name} (${cur.id.toUpperCase()}, ${fmtDims(cur)}). Quantity: `;
  $('[data-wa]').href = 'https://wa.me/919769655152?text=' + encodeURIComponent(msg);
  $('[data-mail]').href = `mailto:sales@gatewaymetalindustries.com?subject=${encodeURIComponent('Quote: ' + cur.name)}&body=${encodeURIComponent(msg)}`;
  $('.lb-main img').alt = cur.name;
  lb.querySelectorAll('.lb-thumbs img').forEach((t, i) => { t.src = photo(cur, i + 1, 'sm'); });
  show(1);
  lb.showModal();
  history.replaceState(null, '', '?tin=' + cur.id);
}
grid.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) open(c.dataset.id); });
lb.querySelectorAll('.lb-thumbs button').forEach((b, i) => b.addEventListener('click', () => show(i + 1)));
$('.lb-prev').addEventListener('click', () => show(view - 1));
$('.lb-next').addEventListener('click', () => show(view + 1));
$('.lb-close').addEventListener('click', () => lb.close());
lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
lb.addEventListener('close', () => history.replaceState(null, '', location.pathname));
lb.addEventListener('keydown', e => { if (e.key === 'ArrowRight') show(view + 1); if (e.key === 'ArrowLeft') show(view - 1); });
let sx = 0;
$('.lb-main').addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
$('.lb-main').addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(view + (dx < 0 ? 1 : -1)); }, { passive: true });

// deep link: catalogue.html?tin=gmi-08
const want = new URLSearchParams(location.search).get('tin');
if (want) open(want);
