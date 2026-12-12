/* Vassoura 3D: WebGL puro, sem biblioteca. Cada cerda é uma curva própria (4 segmentos) recalculada
   quando você aperta a vassoura contra o chão; o náilon tem a ponta aberta em fios, como na vida real. */
(function () {
  var cv = document.getElementById('v3'); if (!cv) return;
  var gl = cv.getContext('webgl', { antialias: true, alpha: false });
  var note = document.getElementById('v3-note');
  if (!gl) { if (note) note.textContent = 'Seu navegador não abriu o WebGL. A vassoura 3D precisa dele.'; return; }
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var VS = 'attribute vec3 p;attribute vec3 c;attribute vec3 n;uniform mat4 M;varying vec3 vc;varying float vz;' +
    'void main(){gl_Position=M*vec4(p,1.);vz=gl_Position.z;float l=length(n);vec3 L=normalize(vec3(.4,.8,.5));' +
    'vc=l<.1?c:c*(.45+.65*max(dot(n,L),0.));}';
  var FS = 'precision mediump float;varying vec3 vc;varying float vz;uniform float A;' +
    'void main(){float f=clamp((vz-1.2)/5.,0.,.35);gl_FragColor=vec4(mix(vc,vec3(.957,.957,.945),f),A);}';
  function sh(t, s) { var o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }
  var pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
  var aP = gl.getAttribLocation(pr, 'p'), aC = gl.getAttribLocation(pr, 'c'), aN = gl.getAttribLocation(pr, 'n'), uM = gl.getUniformLocation(pr, 'M'), uA = gl.getUniformLocation(pr, 'A');
  function buf(arr) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(arr), gl.STATIC_DRAW); return { b: b, n: arr.length / 9 }; }
  function bind(o) { gl.bindBuffer(gl.ARRAY_BUFFER, o.b); var s = 36;
    gl.enableVertexAttribArray(aP); gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, s, 0);
    gl.enableVertexAttribArray(aC); gl.vertexAttribPointer(aC, 3, gl.FLOAT, false, s, 12);
    gl.enableVertexAttribArray(aN); gl.vertexAttribPointer(aN, 3, gl.FLOAT, false, s, 24); }
  // deterministic random, so the broom is the same broom every visit
  var seed = 7; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  function hex(h) { return [parseInt(h.substr(1, 2), 16) / 255, parseInt(h.substr(3, 2), 16) / 255, parseInt(h.substr(5, 2), 16) / 255]; }

  var MODELS = {
    piacava: { nome: 'Piaçava', block: true, n: 900, len: .13, cols: ['#3b2716', '#4a3220', '#2e1f12', '#5a3d24'], split: 0, spread: .25 },
    palha:   { nome: 'Palha de sorgo', block: false, n: 1700, len: .42, cols: ['#d9b44a', '#c9a23b', '#e6c66a', '#b88f2e', '#9c7a2a'], split: 0, spread: 1 },
    nylon:   { nome: 'Náilon de ponta aberta', block: true, n: 1000, len: .12, cols: ['#cf2b2b', '#1f5fbf', '#12813a', '#f2c12e'], split: 3, spread: .3 }
  };
  var model = 'piacava', press = 0, geo = {};

  function cylinder(out, r, y0, y1, col, seg) {
    for (var i = 0; i < seg; i++) {
      var a = i / seg * 6.2832, b = (i + 1) / seg * 6.2832, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
      var k = (i % 3 ? 1 : .93);
      var c = [col[0] * k, col[1] * k, col[2] * k];
      [[ca, y0, sa], [cb, y0, sb], [cb, y1, sb], [ca, y0, sa], [cb, y1, sb], [ca, y1, sa]].forEach(function (v) { out.push(v[0] * r, v[1], v[2] * r, c[0], c[1], c[2], v[0], 0, v[2]); });
    }
  }
  function box(out, w, h, d, y, col) {
    var x = w / 2, z = d / 2, F = [[[0, 0, 1], [-x, y, z], [x, y, z], [x, y + h, z], [-x, y + h, z]], [[0, 0, -1], [x, y, -z], [-x, y, -z], [-x, y + h, -z], [x, y + h, -z]],
      [[1, 0, 0], [x, y, z], [x, y, -z], [x, y + h, -z], [x, y + h, z]], [[-1, 0, 0], [-x, y, -z], [-x, y, z], [-x, y + h, z], [-x, y + h, -z]],
      [[0, 1, 0], [-x, y + h, z], [x, y + h, z], [x, y + h, -z], [-x, y + h, -z]], [[0, -1, 0], [-x, y, -z], [x, y, -z], [x, y, z], [-x, y, z]]];
    F.forEach(function (f) { var n = f[0];[1, 2, 3, 1, 3, 4].forEach(function (i) { var v = f[i]; out.push(v[0], v[1], v[2], col[0], col[1], col[2], n[0], n[1], n[2]); }); });
  }
  function build() {
    var M = MODELS[model]; seed = 7;
    var solid = [], lines = [], drop = press * .045, top = (M.block ? .045 : .05) + M.len * .97;  // tips just touch the floor
    // handle, wood with a darker grain stripe
    cylinder(solid, .012, top + .02, 1.45, hex('#8a5a32'), 18);
    cylinder(solid, .0125, 1.38, 1.45, hex('#121212'), 18);                  // plastic cap with the hanging hole
    if (M.block) box(solid, .30, .045, .055, top - .045, hex(model === 'nylon' ? '#e8e2d4' : '#9b6b3e'));
    else { cylinder(solid, .03, top - .05, top + .03, hex('#cf2b2b'), 18); cylinder(solid, .031, top - .02, top - .005, hex('#121212'), 18); }
    for (var i = 0; i < M.n; i++) {
      var bx, bz, dx, dz;
      if (M.block) { bx = (rnd() - .5) * .28; bz = (rnd() - .5) * .045; dx = bx * M.spread; dz = bz * M.spread; }
      else { var a = rnd() * 6.2832, r = Math.sqrt(rnd()); bx = Math.cos(a) * .028 * r; bz = Math.sin(a) * .022 * r; dx = bx / .028 * .17 + (rnd() - .5) * .02; dz = bz / .022 * .03; }
      var by = M.block ? top - .045 : top - .05, len = M.len * (.93 + rnd() * .1);
      var tx = bx + dx, ty = by - len, tz = bz + dz;
      var col = hex(M.cols[(rnd() * M.cols.length) | 0]), sh = .8 + rnd() * .3;
      // pressing: the broom drops by `drop`; tips below the floor slide outward and the bristle bows
      var y0 = by - drop, yt = ty - drop, out = 0;
      if (yt < 0) { out = -yt; yt = 0; }
      var rel = M.block ? bx / .14 : bx / .028, ox = rel * out * (M.block ? .9 : 1.3) + dx * out * 3, oz = dz * out * 6 + (rnd() - .5) * out * .4 + out * .35;
      var P0 = [bx, y0, bz], P2 = [tx + ox, yt, tz + oz], P1 = [bx + dx * .45 + ox * 1.2, (y0 + yt) / 2, bz + dz * .45 + oz * 1.2];
      var prev = P0;
      for (var s = 1; s <= 4; s++) {
        var t = s / 4, u = 1 - t, q = [u * u * P0[0] + 2 * u * t * P1[0] + t * t * P2[0], u * u * P0[1] + 2 * u * t * P1[1] + t * t * P2[1], u * u * P0[2] + 2 * u * t * P1[2] + t * t * P2[2]];
        var k = sh * (.55 + .45 * t);
        lines.push(prev[0], prev[1], prev[2], col[0] * k * .9, col[1] * k * .9, col[2] * k * .9, 0, 0, 0, q[0], q[1], q[2], col[0] * k, col[1] * k, col[2] * k, 0, 0, 0);
        prev = q;
      }
      for (var f = 0; f < M.split; f++) {   // flagged tip: the end splits into finer strands
        var fx = (rnd() - .5) * .012, fz = (rnd() - .5) * .012, e = [P2[0] + fx, Math.max(0, P2[1] - .006), P2[2] + fz], st = [P2[0] - (P2[0] - P1[0]) * .08, P2[1] + .008, P2[2]];
        lines.push(st[0], st[1], st[2], col[0], col[1], col[2], 0, 0, 0, e[0], e[1], e[2], col[0] * 1.15, col[1] * 1.15, col[2] * 1.15, 0, 0, 0);
      }
    }
    // the floor: tiles and a soft shadow
    var fl = [];
    for (var g = -6; g <= 6; g++) { var c = [.86, .83, .76]; fl.push(g * .1, 0, -.6, c[0], c[1], c[2], 0, 0, 0, g * .1, 0, .6, c[0], c[1], c[2], 0, 0, 0, -.6, 0, g * .1, c[0], c[1], c[2], 0, 0, 0, .6, 0, g * .1, c[0], c[1], c[2], 0, 0, 0); }
    var shd = []; for (var j = 0; j < 32; j++) { var a1 = j / 32 * 6.2832, a2 = (j + 1) / 32 * 6.2832, sw = M.block ? .2 : .24, sd = M.block ? .07 : .08;
      shd.push(0, .001, 0, .55, .5, .42, 0, 0, 0, Math.cos(a1) * sw, .001, Math.sin(a1) * sd, .9, .87, .8, 0, 0, 0, Math.cos(a2) * sw, .001, Math.sin(a2) * sd, .9, .87, .8, 0, 0, 0); }
    // move the broom up with the handle top fixed when pressing (looks like you pushed down on it)
    ['solid'].forEach(function () { for (var v = 1; v < solid.length; v += 9) solid[v] -= drop; });
    geo = { solid: buf(solid), lines: buf(lines), floor: buf(fl), shadow: buf(shd), nb: M.n };
    var c = document.getElementById('v3-count'); if (c) c.textContent = M.n.toLocaleString('pt-BR') + ' cerdas' + (M.split ? ', cada uma com ' + M.split + ' fios na ponta' : '');
  }
  // matrices
  function mul(a, b) { var o = new Float32Array(16); for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) { var s = 0; for (var k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; }
  function persp(f, asp, n, fa) { var t = 1 / Math.tan(f / 2); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (fa + n) / (n - fa), -1, 0, 0, 2 * fa * n / (n - fa), 0]); }
  function look(e, c) { var z = norm([e[0] - c[0], e[1] - c[1], e[2] - c[2]]), x = norm(cross([0, 1, 0], z)), y = cross(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]); }
  function norm(v) { var l = Math.hypot(v[0], v[1], v[2]); return [v[0] / l, v[1] / l, v[2] / l]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }

  var yaw = .6, pitch = .25, dist = 1.9, tgt = [0, .55, 0], idle = 0, dirty = true;
  function size() { var d = Math.min(devicePixelRatio || 1, 2), r = cv.getBoundingClientRect(); cv.width = r.width * d; cv.height = r.height * d; dirty = true; }
  function frame() {
    if (!reduce && idle > 120) { yaw += .004; dirty = true; }
    idle++;
    if (dirty) {
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(.957, .957, .945, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
      var e = [tgt[0] + dist * Math.cos(pitch) * Math.sin(yaw), tgt[1] + dist * Math.sin(pitch), tgt[2] + dist * Math.cos(pitch) * Math.cos(yaw)];
      var M = mul(persp(.75, cv.width / cv.height, .05, 20), look(e, tgt)); gl.uniformMatrix4fv(uM, false, M);
      gl.uniform1f(uA, 1); bind(geo.floor); gl.drawArrays(gl.LINES, 0, geo.floor.n);
      gl.uniform1f(uA, .55); bind(geo.shadow); gl.drawArrays(gl.TRIANGLES, 0, geo.shadow.n);
      gl.uniform1f(uA, 1); bind(geo.solid); gl.drawArrays(gl.TRIANGLES, 0, geo.solid.n);
      bind(geo.lines); gl.drawArrays(gl.LINES, 0, geo.lines.n);
      dirty = false;
    }
    requestAnimationFrame(frame);
  }
  // input: drag to orbit, wheel / pinch to zoom, double click to reset
  var ptrs = {}, pd = 0;
  cv.addEventListener('pointerdown', function (e) { ptrs[e.pointerId] = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId); idle = 0; });
  cv.addEventListener('pointermove', function (e) {
    if (!ptrs[e.pointerId]) return; var p = ptrs[e.pointerId], ks = Object.keys(ptrs);
    if (ks.length === 1) { yaw -= (e.clientX - p[0]) * .008; pitch = Math.max(-.15, Math.min(1.3, pitch + (e.clientY - p[1]) * .006)); }
    ptrs[e.pointerId] = [e.clientX, e.clientY];
    if (ks.length === 2) { var a = ptrs[ks[0]], b = ptrs[ks[1]], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pd) dist = Math.max(.35, Math.min(3.5, dist * pd / d)); pd = d; }
    idle = 0; dirty = true;
  });
  function up(e) { delete ptrs[e.pointerId]; pd = 0; }
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('wheel', function (e) { e.preventDefault(); dist = Math.max(.35, Math.min(3.5, dist * (1 + e.deltaY * .001))); idle = 0; dirty = true; }, { passive: false });
  cv.addEventListener('dblclick', function () { yaw = .6; pitch = .25; dist = 1.9; tgt = [0, .55, 0]; dirty = true; });
  document.querySelectorAll('[data-v3-model]').forEach(function (b) {
    b.onclick = function () { model = b.dataset.v3Model; document.querySelectorAll('[data-v3-model]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); build(); dirty = true; };
  });
  var pz = document.getElementById('v3-press'); if (pz) pz.addEventListener('input', function () { press = pz.value / 100; build(); dirty = true; idle = 0; });
  document.querySelectorAll('[data-v3-zoom]').forEach(function (b) {
    b.onclick = function () { if (b.dataset.v3Zoom === 'ponta') { tgt = [0, .03, 0]; dist = .42; pitch = .2; } else { tgt = [0, .55, 0]; dist = 1.9; pitch = .25; } dirty = true; idle = 0; };
  });
  addEventListener('resize', size); size(); build(); requestAnimationFrame(frame);
})();
