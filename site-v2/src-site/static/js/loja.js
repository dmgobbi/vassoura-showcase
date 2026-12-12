/* Loja (/loja), marketplace layout: filters by category, floor, use, store and text; reads and writes
   ?cat= &piso= &uso= &loja= &tipo= &q= &p= in the address. Everything is in the HTML from the build; this only shows
   and hides cards and fills the product sheet (a <dialog>). Never a dead end: an empty result offers "see all" and
   "drop the last filter". */
(function () {
  var grid = document.querySelector('[data-grid]'); if (!grid) return;
  var cards = [].slice.call(grid.querySelectorAll('.mk-card'));
  var q = document.querySelector('[data-q]'), count = document.querySelector('[data-count]'), title = document.querySelector('[data-title]');
  var empty = document.querySelector('[data-empty]'), tipoRow = document.querySelector('[data-tipo-row]'), nf = document.querySelector('[data-nf]');
  var DATA = {}; try { DATA = JSON.parse(document.getElementById('mk-data').textContent); } catch (e) {}
  var TIPOS = {'vassoura-de-pelo': 'vassoura de pelo', 'vassoura-de-nylon': 'vassoura de nylon', 'vassoura-de-piacava': 'vassoura de piaçava',
    'vassourao': 'vassourão', 'vassoura-de-gari': 'vassoura de gari', 'vassoura-emborrachada': 'vassoura emborrachada', 'rodo': 'rodo',
    'mop-spray': 'mop spray', 'kit-vassoura-pa-e-rodo': 'kit vassoura, pá e rodo', 'vassourinha-de-mao': 'vassourinha de mão', 'vassoura-de-teto': 'vassoura de teto'};
  var KEYS = ['cat', 'piso', 'uso', 'loja', 'tipo', 'q'];
  var blank = function () { var o = {}; KEYS.forEach(function (k) { o[k] = ''; }); return o; };
  var st = blank(), order = [];
  var fold = function (s) { return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
  function btns(k) { return [].slice.call(document.querySelectorAll('button[data-' + k + ']')); }
  function label(k, v) { var b = btns(k).filter(function (x) { return x.getAttribute('data-' + k) === v; })[0]; return b ? b.textContent.trim() : v; }
  function paint(k) { btns(k).forEach(function (b) { var on = b.getAttribute('data-' + k) === st[k]; b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }); }
  function has(list, v) { return (' ' + list + ' ').indexOf(' ' + v + ' ') >= 0; }
  function match(c, s) {
    if (s.piso && !has(c.dataset.pisos, s.piso)) return false;
    if (s.uso && !has(c.dataset.usos, s.uso)) return false;
    if (s.cat && c.dataset.cat !== s.cat) return false;
    if (s.loja && c.dataset.loja !== s.loja) return false;
    if (s.tipo && c.dataset.tipo !== s.tipo) return false;
    if (s.q) { var t = fold(c.dataset.n), ws = fold(s.q).split(/\s+/).filter(Boolean); for (var i = 0; i < ws.length; i++) if (t.indexOf(ws[i]) < 0) return false; }
    return true;
  }
  function url(extra) {
    var p = new URLSearchParams(); KEYS.forEach(function (k) { if (st[k]) p.set(k, st[k]); });
    if (extra) p.set('p', extra);
    var s = p.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
  }
  function run(noUrl) {
    var n = 0; cards.forEach(function (c) { var ok = match(c, st); c.hidden = !ok; if (ok) n++; });
    count.textContent = n === 1 ? '1 produto' : n + ' produtos';
    empty.hidden = n > 0;
    ['cat', 'piso', 'uso', 'loja'].forEach(paint);
    title.textContent = st.q ? 'Resultados para “' + st.q + '”' : st.cat ? label('cat', st.cat) : 'Todos os produtos';
    var k = ['piso', 'uso', 'loja'].filter(function (x) { return st[x]; }).length; if (nf) nf.textContent = k ? String(k) : '';
    if (st.tipo) {
      tipoRow.hidden = false;
      tipoRow.innerHTML = 'Mostrando: <b>' + (TIPOS[st.tipo] || st.tipo) + '</b>. <a href="/catalogo/' + encodeURIComponent(st.tipo) + '">O que é este tipo</a> · <button type="button" class="lj-x" data-clear-tipo>Ver todos os tipos</button>';
      tipoRow.querySelector('[data-clear-tipo]').onclick = function () { set('tipo', ''); };
    } else tipoRow.hidden = true;
    if (!noUrl) url();
  }
  function set(k, v) { st[k] = v; order = order.filter(function (x) { return x !== k; }); if (v) order.push(k); run(); }
  KEYS.slice(0, 4).forEach(function (k) { btns(k).forEach(function (b) { b.addEventListener('click', function () {
    var v = b.getAttribute('data-' + k); set(k, k !== 'cat' && st[k] === v ? '' : v); }); }); });
  var tq; q.addEventListener('input', function () { clearTimeout(tq); tq = setTimeout(function () { set('q', q.value.trim()); }, 120); });
  document.querySelector('[data-reset]').onclick = function () { st = blank(); order = []; q.value = ''; run(); };
  document.querySelector('[data-relax]').onclick = function () { var k = order.pop(); if (k) { st[k] = ''; if (k === 'q') q.value = ''; run(); } };

  // the product sheet
  var sh = document.querySelector('[data-sheet]'), last = null;
  function $(a) { return sh.querySelector('[data-s-' + a + ']'); }
  function open(id, from) {
    var d = DATA[id]; if (!d || !sh || !sh.showModal) return false;
    var img = $('img'); img.src = d.f; img.alt = d.n; if (d.r) img.referrerPolicy = 'no-referrer';
    $('cap').hidden = !!d.r;
    $('k').textContent = d.c + ' · ' + d.b; $('t').textContent = d.n; $('d').textContent = d.d;
    $('p').textContent = d.p.length ? d.p.join(', ') : 'qualquer piso'; $('u').textContent = d.u.join(', ');
    var buy = $('buy'); buy.href = '/ir/' + id; buy.textContent = 'Comprar ' + d.l;
    $('s').textContent = d.l; $('v').textContent = d.v; $('v').setAttribute('datetime', d.dv);
    last = from || null; sh.showModal(); url(id); return true;
  }
  if (sh) {
    sh.addEventListener('close', function () { url(); if (last && last.focus) last.focus(); });
    sh.querySelector('[data-close]').onclick = function () { sh.close(); };
    sh.addEventListener('click', function (e) { if (e.target === sh) sh.close(); });
    grid.addEventListener('click', function (e) { var b = e.target.closest('[data-open]'); if (b) open(b.getAttribute('data-open'), b); });
  }

  var side = document.querySelector('[data-side]');
  if (side && matchMedia('(min-width: 900px)').matches) side.open = true;
  var p = new URLSearchParams(location.search);
  KEYS.forEach(function (k) { var v = p.get(k); if (v) { st[k] = v.slice(0, 60); order.push(k); } });
  if (st.q) q.value = st.q;
  if (side && (st.piso || st.uso || st.loja)) side.open = true;
  run(true);
  var pid = p.get('p'); if (pid && DATA[pid]) open(pid, document.querySelector('[data-open="' + pid + '"]'));
  else if (location.search && (st.tipo || st.cat || st.uso || st.piso || st.loja)) {
    var f = document.querySelector('.mk-rail'); if (f && f.scrollIntoView) setTimeout(function () { f.scrollIntoView({block: 'start'}); }, 60);
  }
})();
