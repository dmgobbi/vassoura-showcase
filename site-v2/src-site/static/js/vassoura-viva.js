/* vassoura.com.br, a vassoura viva (ADR 0005, revisão de 29/11/2026): uma vassoura de piaçava de verdade, desenhada
   em canvas, varrendo devagar numa faixa no pé da tela. Ela nunca recebe toque nem clique (pointer-events: none),
   então nunca atrapalha rolagem, link ou botão, e não precisa ficar transparente. Sem falas. Para quando ninguém
   está olhando; desligada por padrão, ligável no rodapé; com prefers-reduced-motion só aparece se o leitor ligar. */
(function () {
  'use strict';
  var d = document, w = window, KEY = 'vassoura.viva.v2';
  if (!w.requestAnimationFrame || !d.querySelector || d.querySelector('.stage, [data-sem-chao], .zx')) return;
  function mm(q) { return !!(w.matchMedia && matchMedia(q).matches); }
  var fine = mm('(hover: hover) and (pointer: fine)');
  var pref = {}; try { pref = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  try { localStorage.removeItem('vassoura.viva'); } catch (e) {}  // v1 defaulted to on; leftover values do not count as a choice
  function save() { try { localStorage.setItem(KEY, JSON.stringify(pref)); } catch (e) {} }
  function isOn() { return !!pref.on; }

  var root, cv, cx, ctl, raf = 0, last = 0, idleT = 0, dpr = 1;
  var S = 1, BW = 150, BH = 150, x = 0, dir = -1, ph = 0, lean = 0, leanT = 0, flip = 1, flipT = 1, lift = 0, flex = 0, vx = 0;
  var lo = 0, hi = 0, pile = 0, specks = [], strands = [], awayT = 0, mx = -999;

  function rnd(a, b) { return a + Math.random() * (b - a); }
  function control() {
    var f = d.querySelector('.foot__inner'); if (!f) return;
    var p = d.createElement('p'); p.className = 'foot__small vv-ctl';
    ctl = d.createElement('button'); ctl.type = 'button';
    ctl.onclick = function () { pref.on = !isOn(); save(); if (pref.on) start(); else stop(); label(); };
    p.appendChild(ctl); f.appendChild(p); label();
  }
  function label() { if (ctl) { var o = isOn(); ctl.setAttribute('aria-pressed', o); ctl.textContent = 'Vassoura na tela: ' + (o ? 'desligar' : 'ligar'); } }

  function lane() {
    var vw = d.documentElement.clientWidth; S = vw < 640 ? 0.72 : 1;
    BW = Math.round(150 * S); BH = Math.round(160 * S);
    var para = d.querySelector('main p'), pr = para ? para.getBoundingClientRect().right : 0;
    if (vw >= 900) { lo = Math.max(pr + 40 + BW * 0.5, vw * 0.6); hi = vw - BW * 0.5 - 12; }   // desktop: beside the reading column
    else { lo = BW * 0.5 + 6; hi = vw - BW * 0.5 - 6; }
    if (x < lo || x > hi) x = hi - (hi - lo) * 0.15;
  }
  function size() {
    dpr = Math.min(2, w.devicePixelRatio || 1);
    cv.width = Math.round(BW * dpr); cv.height = Math.round(BH * dpr); cv.style.width = BW + 'px'; cv.style.height = BH + 'px';
  }
  function makeStrands() {
    strands = [];
    for (var i = 0; i < 46; i++) {
      var u = i / 45 - 0.5, k = Math.random();
      strands.push({ u: u + rnd(-0.012, 0.012), sp: rnd(1.08, 1.32), L: rnd(0.9, 1.06), f: rnd(0.7, 1.25), w: rnd(0.8, 1.35),
        c: 'rgb(' + Math.round(70 + 58 * k) + ',' + Math.round(42 + 34 * k) + ',' + Math.round(22 + 18 * k) + ')', z: Math.random() });
    }
    strands.sort(function (a, b) { return a.z - b.z; });
  }
  function start() {
    if (root) return;
    root = d.createElement('div'); root.className = 'vv'; root.setAttribute('aria-hidden', 'true');
    cv = d.createElement('canvas'); cv.className = 'vv__cv'; root.appendChild(cv); d.body.appendChild(root);
    cx = cv.getContext('2d'); makeStrands(); lane(); size(); x = hi - (hi - lo) * 0.1;
    for (var i = 0; i < 9; i++) specks.push({ x: rnd(-20, 20), y: rnd(0, 2), s: rnd(0.7, 1.6), v: 0 });
    w.addEventListener('resize', onResize, { passive: true });
    w.addEventListener('scroll', poke, { passive: true });
    if (fine) w.addEventListener('mousemove', onMove, { passive: true });
    d.addEventListener('visibilitychange', function () { if (!d.hidden) poke(); });
    poke();
  }
  function stop() { if (!root) return; cancelAnimationFrame(raf); raf = 0; root.remove(); root = null; specks = []; }
  function onResize() { if (!root) return; lane(); size(); draw(); }
  function onMove(e) { mx = e.clientX; poke(); }
  function poke() { idleT = 0; if (root && !raf && !d.hidden) { last = 0; raf = requestAnimationFrame(tick); } }

  /* one stroke ~1.1 s: push forward (bristles flex back), settle, lift and bring back a little, set down */
  function tick(t) {
    raf = 0; if (!root || d.hidden) return;
    var dt = last ? Math.min(0.05, (t - last) / 1000) : 0.016; last = t; idleT += dt;
    var near = fine && Math.abs(mx - x) < 90 * S;                    // polite: pause when the cursor comes close
    awayT = near ? Math.min(1, awayT + dt * 3) : Math.max(0, awayT - dt * 1.5);
    var speed = 1 - awayT * 0.85;
    var p0 = ph; ph += dt * 0.9 * speed; if (ph >= 1) ph -= 1;
    var push = ph < 0.5 ? Math.sin(ph / 0.5 * Math.PI) : 0, back = ph > 0.68 ? Math.sin((ph - 0.68) / 0.32 * Math.PI) : 0;
    vx = dir * (push * 52 - back * 16) * S * speed;
    x += vx * dt; lift += ((back > 0.05 ? 3.5 * S : 0) - lift) * Math.min(1, dt * 14);
    var fT = push * 1.0 - back * 0.25; flex += (fT - flex) * Math.min(1, dt * 10);
    leanT = 0.42 + 0.08 * push; lean += (leanT - lean) * Math.min(1, dt * 6);
    if (p0 < 0.5 && ph >= 0.5) pile = Math.min(1, pile + 0.12);
    if ((dir < 0 && x <= lo) || (dir > 0 && x >= hi)) { x = Math.max(lo, Math.min(hi, x)); dir = -dir; pile = 0; ph = 0.52; }
    flipT = dir < 0 ? 1 : -1; flip += (flipT - flip) * Math.min(1, dt * 5);
    for (var i = 0; i < specks.length; i++) { var s = specks[i]; s.v += (push * 1.6 - s.v) * dt * 6; s.x += s.v * dt * 10 * (0.5 + 0.5 * Math.sin(i)); if (s.x > 26) s.x = rnd(-22, -6); }
    draw();
    if (idleT < 40) raf = requestAnimationFrame(tick);               // then rest until the reader scrolls or moves the mouse
  }

  function draw() {
    var c = cx, W = BW, H = BH; c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, W, H);
    root.style.transform = 'translate3d(' + (x - W / 2).toFixed(1) + 'px,0,0)';
    var gx = W / 2, gy = H - 6 * S;                                // contact point on the floor
    // soft contact shadow
    var sh = c.createRadialGradient(gx, gy + 1, 1, gx, gy + 1, 30 * S); sh.addColorStop(0, 'rgba(20,16,12,.28)'); sh.addColorStop(1, 'rgba(20,16,12,0)');
    c.save(); c.translate(gx, gy + 1); c.scale(1, 0.16); c.translate(-gx, -gy - 1); c.fillStyle = sh; c.fillRect(gx - 32 * S, gy - 30 * S, 64 * S, 62 * S); c.restore();
    // dust pile in front of the bristles (in the push direction)
    var fx = gx - 26 * S * flip;
    if (pile > 0.05) {
      var pg = c.createRadialGradient(fx, gy, 0, fx, gy, 11 * S * pile); pg.addColorStop(0, 'rgba(150,138,120,.75)'); pg.addColorStop(1, 'rgba(150,138,120,0)');
      c.save(); c.translate(fx, gy); c.scale(1, 0.38); c.translate(-fx, -gy); c.fillStyle = pg; c.beginPath(); c.arc(fx, gy, 11 * S * pile, 0, 7); c.fill(); c.restore();
    }
    c.fillStyle = 'rgba(128,116,100,.8)';
    for (var i = 0; i < specks.length; i++) { var s = specks[i]; c.beginPath(); c.arc(fx - s.x * S * flip * 0.6, gy - s.y, s.s * S * 0.7, 0, 7); c.fill(); }

    c.save(); c.translate(gx, gy - lift); c.scale(flip, 1);
    // the broom leans back against the push: handle goes up and to the right (before the flip)
    var a = lean, L = 18 * S, bw = 17 * S, bh = 6.5 * S, hl = 118 * S;
    // bristles: quadratic strands, roots in the block, tips flexed back by the push
    for (var j = 0; j < strands.length; j++) {
      var st = strands[j], rx = st.u * bw * 1.85, tx = st.u * bw * 2.0 * st.sp, ln = L * st.L;
      var bend = flex * 11 * S * st.f;
      var rootX = rx + Math.sin(a) * 0, rootY = -ln;
      c.strokeStyle = st.c; c.lineWidth = 0.95 * S * st.w; c.globalAlpha = 0.92;
      c.beginPath(); c.moveTo(rootX + Math.tan(a) * ln * 0.2, rootY);
      c.quadraticCurveTo(rootX + bend * 0.25, -ln * 0.45, tx + bend, 0); c.stroke();
    }
    c.globalAlpha = 1;
    // block: rotated with the handle a little
    c.save(); c.translate(0, -L - bh * 0.4); c.rotate(0);
    var bg = c.createLinearGradient(0, -bh, 0, bh); bg.addColorStop(0, '#d2a874'); bg.addColorStop(0.5, '#b4895a'); bg.addColorStop(1, '#7a5634');
    c.fillStyle = bg; roundRect(c, -bw, -bh / 2, bw * 2, bh, 1.6 * S); c.fill();
    c.strokeStyle = 'rgba(70,45,25,.35)'; c.lineWidth = 0.6; for (var g = -2; g <= 2; g++) { c.beginPath(); c.moveTo(-bw + 2, g * 1.1 * S); c.lineTo(bw - 2, g * 1.1 * S + 0.6); c.stroke(); }
    // ferrule + handle
    c.rotate(a);
    var fg = c.createLinearGradient(-3 * S, 0, 3 * S, 0); fg.addColorStop(0, '#6c7077'); fg.addColorStop(0.45, '#e4e7ea'); fg.addColorStop(1, '#585c62');
    c.fillStyle = fg; c.fillRect(-3.1 * S, -bh / 2 - 7 * S, 6.2 * S, 7 * S);
    var hg = c.createLinearGradient(-2.6 * S, 0, 2.6 * S, 0); hg.addColorStop(0, '#5e3a1e'); hg.addColorStop(0.32, '#c99561'); hg.addColorStop(0.55, '#a87444'); hg.addColorStop(1, '#4a2c16');
    c.fillStyle = hg; c.fillRect(-2.6 * S, -bh / 2 - 7 * S - hl, 5.2 * S, hl);
    c.fillStyle = 'rgba(255,240,220,.28)'; c.fillRect(-1.2 * S, -bh / 2 - 7 * S - hl, 0.8 * S, hl);       // varnish highlight
    c.fillStyle = '#17181b'; roundRect(c, -2.8 * S, -bh / 2 - 7 * S - hl - 7 * S, 5.6 * S, 8 * S, 2 * S); c.fill();
    c.restore(); c.restore();
  }
  function roundRect(c, x0, y0, ww, hh, r) { c.beginPath(); c.moveTo(x0 + r, y0); c.arcTo(x0 + ww, y0, x0 + ww, y0 + hh, r); c.arcTo(x0 + ww, y0 + hh, x0, y0 + hh, r); c.arcTo(x0, y0 + hh, x0, y0, r); c.arcTo(x0, y0, x0 + ww, y0, r); c.closePath(); }

  // on the home page the cinematic hero stays clean: the broom shows up once the reader scrolls past it
  function boot() {
    control(); if (!isOn()) return;
    var hero = d.querySelector('.hero--cine');
    if (!hero || w.scrollY > hero.offsetHeight * 0.6) { setTimeout(start, 900); return; }
    var once = function () { if (w.scrollY > hero.offsetHeight * 0.6) { w.removeEventListener('scroll', once); if (isOn()) start(); } };
    w.addEventListener('scroll', once, { passive: true });
  }
  if (d.readyState === 'complete') boot(); else w.addEventListener('load', boot);
})();
