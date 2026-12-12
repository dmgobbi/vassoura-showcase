/* vassoura.com.br, gráficos que respondem: toque ou passe o mouse num ponto (linha) ou numa bolha (mapa) para ver o
   número; nos gráficos de barras, um botão troca a ordem (maior primeiro / de A a Z). Os números são os mesmos da
   tabela "Ver os números" de cada gráfico. Nada aqui segura a rolagem da página. */
(function () {
  'use strict';
  var d = document;
  function tip(plot) {
    var t = plot.querySelector('.chart__tip');
    if (!t) { t = d.createElement('div'); t.className = 'chart__tip'; t.setAttribute('role', 'status'); t.hidden = true; plot.appendChild(t); }
    return t;
  }
  d.querySelectorAll('.chart__plot').forEach(function (plot) {
    var svg = plot.querySelector('svg'), pts = [].slice.call(plot.querySelectorAll('[data-t]'));
    if (!svg || !pts.length) return;
    pts.forEach(function (c) { var tt = c.querySelector('title'); if (tt) tt.remove(); });
    var isLine = svg.classList.contains('chart__svg--line'), guide = svg.querySelector('.chart__guide'), cur = null, t = tip(plot);
    function show(c) {
      if (cur === c) return;
      if (cur) cur.classList.remove('is-on');
      cur = c; if (!c) { t.hidden = true; if (guide) guide.style.opacity = 0; return; }
      c.classList.add('is-on'); t.textContent = c.getAttribute('data-t'); t.hidden = false;
      var pr = plot.getBoundingClientRect(), r = c.getBoundingClientRect(), x = r.left + r.width / 2 - pr.left, w = t.offsetWidth;
      t.style.left = Math.max(w / 2, Math.min(pr.width - w / 2, x)) + 'px';
      t.style.top = Math.max(0, r.top - pr.top - t.offsetHeight - 10) + 'px';
      if (guide) { var cx = c.getAttribute('cx'); guide.setAttribute('x1', cx); guide.setAttribute('x2', cx); guide.style.opacity = 1; }
    }
    function pick(e) {
      if (!isLine) { show(e.target.closest ? e.target.closest('[data-t]') : null); return; }
      var best = null, bd = 1e9;
      pts.forEach(function (c) { var r = c.getBoundingClientRect(), dx = Math.abs(r.left + r.width / 2 - e.clientX); if (dx < bd) { bd = dx; best = c; } });
      show(best);
    }
    svg.addEventListener('pointermove', pick);
    svg.addEventListener('pointerdown', pick);
    svg.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') show(null); });
    pts.forEach(function (c) { c.addEventListener('focus', function () { show(c); }); c.addEventListener('blur', function () { show(null); }); });
    d.addEventListener('pointerdown', function (e) { if (!plot.contains(e.target)) show(null); }, { passive: true });
  });

  d.querySelectorAll('.chart__bars').forEach(function (ul) {
    var rows = [].slice.call(ul.children); if (rows.length < 5) return;
    var val = function (li) { var b = li.querySelector('.chart__bar'); return b ? parseFloat(b.style.width) || 0 : 0; };
    var key = function (li) { var k = li.querySelector('.chart__k'); return k ? k.textContent : ''; };
    var byName = false, bt = d.createElement('button');
    bt.type = 'button'; bt.className = 'chipbtn chart__sort';
    function label() { bt.textContent = byName ? 'Ordenar pelo valor' : 'Ordenar de A a Z'; bt.setAttribute('aria-label', bt.textContent); }
    bt.onclick = function () {
      byName = !byName; label();
      rows.slice().sort(byName ? function (a, b) { return key(a).localeCompare(key(b), 'pt-BR'); } : function (a, b) { return val(b) - val(a); })
        .forEach(function (li) { ul.appendChild(li); });
    };
    label(); ul.parentNode.insertBefore(bt, ul);
  });
})();
