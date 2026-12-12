/* vassoura.com.br — o chão. A página junta poeira; o ponteiro (ou o dedo, ao rolar) é a vassoura.
   A poeira é empurrada, não apagada: ela se acumula na frente da vassoura, como no chão de verdade,
   e só some quando cai na pá (canto inferior direito) ou sai pela borda da página.
   Sem dependências. Desliga sozinho com prefers-reduced-motion (o visitante pode religar). */
(function () {
  'use strict';
  var KEY = 'vassoura.chao', d = document, w = window;
  var reduce = w.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = w.matchMedia && matchMedia('(pointer: fine)').matches;
  var pref = {}; try { pref = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(pref)); } catch (e) {} }
  if (pref.on === undefined) pref.on = !reduce;
  // pages that already are a broom game keep their own floor
  var hasStage = !!d.querySelector('.stage canvas, [data-sem-chao]');

  /* ---------- varre para dentro: blocks below the fold enter with a broom stroke ---------- */
  if (!reduce && 'IntersectionObserver' in w) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('varrido'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    d.querySelectorAll('.prose > h2, .prose > figure, .hub-card, .chart').forEach(function (el) {
      if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('varre-in'); io.observe(el); }
    });
  }

  var C = 6;                       // one dust cell = 6x6 CSS px
  var cv, cx, off, octx, img, gw = 0, gh = 0, dust = null, base = null, colL = 0, colR = 0;
  var dpr = Math.min(w.devicePixelRatio || 1, 2), vw = 0, vh = 0, dirty = true, raf = 0;
  var last = null, lastT = 0, speed = 0, broomA = 0, showBroom = 0, parts = [];
  var inPan = +(pref.pan || 0), ui, pctEl, panEl, sndBtn, onBtn, panBox = null;

  function hash(i) { i = (i ^ 61) ^ (i >>> 16); i = i + (i << 3); i = i ^ (i >>> 4); i = Math.imul(i, 0x27d4eb2d); return ((i ^ (i >>> 15)) >>> 0) / 4294967296; }
  function noise(x, y) {            // value noise, 2 octaves
    function v(x, y) { var xi = x | 0, yi = y | 0, fx = x - xi, fy = y - yi, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy);
      function h(a, b) { return hash(a * 73856093 ^ b * 19349663); }
      return (h(xi, yi) * (1 - sx) + h(xi + 1, yi) * sx) * (1 - sy) + (h(xi, yi + 1) * (1 - sx) + h(xi + 1, yi + 1) * sx) * sy; }
    return 0.65 * v(x / 9, y / 9) + 0.35 * v(x / 3, y / 3);
  }
  function docH() { return Math.max(d.documentElement.scrollHeight, d.body.scrollHeight); }
  function column() {               // the reading column gets less dust: dust gathers at the edges, like on a floor
    var m = d.querySelector('.prose, main'); if (!m) { colL = 0; colR = 0; return; }
    var r = m.getBoundingClientRect(); colL = (r.left + scrollX) / C | 0; colR = (r.right + scrollX) / C | 0;
  }
  function target(x, y) {           // how much dust a cell settles toward: most of it by the walls, little in the middle
    var e = Math.abs(2 * x / gw - 1), sm = Math.max(0, Math.min(1, (e - 0.55) / 0.45));
    var edge = (gw < 90 ? 0.34 : 0.16) + 0.84 * sm * sm * (3 - 2 * sm);
    if (x >= colL && x <= colR) edge = Math.min(edge, 0.3);
    var n = noise(x, y);
    return Math.max(0, Math.min(255, (n * n * 1.9 - 0.18) * 255 * edge));
  }
  function alloc() {
    var ngw = Math.ceil(d.documentElement.clientWidth / C), ngh = Math.ceil(docH() / C);
    if (ngw === gw && ngh === gh) return;
    var nd = new Uint8ClampedArray(ngw * ngh), nb = new Uint8ClampedArray(ngw * ngh);
    column();
    for (var y = 0; y < ngh; y++) for (var x = 0; x < ngw; x++) {
      var i = y * ngw + x, t = target(x, y); nb[i] = t;
      nd[i] = (dust && x < gw && y < gh) ? dust[y * gw + x] : t;
    }
    gw = ngw; gh = ngh; dust = nd; base = nb; dirty = true;
  }
  function resize() {
    vw = innerWidth; vh = innerHeight;
    cv.width = vw * dpr; cv.height = vh * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    alloc(); dirty = true; kick();
  }

  /* ---------- sweeping ---------- */
  function push(px, py, dx, dy) {  // page coords; (dx,dy) unit direction of the stroke
    var nx = -dy, ny = dx, half = fine ? 34 : 44, moved = 0;
    var ax = Math.round(dx * C * 1.6), ay = Math.round(dy * C * 1.6);
    for (var s = -half; s <= half; s += C * 0.75) {
      var x = (px + nx * s) / C | 0, y = (py + ny * s) / C | 0;
      if (x < 0 || y < 0 || x >= gw || y >= gh) continue;
      var i = y * gw + x, v = dust[i]; if (v < 3) continue;
      var tx = ((px + nx * s + ax) / C) | 0, ty = ((py + ny * s + ay) / C) | 0;
      var take = v * 0.82;
      if (tx < 0 || ty < 0 || tx >= gw || ty >= gh) { dust[i] = v - take; moved += take; continue; }  // out the edge
      var j = ty * gw + tx; if (j === i) continue;
      var room = 255 - dust[j], m = Math.min(take, room);
      dust[j] += m; dust[i] = v - m;   // a full ridge leaks: the famous line of dust
      if (m > 40 && parts.length < 70 && Math.random() < 0.06 * speed) parts.push({ x: px + nx * s - scrollX, y: py + ny * s - scrollY, vx: (Math.random() - .5) * .6 + dx * .4, vy: -Math.random() * .8, a: .5, r: 1 + Math.random() * 2.2 });
    }
    return moved;
  }
  function pan() {                  // dust swept into the dustpan is collected
    if (!panBox) return;
    var r = panBox.getBoundingClientRect(), got = 0;
    var x0 = (r.left + scrollX) / C | 0, x1 = (r.right + scrollX) / C | 0, y0 = (r.top + scrollY) / C | 0, y1 = (r.bottom + scrollY) / C | 0;
    for (var y = Math.max(0, y0); y <= Math.min(gh - 1, y1); y++) for (var x = Math.max(0, x0); x <= Math.min(gw - 1, x1); x++) { got += dust[y * gw + x]; dust[y * gw + x] = 0; }
    if (got > 0) { inPan += got / 255; pref.pan = Math.round(inPan); if (panEl) panEl.textContent = fmt(inPan); }
  }
  function fmt(n) { n = Math.round(n); return n < 1000 ? n + ' grãos' : (n / 1000).toFixed(1).replace('.', ',') + ' mil grãos'; }
  function stroke(x, y, t) {        // client coords
    if (!pref.on || !dust) return;
    var px = x + scrollX, py = y + scrollY;
    if (!last) { last = { x: px, y: py }; lastT = t; return; }
    var dx = px - last.x, dy = py - last.y, L = Math.hypot(dx, dy);
    if (L < 2) return;
    var dt = Math.max(8, t - lastT); speed = Math.min(3, L / dt * 1.2); lastT = t;
    var ux = dx / L, uy = dy / L, steps = Math.ceil(L / (C * 0.8));
    for (var k = 1; k <= steps; k++) push(last.x + dx * k / steps, last.y + dy * k / steps, ux, uy);
    broomA += ((Math.max(-.6, Math.min(.6, dx / 40))) - broomA) * .3;
    last = { x: px, y: py }; showBroom = 1; pan(); dirty = true; snd(speed); kick();
  }

  /* ---------- sound: filtered noise, only after a tap on "som" ---------- */
  var ac, gain, bp;
  function sndInit() {
    var A = w.AudioContext || w.webkitAudioContext; if (!A) return false;
    ac = new A(); var len = ac.sampleRate * 2, b = ac.createBuffer(1, len, ac.sampleRate), ch = b.getChannelData(0), p = 0;
    for (var i = 0; i < len; i++) { var wn = Math.random() * 2 - 1; p = 0.97 * p + 0.03 * wn; ch[i] = wn * 0.6 + p * 2; }  // white + a bit of brown: bristles + floor
    var src = ac.createBufferSource(); src.buffer = b; src.loop = true;
    bp = ac.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 0.7; bp.frequency.value = 3000;
    gain = ac.createGain(); gain.gain.value = 0;
    src.connect(bp); bp.connect(gain); gain.connect(ac.destination); src.start();
    return true;
  }
  function snd(s) {
    if (!pref.som || !ac) return;
    var now = ac.currentTime;
    gain.gain.cancelScheduledValues(now); gain.gain.setTargetAtTime(Math.min(.32, s * .14), now, .03); gain.gain.setTargetAtTime(0, now + .09, .08);
    bp.frequency.setTargetAtTime(1800 + s * 1600, now, .05);
  }

  /* ---------- drawing ---------- */
  function draw() {
    raf = 0;
    if (!pref.on) { cx.clearRect(0, 0, vw, vh); return; }
    if (dirty) {
      var y0 = Math.max(0, scrollY / C | 0), rows = Math.min(gh - y0, Math.ceil(vh / C) + 2);
      if (!img || img.width !== gw || img.height !== rows) { off.width = gw; off.height = Math.max(1, rows); img = octx.createImageData(gw, Math.max(1, rows)); }
      var px = img.data;
      for (var r = 0; r < rows; r++) for (var x = 0; x < gw; x++) {
        var i = (y0 + r) * gw + x, v = dust[i], o = (r * gw + x) * 4, g = hash(i);
        px[o] = 92 + g * 30; px[o + 1] = 80 + g * 22; px[o + 2] = 66 + g * 14; px[o + 3] = v * (0.34 + g * 0.26);
      }
      octx.putImageData(img, 0, 0);
      cx.clearRect(0, 0, vw, vh); cx.imageSmoothingEnabled = true;
      cx.drawImage(off, 0, 0, gw, rows, -scrollX, y0 * C - scrollY, gw * C, rows * C);
      dirty = false;
    }
    var anim = false;
    if (parts.length) {               // puffs: the broom raises a little dust
      anim = true; dirty = true;
      for (var k = parts.length - 1; k >= 0; k--) { var p = parts[k]; p.x += p.vx; p.y += p.vy; p.vy -= .004; p.a -= .012;
        if (p.a <= 0) { parts.splice(k, 1); continue; }
        cx.fillStyle = 'rgba(120,104,86,' + p.a + ')'; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 6.283); cx.fill(); }
    }
    if (fine && showBroom > 0 && last) { anim = true; dirty = true; showBroom -= .012; broomA *= .94; drawBroom(last.x - scrollX, last.y - scrollY, broomA, Math.min(1, showBroom * 3)); }
    if (anim) kick();
  }
  function drawBroom(x, y, a, alpha) {
    cx.save(); cx.globalAlpha = alpha * .9; cx.translate(x, y); cx.rotate(a);
    cx.strokeStyle = '#3a2616'; cx.lineWidth = 3; cx.lineCap = 'round';
    cx.beginPath(); cx.moveTo(0, -6); cx.lineTo(0, -64); cx.stroke();               // handle
    cx.fillStyle = '#121212'; cx.fillRect(-15, -9, 30, 5);                           // ferrule
    for (var i = -14; i <= 14; i += 2) { cx.strokeStyle = i % 4 ? '#d9a913' : '#b78a10'; cx.lineWidth = 1.4;
      cx.beginPath(); cx.moveTo(i, -5); cx.quadraticCurveTo(i * 1.05, 2, i * 1.1 - a * 10, 9); cx.stroke(); }
    cx.restore();
  }
  function kick() { if (!raf) raf = requestAnimationFrame(draw); }

  /* ---------- the floor settles again, slowly ---------- */
  function settle() {
    if (!pref.on || reduce || d.hidden || !dust) return;
    for (var n = 0; n < gw * 3; n++) { var i = (Math.random() * dust.length) | 0; if (dust[i] < base[i]) dust[i] += 1 + (Math.random() * 3 | 0); }
    dirty = true; kick(); status();
  }
  function status() {
    if (!pctEl || !dust) return;
    var y0 = Math.max(0, scrollY / C | 0), rows = Math.min(gh - y0, Math.ceil(vh / C)), tot = 0, cur = 0;
    for (var r = 0; r < rows; r += 2) for (var x = 0; x < gw; x += 2) { var i = (y0 + r) * gw + x; tot += base[i]; cur += Math.min(dust[i], base[i]); }
    pctEl.textContent = (tot ? Math.max(0, Math.round(100 - cur / tot * 100)) : 100) + '% varrido';
  }

  /* ---------- the little control bar (the dustpan) ---------- */
  function bar() {
    ui = d.createElement('div'); ui.className = 'chao'; ui.setAttribute('role', 'group'); ui.setAttribute('aria-label', 'Poeira da página');
    ui.innerHTML = '<button type="button" class="chao__on" aria-pressed="' + !!pref.on + '" title="Liga e desliga a poeira da página">Poeira</button>'
      + '<span class="chao__pct" aria-hidden="true"></span>'
      + '<button type="button" class="chao__som" aria-pressed="' + !!pref.som + '" title="Som de varrer">Som</button>'
      + '<span class="chao__pa" title="Varra a poeira até aqui"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 22 L10 4 H38 V22 Z" fill="#f2c12e" stroke="#121212" stroke-width="2.4"/><path d="M38 9 H30" stroke="#121212" stroke-width="2.4"/></svg><b class="chao__n"></b></span>';
    d.body.appendChild(ui);
    onBtn = ui.querySelector('.chao__on'); sndBtn = ui.querySelector('.chao__som'); pctEl = ui.querySelector('.chao__pct'); panEl = ui.querySelector('.chao__n'); panBox = ui.querySelector('.chao__pa');
    panEl.textContent = fmt(inPan);
    onBtn.onclick = function () { pref.on = !pref.on; save(); onBtn.setAttribute('aria-pressed', pref.on); ui.classList.toggle('chao--off', !pref.on); if (pref.on && !dust) start(); dirty = true; kick(); };
    sndBtn.onclick = function () { pref.som = !pref.som; save(); sndBtn.setAttribute('aria-pressed', pref.som); if (pref.som && !ac) sndInit(); if (ac && ac.state === 'suspended') ac.resume(); };
    ui.classList.toggle('chao--off', !pref.on);
  }

  function start() {
    if (cv) return;
    cv = d.createElement('canvas'); cv.className = 'chao-cv'; cv.setAttribute('aria-hidden', 'true');
    d.body.appendChild(cv); cx = cv.getContext('2d');
    off = d.createElement('canvas'); octx = off.getContext('2d');
    resize();
    addEventListener('resize', function () { clearTimeout(start.t); start.t = setTimeout(resize, 150); });
    addEventListener('scroll', function () { dirty = true; kick(); clearTimeout(start.s); start.s = setTimeout(status, 200); }, { passive: true });
    addEventListener('pointermove', function (e) { if (e.pointerType !== 'touch') stroke(e.clientX, e.clientY, e.timeStamp); }, { passive: true });
    addEventListener('pointerleave', function () { last = null; });
    addEventListener('touchstart', function (e) { last = null; var t = e.touches[0]; stroke(t.clientX, t.clientY, e.timeStamp); }, { passive: true });
    addEventListener('touchmove', function (e) { var t = e.touches[0]; stroke(t.clientX, t.clientY, e.timeStamp); }, { passive: true });
    addEventListener('touchend', function () { last = null; }, { passive: true });
    if ('ResizeObserver' in w) new ResizeObserver(function () { clearTimeout(start.r); start.r = setTimeout(alloc, 300); }).observe(d.body);
    setInterval(settle, 3000); setTimeout(status, 400);
  }
  function boot() { if (hasStage) return; bar(); if (pref.on) start(); }
  (w.requestIdleCallback || function (f) { setTimeout(f, 200); })(boot);
})();
