/* Equilibre a vassoura: um pêndulo invertido de verdade, com a mão livre em X e Y.
   θ'' = (m·d / I) · ((g + a_y)·sinθ − a_x·cosθ) + vento, com a = aceleração da mão (a_y > 0 para cima).
   Subir a mão depressa aumenta a gravidade aparente (a queda acelera); descer ganha tempo. m·d e I vêm do cabo
   (barra uniforme) mais a cabeça (massa na ponta de cima, na de baixo, ou nenhuma, no lápis).
   Modo fácil (anunciado no placar): o tempo da vassoura corre mais devagar (o lápis, bem mais) e um amortecedor
   freia o balanço. A física por baixo é a mesma; EqFisica é pura para poder ser testada fora do navegador. */
var EqFisica = (function () {
  var G = 9.81;
  var MODES = {
    cima:  { nome: 'Vassoura, cerdas para cima', curto: 'cerdas para cima', L: 1.30, mr: 0.30, mh: 0.40, head: 'top' },
    baixo: { nome: 'Vassoura, cerdas para baixo', curto: 'cerdas para baixo', L: 1.30, mr: 0.30, mh: 0.40, head: 'bottom' },
    lapis: { nome: 'Lápis', curto: 'lápis', L: 0.18, mr: 0.006, mh: 0, head: 'none' }
  };
  // modo fácil: quanto o tempo desacelera e quanto o amortecedor freia (1/s, no tempo do jogo)
  var EASY = { cima: { time: 0.7, damp: 1.6 }, baixo: { time: 0.65, damp: 1.8 }, lapis: { time: 0.3, damp: 7 } };
  var LIMIT = 1.2;   // rad (69°): passou disso, caiu
  function props(m) {          // m·d (kg·m), I about the hand (kg·m²), distance of the centre of mass from the hand (m)
    var md = m.mr * m.L / 2, I = m.mr * m.L * m.L / 3, mt = m.mr;
    if (m.head === 'top') { md += m.mh * m.L; I += m.mh * m.L * m.L; mt += m.mh; }
    if (m.head === 'bottom') mt += m.mh;          // the head sits at the hand: adds mass, no lever arm
    return { md: md, I: I, tau: Math.sqrt(I / (md * G)), com: md / mt };
  }
  function state(W, H, rnd) {
    return { th: (rnd() - .5) * 0.04, w: 0, hx: W / 2, hy: 0, hvx: 0, hvy: 0, tx: W / 2, ty: 0, t: 0, gust: 0, gt: 0, ax: 0, ay: 0 };
  }
  // one real-time step: the hand chases the pointer (stiff spring, real time); the pendulum runs in game time
  function step(st, P, o, dtr, rnd) {
    var tm = o.time, dtg = dtr * tm;
    var k = 420, c = 2 * Math.sqrt(k) * 0.95;
    var tx = Math.max(o.x0, Math.min(o.x1, st.tx)), ty = Math.max(o.y0, Math.min(o.y1, st.ty));
    var ax = k * (tx - st.hx) - c * st.hvx, ay = k * (ty - st.hy) - c * st.hvy;
    st.hvx += ax * dtr; st.hvy += ay * dtr; st.hx += st.hvx * dtr; st.hy += st.hvy * dtr;
    // walls: the hand stops at the edge of the play area
    if (st.hx < o.x0) { st.hx = o.x0; st.hvx = Math.max(0, st.hvx); } if (st.hx > o.x1) { st.hx = o.x1; st.hvx = Math.min(0, st.hvx); }
    if (st.hy < o.y0) { st.hy = o.y0; st.hvy = Math.max(0, st.hvy); } if (st.hy > o.y1) { st.hy = o.y1; st.hvy = Math.min(0, st.hvy); }
    // hand acceleration in m/s² of game time (screen y grows downward)
    var axm = ax / o.scale / (tm * tm), aym = -ay / o.scale / (tm * tm);
    st.ax = axm; st.ay = aym;
    if (o.wind) {
      st.gt -= dtg;
      if (st.gt <= 0) { st.gust = (rnd() < .5 ? -1 : 1) * (0.6 + Math.min(st.t, 40) * 0.04) * o.wind; st.gt = 1.4 + rnd() * 2.5; }
      st.gust *= Math.pow(0.2, dtg);
    }
    var al = (P.md / P.I) * ((G + aym) * Math.sin(st.th) - axm * Math.cos(st.th) + G * 0.03 * st.gust);
    al -= o.damp * st.w;
    st.w += al * dtg; st.th += st.w * dtg;
    st.t += dtr;
    return Math.abs(st.th) > LIMIT;
  }
  return { G: G, MODES: MODES, EASY: EASY, LIMIT: LIMIT, props: props, state: state, step: step };
})();

