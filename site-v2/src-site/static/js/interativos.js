/* Interactive blocks built by vsite/sections/interativos.py: comparar, piso, filtro.
   The HTML is complete without JS; this only swaps what is shown. No template literals or regex literals (minify_js). */
(function () {
  var DUREZA = ['sem cerdas', 'muito macia', 'macia', 'média', 'firme', 'dura'];
  var GRUPOS = { casa: 'Dentro de casa', externa: 'Área externa', especial: 'Especiais e parentes', mundo: 'Do mundo' };
  var catalogo = null;
  function txt(el, s) { el.textContent = s; }
  function meter(n) {
    var s = document.createElement('span'); s.className = 'meter';
    s.setAttribute('aria-label', 'Dureza das cerdas: ' + DUREZA[n]); s.title = 'Dureza das cerdas: ' + DUREZA[n];
    for (var i = 0; i < 5; i++) { var x = document.createElement('i'); if (i < n) x.className = 'on'; s.appendChild(x); }
    var b = document.createElement('b'); txt(b, DUREZA[n]); s.appendChild(b); return s;
  }
  function fill(col, t) {
    var a = col.querySelector('.cmp__name a'); a.href = '/catalogo/' + t.slug; txt(a, t.nome);
    txt(col.querySelector('.cmp__g'), GRUPOS[t.grupo] + (t.pais ? ' · ' + t.pais : ''));
    txt(col.querySelector('[data-k=cerdas]'), t.cerdas);
    var d = col.querySelector('[data-k=dureza]'); d.innerHTML = ''; d.appendChild(meter(t.dureza));
    txt(col.querySelector('[data-k=piso]'), t.piso); txt(col.querySelector('[data-k=evite]'), t.evite);
    col.classList.remove('is-new'); void col.offsetWidth; col.classList.add('is-new');
  }
  function load(cb) {
    if (catalogo) return cb(catalogo);
    fetch('/dados/catalogo.json').then(function (r) { return r.json(); }).then(function (j) {
      catalogo = {}; j.tipos.forEach(function (t) { catalogo[t.slug] = t; }); cb(catalogo);
    }).catch(function () { });
  }
  document.querySelectorAll('[data-inter=comparar]').forEach(function (w) {
    var sel = w.querySelector('[data-cmp-b]'), col = w.querySelector('[data-side=b]');
    sel.addEventListener('focus', function () { load(function () { }); }, { once: true });
    sel.addEventListener('change', function () { load(function (c) { if (c[sel.value]) fill(col, c[sel.value]); }); });
  });
  document.querySelectorAll('[data-inter=piso]').forEach(function (w) {
    var bs = w.querySelectorAll('[data-piso]'), ps = w.querySelectorAll('[data-p]');
    bs.forEach(function (b) {
      b.addEventListener('click', function () {
        bs.forEach(function (x) { var on = x === b; x.classList.toggle('is-on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        ps.forEach(function (p) { p.hidden = p.getAttribute('data-p') !== b.getAttribute('data-piso'); });
      });
    });
  });
  var MARKS = new RegExp('[\\u0300-\\u036f]', 'g');
  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(MARKS, ''); }
  document.querySelectorAll('[data-inter=filtro]').forEach(function (w) {
    var lists = document.querySelectorAll(w.getAttribute('data-alvo')), inp = w.querySelector('input'), out = w.querySelector('.filtro__n');
    var items = [];
    lists.forEach(function (l) {
      if (l.tagName === 'DL') {
        l.querySelectorAll('dt').forEach(function (dt) {
          var dd = dt.nextElementSibling; items.push({ els: [dt, dd], t: norm(dt.textContent + ' ' + (dd ? dd.textContent : '')), box: l.closest('section') });
        });
      } else { for (var i = 0; i < l.children.length; i++) items.push({ els: [l.children[i]], t: norm(l.children[i].textContent), box: null }); }
    });
    inp.addEventListener('input', function () {
      var q = norm(inp.value.trim()), n = 0, seen = new Map();
      items.forEach(function (it) {
        var ok = !q || it.t.indexOf(q) >= 0; if (ok) n++;
        it.els.forEach(function (e) { if (e) e.hidden = !ok; });
        if (it.box) seen.set(it.box, (seen.get(it.box) || 0) + (ok ? 1 : 0));
      });
      seen.forEach(function (c, box) { box.hidden = c === 0; });
      txt(out, q ? (n === 0 ? 'Nada com “' + inp.value.trim() + '”. Tente outra palavra.' : n + (n === 1 ? ' resultado' : ' resultados')) : '');
    });
  });
})();
