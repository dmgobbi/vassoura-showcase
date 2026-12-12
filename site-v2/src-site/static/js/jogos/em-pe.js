/* A vassoura em pé (#BroomChallenge): fica de pé se o centro de massa cair dentro da base de cerdas.
   Corpo rígido girando sobre a borda da base: φ'' = −g·r·sin(α0 − φ) / (k² + r²), com tan α0 = b/h. */
(function () {
  var cv = document.getElementById('ep'); if (!cv) return;
  var ctx = cv.getContext('2d'), W = 900, H = innerWidth < 640 ? 1150 : 560, FLOOR = H - 50, S = innerWidth < 640 ? 640 : 300;   // phones: portrait, bigger broom
  cv.height = H;   // 300 px per meter
  var G = 9.81, h = 0.30, k = 0.38, HEAD = 0.30, TOP = 1.35;                 // COM height, radius of gyration, head and total height (m)
  var b = 0.06, phi = 0, w = 0, drag = false, falling = false, fallen = false, day = 'hoje';
  var rng = document.getElementById('ep-b'), info = document.getElementById('ep-info'), msgEl = document.getElementById('ep-msg');
  function a0() { return Math.atan(b / h); }
  function deg(x) { return (x * 180 / Math.PI).toFixed(1).replace('.', ','); }
  function say() {
    var dias = { hoje: 'hoje', nasa: '10 de fevereiro de 2020, o dia do boato', bissexto: '29 de fevereiro' };
    info.innerHTML = '<span>Base: <b>' + Math.round(b * 200) + ' cm</b></span><span>Ângulo crítico: <b>' + deg(a0()) + '°</b></span><span>Inclinação: <b>' + deg(Math.abs(phi)) + '°</b></span><span>Dia: <b>' + dias[day] + '</b> · g = 9,81 m/s²</span>';
  }
  function step(dt) {
    if (drag || fallen) return;
    var s = phi === 0 ? Math.sign(w) : Math.sign(phi);
    if (s === 0) return;
    var r = Math.hypot(b, h), ap = Math.abs(phi);
    var al = -s * G * r * Math.sin(a0() - ap) / (k * k + r * r);
    w += al * dt; var np = phi + w * dt;
    if (np * phi < 0 || (phi === 0 && np * s < 0)) {     // lands flat on the base: loses energy, may rock to the other edge
      w = w * 0.21; np = 0; if (Math.abs(w) < 0.05) w = 0;
    }
    phi = np;
    if (Math.abs(phi) > Math.PI / 2 - 0.05) { phi = Math.sign(phi) * (Math.PI / 2 - 0.05); w = 0; fallen = true; msgEl.textContent = 'Caiu: o centro de massa saiu de cima da base. Abra mais as cerdas.'; }
    else if (Math.abs(phi) > a0() && !falling) { falling = true; }
  }
  function P(x, y) {      // body coords (m, origin at base centre) -> canvas, rotated about the base edge on the tilt side
    var s = phi >= 0 ? 1 : -1, ex = s * b;
    var dx = x - ex, c = Math.cos(phi), sn = Math.sin(phi);
    var rx = ex + dx * c + y * sn, ry = -dx * sn + y * c;
    return [W / 2 + rx * S, FLOOR - ry * S];
  }
  function line(a, c, col, lw) { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.beginPath(); var p = P(a[0], a[1]), q = P(c[0], c[1]); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); }
  function draw() {
    ctx.fillStyle = '#f4f4f1'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#d8cfbd'; ctx.fillRect(0, FLOOR, W, H - FLOOR);
    for (var x = -20; x < W; x += 90) { ctx.fillStyle = (x / 90) % 2 ? '#cfc5b0' : '#d8cfbd'; ctx.fillRect(x, FLOOR, 90, H - FLOOR); }
    // bristles: a fan from the binding to the base
    for (var i = 0; i <= 40; i++) { var f = i / 40 * 2 - 1; line([f * 0.04, HEAD], [f * b, 0], i % 5 ? '#d9a913' : '#a9800f', 2); }
    line([-0.05, HEAD], [0.05, HEAD], '#121212', 8);
    line([0, HEAD], [0, TOP], '#7a4a25', 10); line([-0.006, HEAD + 0.02], [-0.006, TOP - 0.02], '#a2683a', 3);
    // centre of mass and its plumb line
    var c = P(0, h), inside = Math.abs(phi) <= a0();
    ctx.setLineDash([6, 6]); ctx.strokeStyle = inside ? '#12813a' : '#cf2b2b'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.lineTo(c[0], FLOOR); ctx.stroke(); ctx.setLineDash([]);
    var e1 = P(-b, 0), e2 = P(b, 0);
    ctx.strokeStyle = inside ? '#12813a' : '#cf2b2b'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(Math.min(e1[0], e2[0]), FLOOR + 4); ctx.lineTo(Math.max(e1[0], e2[0]), FLOOR + 4); ctx.stroke();
    ctx.fillStyle = '#121212'; ctx.beginPath(); ctx.arc(c[0], c[1], 9, 0, 7); ctx.fill(); ctx.fillStyle = '#f2c12e'; ctx.beginPath(); ctx.arc(c[0], c[1], 4, 0, 7); ctx.fill();
    ctx.fillStyle = '#121212'; ctx.font = '600 ' + Math.round(14 * W / (cv.clientWidth || W)) + 'px system-ui, sans-serif'; ctx.fillText('centro de massa', c[0] + 14, c[1] + 5);
    var t = P(0, TOP); ctx.fillStyle = 'rgba(18,18,18,.5)'; ctx.fillText(drag ? 'solte' : 'arraste o cabo', t[0] + 12, t[1]);
  }
  var lastT = 0, running = false;
  function loop(t) { var dt = Math.min(0.03, (t - lastT) / 1000 || 0.016); lastT = t; for (var i = 0; i < 6; i++) step(dt / 6); draw(); say(); if (!drag && (w !== 0 || (phi !== 0 && !fallen))) requestAnimationFrame(loop); else running = false; }
  function run() { if (!running) { running = true; lastT = performance.now(); requestAnimationFrame(loop); } }
  function setFromPointer(e) {
    var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W, y = (e.clientY - r.top) / r.height * H;
    var dx = (x - W / 2) / S, dy = (FLOOR - y) / S; phi = Math.max(-1.2, Math.min(1.2, Math.atan2(dx, Math.max(0.2, dy)))); draw(); say();
  }
  cv.addEventListener('pointerdown', function (e) { drag = true; fallen = false; falling = false; w = 0; msgEl.textContent = ''; cv.setPointerCapture(e.pointerId); setFromPointer(e); });
  cv.addEventListener('pointermove', function (e) { if (drag) setFromPointer(e); });
  cv.addEventListener('pointerup', function () { drag = false; w = 0; if (Math.abs(phi) <= a0()) msgEl.textContent = 'Voltou a ficar de pé.'; run(); });
  rng.addEventListener('input', function () { b = rng.value / 200; fallen = false; if (Math.abs(phi) > Math.PI / 3) phi = 0; msgEl.textContent = ''; draw(); say(); run(); });
  document.querySelectorAll('[data-ep-dia]').forEach(function (bt) {
    bt.onclick = function () { day = bt.dataset.epDia; document.querySelectorAll('[data-ep-dia]').forEach(function (x) { x.setAttribute('aria-pressed', x === bt); });
      phi = 0; w = 0; fallen = false; msgEl.textContent = 'Mesma vassoura, mesma base, mesmo resultado. A gravidade não olha o calendário.'; draw(); say(); };
  });
  document.getElementById('ep-push').onclick = function () { fallen = false; if (phi === 0) phi = 0.001; w = (phi >= 0 ? 1 : -1) * 0.9; msgEl.textContent = ''; run(); };
  b = rng.value / 200; draw(); say();
})();