(function () {
  var cv = document.getElementById('eq'); if (!cv) return;
  var F = EqFisica, MODES = F.MODES;
  var ctx = cv.getContext('2d'), hud = document.getElementById('eq-hud'), msg = document.getElementById('eq-msg'), stage = cv.closest('.stage');
  var phone = innerWidth < 640, W = 900, H = phone ? 1300 : 640;
  cv.width = W; cv.height = H;
  var M = 34;                                   // walls: the hand stays inside, with this margin
  var mode = 'cima', P = F.props(MODES.cima), scale = 1, Lpx = 1;
  var st, best = {}; try { best = JSON.parse(localStorage.getItem('vassoura.equilibrio') || '{}'); } catch (e) {}
  var keys = { x: 0, y: 0 }, slow = false, easy = true, run = false, over = false, rnd = Math.random;
  function bk() { return mode + '-2d' + (slow ? '-lento' : '') + (easy ? '-facil' : ''); }
  function opts() {
    var e = F.EASY[mode];
    return { time: (easy ? e.time : 1) * (slow ? 0.5 : 1), damp: easy ? e.damp : 0, wind: run && st.t > (easy ? 8 : 2.5) ? (easy ? 0.4 : 1) : 0,
      scale: scale, x0: M, x1: W - M, y0: Lpx + 46, y1: H - M };
  }
  function reset() {
    var m = MODES[mode]; P = F.props(m);
    Lpx = (H - 2 * M) * (phone ? 0.46 : 0.5);   // the pencil is drawn as big as the broom; its physics is a pencil's
    scale = Lpx / m.L;
    st = F.state(W, H, rnd); st.hy = st.ty = Math.min(H - M - 30, (Lpx + 46 + H - M) / 2 + 60);
    over = false; draw(); setHud();
  }
  function setHud() {
    var b = best[bk()] || 0, e = F.EASY[mode];
    hud.innerHTML = '<span><b>' + MODES[mode].nome + '</b></span><span>Tempo: <b>' + st.t.toFixed(1) + ' s</b></span><span>Recorde: <b>' + b.toFixed(1) + ' s</b></span>'
      + '<span title="Quanto tempo a queda leva para ficar 2,7 vezes maior, no tempo real">Tempo de queda: <b>' + (P.tau * 1000).toFixed(0) + ' ms</b></span>'
      + (easy ? '<span>Modo fácil: tempo a ' + Math.round(e.time * (slow ? 0.5 : 1) * 100) + '%, com amortecedor</span>' : slow ? '<span>Câmera lenta: tempo a 50%</span>' : '');
  }
  function fall() {
    run = false; over = true; stage.classList.remove('is-playing');
    var rec = st.t > (best[bk()] || 0);
    if (rec) { best[bk()] = st.t; try { localStorage.setItem('vassoura.equilibrio', JSON.stringify(best)); } catch (e) {} }
    msg.hidden = false;
    msg.querySelector('p').innerHTML = (rec ? '<b>Recorde!</b> ' : 'Caiu. ') + st.t.toFixed(1) + ' s com ' + MODES[mode].nome.toLowerCase() + (easy ? ' no modo fácil' : '') + '.'
      + (mode === 'lapis' && !easy ? ' De verdade, o lápis cai em cerca de um décimo de segundo: mais rápido que o reflexo. No modo fácil dá.' : mode === 'baixo' ? ' Vire as cerdas para cima e sinta a diferença.' : '')
      + (easy ? '' : ' Difícil demais? Ligue o modo fácil.');
    msg.querySelector('#eq-start').textContent = 'Tentar de novo';
    setHud();
  }
  // ---------- drawing
  function draw() {
    ctx.fillStyle = '#f6f4ef'; ctx.fillRect(0, 0, W, H);
    // play area for the hand: the walls
    var o = opts();
    ctx.fillStyle = '#efe8d8'; ctx.fillRect(o.x0 - 14, o.y0 - 14, o.x1 - o.x0 + 28, o.y1 - o.y0 + 28);
    ctx.strokeStyle = '#d9d2c4'; ctx.lineWidth = 2; ctx.setLineDash([8, 8]); ctx.strokeRect(o.x0 - 14, o.y0 - 14, o.x1 - o.x0 + 28, o.y1 - o.y0 + 28); ctx.setLineDash([]);
    ctx.fillStyle = '#16140f'; ctx.fillRect(0, 0, 8, H); ctx.fillRect(W - 8, 0, 8, H); ctx.fillRect(0, H - 8, W, 8);
    var m = MODES[mode], hx = st.hx, hy = st.hy, s = Math.sin(st.th), c = Math.cos(st.th);
    var tx = hx + s * Lpx, ty = hy - c * Lpx;
    // plumb line + tilt arc (green, amber, red as it nears the limit)
    var dang = Math.min(1, Math.abs(st.th) / F.LIMIT), col = dang < 0.35 ? '#2f8a4a' : dang < 0.7 ? '#d29a12' : '#c2412d';
    ctx.strokeStyle = 'rgba(22,20,15,.25)'; ctx.lineWidth = 1.5; ctx.setLineDash([6, 6]); ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx, hy - Lpx - 20); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = col; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(hx, hy, Lpx * 0.32, -Math.PI / 2, -Math.PI / 2 + st.th, st.th < 0); ctx.stroke();
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(st.th);
    if (m.head === 'none') {   // pencil, drawn big
      var pw = 20;
      ctx.fillStyle = '#f2c12e'; ctx.fillRect(-pw / 2, -Lpx, pw, Lpx - 26); ctx.fillStyle = '#e8a6a0'; ctx.fillRect(-pw / 2, -Lpx, pw, 26);
      ctx.fillStyle = '#c9c9c9'; ctx.fillRect(-pw / 2, -Lpx + 26, pw, 10);
      ctx.fillStyle = '#e9c99a'; ctx.beginPath(); ctx.moveTo(-pw / 2, -26); ctx.lineTo(pw / 2, -26); ctx.lineTo(0, 0); ctx.fill();
      ctx.fillStyle = '#16140f'; ctx.beginPath(); ctx.moveTo(-3.5, -8); ctx.lineTo(3.5, -8); ctx.lineTo(0, 0); ctx.fill();
    } else {
      ctx.strokeStyle = '#7a4a25'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -Lpx); ctx.stroke();
      ctx.strokeStyle = '#a2683a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-2, -4); ctx.lineTo(-2, -Lpx + 4); ctx.stroke();
      var top = m.head === 'top', y0 = top ? -Lpx : 0, dir = top ? -1 : 1, bl = Lpx * 0.2;
      ctx.fillStyle = '#121212'; ctx.fillRect(-30, y0 - (top ? 10 : 0), 60, 10);
      for (var i = -28; i <= 28; i += 2) {
        ctx.strokeStyle = (i % 6) ? '#d9a913' : '#a9800f'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(i, y0 + dir * 4); ctx.quadraticCurveTo(i * 1.3, y0 + dir * bl * 0.5, i * 1.7 + Math.sin(i + st.t * 3) * 1.5, y0 + dir * bl); ctx.stroke();
      }
    }
    // centre of mass
    var cy = -P.com * scale;
    ctx.fillStyle = '#fff'; ctx.strokeStyle = '#16140f'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(0, cy, 10, 0, 7); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#16140f'; ctx.beginPath(); ctx.moveTo(0, cy); ctx.arc(0, cy, 10, -Math.PI / 2, 0); ctx.lineTo(0, cy); ctx.fill(); ctx.beginPath(); ctx.moveTo(0, cy); ctx.arc(0, cy, 10, Math.PI / 2, Math.PI); ctx.lineTo(0, cy); ctx.fill();
    ctx.restore();
    if (!run || st.t < 4) { ctx.fillStyle = 'rgba(22,20,15,.7)'; ctx.font = '600 22px system-ui, sans-serif'; ctx.textAlign = st.th > 0 ? 'right' : 'left'; ctx.fillText('centro de massa', hx + s * P.com * scale + (st.th > 0 ? -22 : 22), hy - c * P.com * scale + 7); }
    // hand: a palm seen from the side
    ctx.fillStyle = '#c98b5e'; ctx.strokeStyle = '#16140f'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.ellipse(hx, hy + 14, 38, 17, 0, 0, 7); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(hx - 14, hy + 28); ctx.lineTo(hx - 16, hy + 90); ctx.lineTo(hx + 16, hy + 90); ctx.lineTo(hx + 14, hy + 28); ctx.fill(); ctx.stroke();
    // tilt gauge, top left
    var gx = 92, gy = 92, gr = 62;
    ctx.lineWidth = 10; ctx.lineCap = 'butt';
    ctx.strokeStyle = 'rgba(194,65,45,.25)'; ctx.beginPath(); ctx.arc(gx, gy, gr, -Math.PI / 2 - F.LIMIT, -Math.PI / 2 + F.LIMIT); ctx.stroke();
    ctx.strokeStyle = 'rgba(47,138,74,.3)'; ctx.beginPath(); ctx.arc(gx, gy, gr, -Math.PI / 2 - F.LIMIT * 0.35, -Math.PI / 2 + F.LIMIT * 0.35); ctx.stroke();
    ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + Math.sin(st.th) * gr, gy - Math.cos(st.th) * gr); ctx.stroke();
    ctx.fillStyle = '#16140f'; ctx.font = '600 20px system-ui, sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(Math.round(Math.abs(st.th) * 57.3) + '°', gx, gy + 30);
    if (st.gust && Math.abs(st.gust) > .3 && run) {      // wind marks
      ctx.strokeStyle = 'rgba(18,18,18,.35)'; ctx.lineWidth = 2;
      for (var g = 0; g < 4; g++) { var wy = 200 + g * 70, wx = st.gust > 0 ? 40 : W - 40, sg = Math.sign(st.gust);
        ctx.beginPath(); ctx.moveTo(wx, wy); ctx.lineTo(wx + sg * 80 * Math.min(1, Math.abs(st.gust)), wy); ctx.stroke(); }
    }
  }
  // ---------- loop
  var lastT = 0;
  function loop(t) {
    var dt = Math.min(0.033, (t - lastT) / 1000 || 0.016); lastT = t;
    if (keys.x || keys.y) { st.tx += keys.x * 700 * dt; st.ty += keys.y * 700 * dt; }
    var o = opts(), fell = false;
    for (var i = 0; i < 4 && !fell; i++) fell = F.step(st, P, o, dt / 4, rnd);
    draw(); setHud();
    if (fell) { fall(); return; }
    if (run) requestAnimationFrame(loop);
  }
  // ---------- input: the hand follows the finger or the mouse, in X and Y
  function pos(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H]; }
  function aim(e) { if (!run) return; var p = pos(e); st.tx = p[0]; st.ty = p[1]; }
  cv.addEventListener('pointermove', aim);
  cv.addEventListener('pointerdown', function (e) { aim(e); if (run && cv.setPointerCapture) cv.setPointerCapture(e.pointerId); });
  addEventListener('keydown', function (e) {
    if (!run) return;
    var k = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
    if (k) { e.preventDefault(); if (k[0]) keys.x = k[0]; if (k[1]) keys.y = k[1]; }
  });
  addEventListener('keyup', function (e) { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') keys.x = 0; if (e.key === 'ArrowUp' || e.key === 'ArrowDown') keys.y = 0; });
  function go() { reset(); msg.hidden = true; run = true; stage.classList.add('is-playing'); lastT = performance.now(); requestAnimationFrame(loop); }
  document.getElementById('eq-start').onclick = go;
  document.querySelectorAll('[data-eq-mode]').forEach(function (b) {
    b.onclick = function () { mode = b.dataset.eqMode; document.querySelectorAll('[data-eq-mode]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); go(); };
  });
  var eb = document.getElementById('eq-easy');
  if (eb) eb.onclick = function () { easy = !easy; eb.setAttribute('aria-pressed', easy); run = false; stage.classList.remove('is-playing'); reset(); msg.hidden = false; };
  var sb = document.getElementById('eq-slow');
  if (sb) sb.onclick = function () { slow = !slow; sb.setAttribute('aria-pressed', slow); setHud(); };
  reset();
  // testing hook (the playtest bot drives the real pointer events; this only reads the state)
  window.__eq = { get st() { return st; }, get run() { return run; }, get Lpx() { return Lpx; }, get scale() { return scale; }, W: W, H: H, get mode() { return mode; } };
  var out = document.getElementById('eq-tau');
  if (out) out.innerHTML = Object.keys(MODES).map(function (k) { return '<li>' + MODES[k].nome + ': <b>' + (F.props(MODES[k]).tau * 1000).toFixed(0) + ' ms</b></li>'; }).join('');
})();
