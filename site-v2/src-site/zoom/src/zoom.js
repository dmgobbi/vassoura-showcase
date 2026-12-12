// /zoom: one continuous zoom from a broom to the Planck length, along one of three paths (the bristles, the
// wooden handle or the steel ferrule). z = log10(field of view in metres, across the shorter side of the screen).
// Input moves a target zT; a critically damped spring on a fixed 120 Hz step moves z; rendering interpolates
// between steps (no jitter). Only the broom is built before the first frame; the deeper scenes are built while
// the browser is idle, or at once if the visitor gets there first. Phones get fewer pixels, no shadows, no MSAA
// and lighter geometry, and the resolution drops whenever frames take longer than 20 ms.
import * as THREE from 'three';
import { VERT, TISSUE, FIBRIL, WOOD, METAL, PROTON, VACUUM, COMPOSITE } from './shaders.js';
import { makeBroom, makeCellulose, makeCloud, makeNucleus, makeBCC } from './scenes.js';

performance.mark('zx:start');
const root = document.getElementById('zx');
const DATA = JSON.parse(document.getElementById('zx-niveis').textContent);   // { paths: {cerdas: [...], ...}, names: {...} }
const canvas = root.querySelector('.zx__gl');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const coarse = matchMedia('(pointer: coarse)').matches;
const Q = { mobile: coarse || Math.min(screen.width, screen.height) < 700 };
const ZMIN = -34.72, RTOP = 0.3;
let ZMAX = 0.3;

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', alpha: false, stencil: false });
  if (!renderer.capabilities.isWebGL2) throw new Error('webgl2');
} catch (e) { root.classList.add('zx--sem-gl'); throw e; }
renderer.shadowMap.enabled = !Q.mobile; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;

// ---------- fullscreen shader layers
const quadGeo = new THREE.PlaneGeometry(2, 2), orthoCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
function shaderLayer(frag, extra) {
  const uniforms = Object.assign({ uOff: { value: 0 }, uRes: { value: new THREE.Vector2(1, 1) }, uW: { value: 1 }, uC: { value: new THREE.Vector2() }, uT: { value: 0 }, uRot: { value: 0 } }, extra || {});
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false });
  const scene = new THREE.Scene(); scene.add(new THREE.Mesh(quadGeo, mat));
  return { scene, cam: orthoCam, u: uniforms, linear: false };
}
const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// JS port of voro() in shaders.js: used to pick zoom targets that sit where we want them (inside a fibre wall,
// deep inside a steel grain)
function hash22(x, y) { let a = (x * 0.1031) % 1, b = (y * 0.1030) % 1, c = (x * 0.0973) % 1; a = a < 0 ? a + 1 : a; b = b < 0 ? b + 1 : b; c = c < 0 ? c + 1 : c;
  const dd = a * (b + 33.33) + b * (c + 33.33) + c * (a + 33.33); a += dd; b += dd; c += dd; const f = v => v - Math.floor(v); return [f((a + a) * c), f((a + b) * b)]; }
function hash12(x, y) { let a = (x * 0.1031) % 1, b = (y * 0.1031) % 1, c = (x * 0.1031) % 1; a = a < 0 ? a + 1 : a; b = b < 0 ? b + 1 : b; c = c < 0 ? c + 1 : c;
  const dd = a * (b + 33.33) + b * (c + 33.33) + c * (a + 33.33); a += dd; b += dd; c += dd; return (a + b) * c - Math.floor((a + b) * c); }
function voroEdge(px, py, jit) {
  const nx = Math.floor(px), ny = Math.floor(py), fx = px - nx, fy = py - ny; let md = 8, mr = [0, 0], mg = [0, 0];
  for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const h = hash22(nx + i, ny + j); const rx = i + 0.5 + jit * (h[0] - 0.5) - fx, ry = j + 0.5 + jit * (h[1] - 0.5) - fy; const d = rx * rx + ry * ry; if (d < md) { md = d; mr = [rx, ry]; mg = [i, j]; } }
  md = 8;
  for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const gx = mg[0] + i, gy = mg[1] + j, h = hash22(nx + gx, ny + gy); const rx = gx + 0.5 + jit * (h[0] - 0.5) - fx, ry = gy + 0.5 + jit * (h[1] - 0.5) - fy;
    const ddx = mr[0] - rx, ddy = mr[1] - ry; if (ddx * ddx + ddy * ddy > 1e-5) { const L = Math.hypot(rx - mr[0], ry - mr[1]); md = Math.min(md, (0.5 * (mr[0] + rx) * (rx - mr[0]) + 0.5 * (mr[1] + ry) * (ry - mr[1])) / L); } }
  return [md, hash12(nx + mg[0], ny + mg[1])];
}
function nearest(R, step, ok) { let best = 1e9, out = [0, 0]; for (let y = -R; y <= R; y += step) for (let x = -R; x <= R; x += step) if (ok(x, y)) { const r = Math.hypot(x, y); if (r < best) { best = r; out = [x, y]; } } return out; }
// bristle: a point in the S2 layer of a fibre wall near the centre (cell scale 11 µm)
const TT = nearest(14, 0.25, (x, y) => { const [md, h] = voroEdge(x / 11, y / 11, 0.85); const e = md * 11, tw = 3.7 + 0.8 * h; return e > 1.6 && e < 1.9 && tw - e > 1.2; });
// ferrule: a point at least 7 µm inside a ferrite grain (grain scale 20 µm)
const MT = nearest(30, 0.5, (x, y) => voroEdge(x / 20, y / 20, 0.9)[0] * 20 > 7);

const tissue = shaderLayer(TISSUE, { uCut: { value: 0 } });
const fibril = shaderLayer(FIBRIL);
const wood = shaderLayer(WOOD);
const metal = shaderLayer(METAL, { uG: { value: new THREE.Vector2(MT[0], MT[1]) } });
const proton = shaderLayer(PROTON, { uQ: { value: [new THREE.Vector2(), new THREE.Vector2(), new THREE.Vector2()] }, uN: { value: Array.from({ length: 11 }, () => new THREE.Vector3()) } });
const vacuum = shaderLayer(VACUUM, { uL: { value: 0 }, uQuark: { value: 1 }, uFoam: { value: 0 }, uQc: { value: new THREE.Vector3(1, 0.42, 0.34) } });

// cut end of the bristle = the tissue shader seen at 1 mm, baked once into a texture
function bakeCap() {
  const N = Q.mobile ? 512 : 1024, rt = new THREE.WebGLRenderTarget(N, N);
  tissue.u.uRes.value.set(N, N); tissue.u.uW.value = 1000; tissue.u.uC.value.set(0, 0);
  renderer.setRenderTarget(rt); renderer.render(tissue.scene, orthoCam); renderer.setRenderTarget(null);
  const px = new Uint8Array(N * N * 4); renderer.readRenderTargetPixels(rt, 0, 0, N, N, px); rt.dispose();
  const c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d'), img = g.createImageData(N, N);
  for (let y = 0; y < N; y++) img.data.set(px.subarray((N - 1 - y) * N * 4, (N - y) * N * 4), y * N * 4);
  g.putImageData(img, 0, 0); return c;
}
const broom = makeBroom(renderer, bakeCap(), Q);
const env = broom.scene.environment;
performance.mark('zx:broom');

// ---------- the deeper scenes, built lazily
function lazy(make, after) { const ly = { L: null, make() { if (!ly.L) { const t = performance.now(); ly.L = make(); if (after) after(ly.L); ly.ms = performance.now() - t; } return ly.L; } }; return ly; }
const S = {
  broom: { L: broom }, tissue: { L: tissue }, fibril: { L: fibril }, wood: { L: wood }, metal: { L: metal }, proton: { L: proton }, vacuum: { L: vacuum },
  cellulose: lazy(() => makeCellulose(env, Q)),
  cloudC: lazy(() => makeCloud('C', Q)),
  nucC: lazy(() => makeNucleus(env, 6, 6, 12, Q), () => setNeighbours()),
  bcc: lazy(() => makeBCC(env, Q)),
  cloudFe: lazy(() => makeCloud('Fe', Q)),
  nucFe: lazy(() => makeNucleus(env, 26, 30, 56, Q), () => setNeighbours())
};
// layer windows [hi, lo] in z; neighbours overlap by F so the weights always sum to one
const F = 0.35;
const TAIL = [['proton', -14.50, -16.40], ['vacuum', -16.05, -99]];
const PATHS = {
  cerdas: [['broom', 9, -3.05], ['tissue', -2.70, -6.30], ['fibril', -5.95, -8.25], ['cellulose', -7.90, -9.75], ['cloudC', -9.40, -13.30], ['nucC', -12.95, -14.85], ...TAIL],
  cabo: [['broom', 9, -2.25], ['wood', -1.90, -6.30], ['fibril', -5.95, -8.25], ['cellulose', -7.90, -9.75], ['cloudC', -9.40, -13.30], ['nucC', -12.95, -14.85], ...TAIL],
  virola: [['broom', 9, -2.25], ['metal', -1.90, -9.10], ['bcc', -8.75, -9.75], ['cloudFe', -9.40, -13.00], ['nucFe', -12.65, -14.85], ...TAIL]
};
for (const k in PATHS) PATHS[k] = PATHS[k].map(([n, hi, lo]) => ({ n, ly: S[n], hi, lo }));
let path = 'cerdas', LAYERS = PATHS[path], LEVELS = DATA.paths[path];
const weight = (ly, z) => ss(ly.hi, ly.hi - F, z) * ss(ly.lo, ly.lo + F, z);
function setNeighbours() {
  const nuc = (path === 'virola' ? S.nucFe : S.nucC).L; if (!nuc) return;
  nuc.neighbours.forEach((n, i) => proton.u.uN.value[i].set(n[0], n[1], n[2]));
}
// idle builder: current path first, then the others; each scene is compiled right after it is built
function idleQueue() { const o = []; for (const p of [path, 'cerdas', 'cabo', 'virola']) for (const l of PATHS[p]) if (l.ly.make && !l.ly.L && !o.includes(l.ly)) o.push(l.ly); return o; }
const idle = window.requestIdleCallback ? cb => requestIdleCallback(cb, { timeout: 700 }) : cb => setTimeout(cb, 120);
const precompiled = new Set();
function precompile(L) { if (precompiled.has(L)) return; precompiled.add(L); try { renderer.compile(L.scene, L.cam); } catch (e) { /* compiled on first draw instead */ } }
function buildSome() {
  const q = idleQueue();
  if (q.length) { q[0].make(); precompile(q[0].L); idle(buildSome); return; }
  for (const l of [tissue, fibril, wood, metal, proton, vacuum]) if (!precompiled.has(l)) { precompile(l); idle(buildSome); return; }
  performance.mark('zx:all-built');
}

function quarkPos(i, t, out) { const a = t * 0.55 + i * 2.094, r = 0.34 + 0.05 * Math.sin(t * 1.3 + i); out[0] = r * Math.cos(a) + 0.05 * Math.sin(t * 2.1 + i * 4); out[1] = r * Math.sin(a) * 0.85; return out; }
const qp = [0, 0];

function updateLayer(L, z, t, aspect, w, h, still) {
  const minPx = Math.min(w, h);
  if (L === tissue) { const W = Math.pow(10, z + 6), s = ss(2.9, 1.25, z + 6); L.u.uW.value = W; L.u.uC.value.set(TT[0] * s, TT[1] * s); }
  else if (L === wood) { L.u.uW.value = Math.pow(10, z + 6); L.u.uC.value.set(0, 0); }
  else if (L === metal) { const W = Math.pow(10, z + 6), s = ss(2.6, 1.3, z + 6); L.u.uW.value = W; L.u.uC.value.set(MT[0] * s, MT[1] * s); }
  else if (L === fibril) { const W = Math.pow(10, z + 9), s = path === 'cabo' ? 0 : ss(2.3, 1.0, z + 9), c = Math.cos(0.17), sn = Math.sin(0.17); L.u.uW.value = W; L.u.uC.value.set(3.55 * c * s, 3.55 * sn * s); }
  else if (L === proton) {
    const W = Math.pow(10, z + 15), s = ss(-0.1, -0.95, z + 15); L.u.uW.value = W;
    for (let i = 0; i < 3; i++) { quarkPos(i, t, qp); L.u.uQ.value[i].set(qp[0], qp[1]); }
    quarkPos(0, t, qp); L.u.uC.value.set(qp[0] * s, qp[1] * s);
  }
  else if (L === vacuum) {
    const lp = Math.log10(1.616255e-35); L.u.uL.value = (z - lp) * 3.321928; L.u.uW.value = 1;
    L.u.uQuark.value = ss(-20.0, -17.6, z); L.u.uFoam.value = ss(-31.8, -34.2, z);
  }
  // the HUD covers the bottom of the screen: put the point we dive into a little above the middle
  const focus = open ? (aspect < 0.8 ? 0.11 : 0.03) : (aspect < 0.8 ? 0.12 : 0.0);
  if (L.u) { L.u.uRes.value.set(w, h); L.u.uT.value = t; L.u.uOff.value = focus * h / minPx; }
  else { L.update(z, t, yaw, aspect, still, renderer.getPixelRatio(), minPx, path); L.cam.setViewOffset(w, h, 0, focus * h, w, h); }
}

// ---------- render targets + composite
const rtOpts = { type: THREE.HalfFloatType, samples: Q.mobile ? 0 : 4 };
const rtA = new THREE.WebGLRenderTarget(4, 4, rtOpts), rtB = new THREE.WebGLRenderTarget(4, 4, rtOpts);
const comp = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: COMPOSITE, depthTest: false, depthWrite: false,
  uniforms: { tA: { value: null }, tB: { value: null }, wA: { value: 1 }, wB: { value: 0 }, linA: { value: 1 }, linB: { value: 0 }, uRes: { value: new THREE.Vector2() }, uT: { value: 0 }, uExp: { value: 1.0 } } });
const compScene = new THREE.Scene(); compScene.add(new THREE.Mesh(quadGeo, comp));

let open = false, scale = 1, W = 1, H = 1;
const QUAL_OPEN = Q.mobile ? 1.5 : 1.75, QUAL_CLOSED = Q.mobile ? 1.0 : 1.25;
function resize() {
  const r = canvas.getBoundingClientRect(); W = Math.max(1, Math.round(r.width)); H = Math.max(1, Math.round(r.height));
  const dpr = Math.min(window.devicePixelRatio || 1, open ? QUAL_OPEN : QUAL_CLOSED) * (open ? scale : 1);
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false);
  const w = Math.round(W * dpr), h = Math.round(H * dpr);
  rtA.setSize(w, h); rtB.setSize(w, h); comp.uniforms.uRes.value.set(w, h);
  ZMAX = Math.log10(2.0 * Math.min(1, W / H));
}
new ResizeObserver(() => { resize(); if (!running) frame(performance.now()); }).observe(canvas);

// ---------- motion state
let z = 0.3, zPrev = 0.3, v = 0, zT = 0.3, yaw = 0.55, yawV = 0, t0 = performance.now();
const tour = { on: false, i: 0, dwell: 0 };
const back = { on: false, from: 0, t: 0, dur: 4 };
const STEP = 1 / 120, DWELL = 0.5, END_PAUSE = 2;
let autoBack = 0;
const rate = zz => 1 + 5 * ss(-19.3, -21, zz) * ss(-33.6, -31.8, zz);   // the empty "desert" goes by faster
function clampT() { zT = Math.min(ZMAX, Math.max(ZMIN, zT)); }
function atEnd() { return levelAt(z) === LEVELS.length - 1; }
function atStart() { return levelAt(z) === 0; }
const easeInOutCubic = u => u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
function physics(dt) {
  if (back.on) {
    back.t += dt;
    const u = Math.min(1, back.t / back.dur);
    z = back.from + (ZMAX - back.from) * easeInOutCubic(u);
    zT = z; v = 0;
    if (u >= 1) { back.on = false; z = zT = ZMAX; v = 0; updateControls(); }
    return;
  }
  if (tour.on) {
    const L = LEVELS[tour.i]; zT = L.z;
    if (Math.abs(z - zT) < 0.03 && Math.abs(v) < 0.4) {
      tour.dwell += dt;
      if (tour.i === LEVELS.length - 1) {
        if (tour.dwell > 0) { tour.dwell = 0; setTour(false); scheduleAutoBack(); }
      } else if (tour.dwell > DWELL) { tour.dwell = 0; tour.i++; }
    }
  }
  clampT();
  // the tour uses a stiffer spring: snappy moves, short stops
  const k = tour.on ? 150 : 70, c = 2 * Math.sqrt(k), vmax = (tour.on ? 7 : 2.6) * rate(z) * (Math.abs(zT - z) > 3 ? 2.2 : 1);
  v += (k * (zT - z) - c * v) * dt; v = Math.max(-vmax, Math.min(vmax, v)); z += v * dt;
  yaw += yawV * dt; yawV *= Math.exp(-dt * 3);
  if (!dragging && !reduce && !tour.on) yaw += dt * 0.025;
}

// ---------- HUD
const $ = s => root.querySelector(s);
const hud = { num: $('.zx__num'), pow: $('.zx__pow'), idx: $('.zx__idx'), name: $('.zx__name'), txt: $('.zx__txt'), tag: $('.zx__tag'), src: $('.zx__src'), card: $('.zx__card'), mark: $('.zx__mark'), tourBtn: $('[data-act="tour"]'), prevBtn: $('[data-act="prev"]'), nextBtn: $('[data-act="next"]'), parts: root.querySelectorAll('[data-part]') };
const SUP = { '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' };
const sup = n => String(n).split('').map(ch => SUP[ch]).join('');
const UNITS = [[0, 'm'], [-2, 'cm'], [-3, 'mm'], [-6, 'µm'], [-9, 'nm'], [-12, 'pm'], [-15, 'fm'], [-18, 'am']];
function fmt(zz) {
  const e = Math.floor(zz + 1e-9), pow = '10' + sup(e) + ' m';
  if (zz < -18) { const m = Math.pow(10, zz - e); return [m.toFixed(1).replace('.', ',') + ' × 10' + sup(e) + ' m', zz < -33.5 ? (Math.pow(10, zz) / 1.616255e-35).toFixed(1).replace('.', ',') + ' comprimentos de Planck' : pow]; }
  let u = UNITS[0]; for (const x of UNITS) if (zz >= x[0] - 1e-9) { u = x; break; } else u = x;
  const val = Math.pow(10, zz - u[0]); const s = val >= 100 ? val.toFixed(0) : val >= 10 ? val.toFixed(1) : val.toFixed(2);
  return [s.replace('.', ',') + ' ' + u[1], pow];
}
let lastFmt = '', lastLevel = -1;
function levelAt(zz) { let best = 0; for (let i = 0; i < LEVELS.length; i++) if (zz <= LEVELS[i].from + 1e-6) best = i; return best; }
function updateHud(zz) {
  const f = fmt(zz); const key = f[0] + f[1];
  if (key !== lastFmt) { hud.num.textContent = f[0]; hud.pow.textContent = f[1]; lastFmt = key; }
  const li = levelAt(zz);
  if (li !== lastLevel) {
    lastLevel = li; const L = LEVELS[li];
    hud.card.classList.remove('is-in'); void hud.card.offsetWidth;
    hud.idx.textContent = String(li + 1).padStart(2, '0') + ' / ' + LEVELS.length + ' · ' + DATA.names[path];
    hud.name.textContent = L.nome; hud.txt.textContent = L.texto; hud.tag.textContent = L.tipo;
    if (L.fonte) { hud.src.hidden = false; hud.src.textContent = L.fonte[0]; hud.src.href = L.fonte[1]; } else hud.src.hidden = true;
    hud.card.classList.add('is-in');
    root.querySelectorAll('.zx__lvl').forEach((b, i) => b.classList.toggle('is-on', i === li));
  }
  hud.mark.style.transform = 'translate3d(0,' + (Math.max(0, RTOP - zz) / (RTOP - ZMIN) * 100).toFixed(3) + '%,0)';
  root.classList.toggle('zx--top', zz > -2.0);
  updateControls();
}
// ruler: one tick per power of ten, a button per level of the current path
const lv = $('.zx__lvls');
{
  const rl = $('.zx__ticks'); let h = '';
  for (let e = 0; e >= -35; e--) h += '<i style="top:' + ((RTOP - e) / (RTOP - ZMIN) * 100).toFixed(2) + '%"' + (e % 5 === 0 ? ' class="b"' : '') + '></i>';
  rl.innerHTML = h;
  lv.addEventListener('click', e => { const b = e.target.closest('.zx__lvl'); if (!b) return; userSteer(); zT = LEVELS[+b.dataset.i].z; });
}
function buildRuler() { lv.innerHTML = LEVELS.map((l, i) => '<button type="button" class="zx__lvl" data-i="' + i + '" style="top:' + ((RTOP - l.z) / (RTOP - ZMIN) * 100).toFixed(2) + '%"><span>' + l.curto + '</span></button>').join(''); }

// ---------- paths: pick a part of the broom (buttons, or tap the part)
function setPath(p, go) {
  if (!PATHS[p]) return;
  const changed = p !== path;
  path = p; LAYERS = PATHS[p]; LEVELS = DATA.paths[p];
  hud.parts.forEach(b => b.setAttribute('aria-pressed', b.dataset.part === p ? 'true' : 'false'));
  if (changed) {
    buildRuler(); lastLevel = -1; setNeighbours();
    // deeper than the broom, another path is another world: cut back to the whole broom first
    if (z < -2.0) { z = zPrev = zT = -1.0; v = 0; broom.snap(p); }
  }
  if (go) { userSteer(); zT = LEVELS[1].z; }
  idleQueue().slice(0, 1).forEach(l => idle(() => { l.make(); precompile(l.L); }));
  wake();
}
hud.parts.forEach(b => b.addEventListener('click', () => setPath(b.dataset.part, true)));
const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
function partAt(cx, cy) {
  if (z < -2.0) return null;
  const r = canvas.getBoundingClientRect(); ndc.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(ndc, broom.cam); const hit = ray.intersectObjects(broom.pickers, false)[0];
  return hit ? hit.object.userData.part : null;
}

// ---------- input (only while open; the inline preview never takes touch, so the page always scrolls)
let dragging = false; const ptrs = new Map(); let pinch0 = null, drag0 = null, tap = null;
const GAIN = 3.2;
canvas.addEventListener('wheel', e => {
  if (!open) return; e.preventDefault(); userSteer();
  const dy = e.deltaMode === 1 ? e.deltaY * 16 : e.deltaMode === 2 ? e.deltaY * 400 : e.deltaY;
  zT += Math.max(-120, Math.min(120, dy)) * (e.ctrlKey ? 0.012 : 0.0028) * rate(z); clampT();
}, { passive: false });
canvas.addEventListener('pointerdown', e => {
  if (!open) return; canvas.setPointerCapture(e.pointerId); ptrs.set(e.pointerId, { x: e.clientX, y: e.clientY });
  tap = ptrs.size === 1 ? { x: e.clientX, y: e.clientY, t: performance.now() } : null;
  userSteer(); startGesture();
});
canvas.addEventListener('pointermove', e => {
  if (!open) return;
  if (!ptrs.has(e.pointerId)) { if (e.pointerType === 'mouse') canvas.style.cursor = partAt(e.clientX, e.clientY) ? 'pointer' : ''; return; }
  const p = ptrs.get(e.pointerId); p.x = e.clientX; p.y = e.clientY;
  if (tap && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) > 8) tap = null;
  if (ptrs.size >= 2 && pinch0) { zT = pinch0.z - Math.log10(dist() / pinch0.d) * GAIN * rate(z); clampT(); }
  else if (ptrs.size === 1 && drag0) {
    const dx = p.x - drag0.x, dy = p.y - drag0.y;
    zT = drag0.z + (dy / H) * 2.2 * rate(z); clampT();
    yawV = 0; yaw = drag0.yaw - dx / W * 2.2;
  }
});
const endP = e => {
  if (tap && e.type === 'pointerup' && ptrs.size === 1 && performance.now() - tap.t < 400) { const part = partAt(e.clientX, e.clientY); if (part) { zT = drag0 ? drag0.z : zT; setPath(part, true); } }
  tap = null; ptrs.delete(e.pointerId); startGesture(); if (!ptrs.size) dragging = false;
};
canvas.addEventListener('pointerup', endP); canvas.addEventListener('pointercancel', endP);
function dist() { let a = null, d = 1; for (const p of ptrs.values()) { if (!a) a = p; else { d = Math.hypot(a.x - p.x, a.y - p.y) || 1; break; } } return d; }
function startGesture() {
  dragging = ptrs.size > 0; pinch0 = drag0 = null;
  if (ptrs.size >= 2) pinch0 = { d: dist(), z: zT };
  else if (ptrs.size === 1) { const p = ptrs.values().next().value; drag0 = { x: p.x, y: p.y, z: zT, yaw }; }
}
const keys = new Set();
addEventListener('keydown', e => {
  if (!open) return;
  if (e.key === 'Escape') { close(); return; }
  if (e.key === ' ') { e.preventDefault(); if (back.on) stopBack(); else if (atEnd() || autoBack) goBack(); else setTour(!tour.on); return; }
  if (['ArrowUp', 'ArrowDown', '+', '=', '-', '_', 'PageUp', 'PageDown', 'Home', 'End', 'ArrowLeft', 'ArrowRight'].includes(e.key)) e.preventDefault();
  if (e.key === 'PageDown') next(); if (e.key === 'PageUp') jump(-1);
  if (e.key === 'Home') { userSteer(); zT = ZMAX; } if (e.key === 'End') { userSteer(); zT = ZMIN; }
  keys.add(e.key);
});
addEventListener('keyup', e => keys.delete(e.key));
function keyInput(dt) {
  let d = 0; if (keys.has('ArrowUp') || keys.has('+') || keys.has('=')) d -= 1; if (keys.has('ArrowDown') || keys.has('-') || keys.has('_')) d += 1;
  if (d) { userSteer(); zT = z + d * 0.3 * rate(z); clampT(); }
  if (keys.has('ArrowLeft')) yaw -= dt * 0.8; if (keys.has('ArrowRight')) yaw += dt * 0.8;
}
function jump(dir) { userSteer(); const li = levelAt(z); const n = Math.max(0, Math.min(LEVELS.length - 1, li + dir)); zT = LEVELS[n].z; wake(); }
// next level, at once (a cut, not a glide); during the tour the tour carries on from there
function next() {
  if (atEnd()) { userSteer(); z = zPrev = zT = ZMAX; v = 0; lastLevel = -1; updateControls(); wake(); return; }
  cancelAutoBack();
  stopBack();
  let n = LEVELS.findIndex(l => l.z < z - 0.05); if (n < 0) return;
  z = zPrev = zT = LEVELS[n].z; v = 0;
  if (tour.on) { tour.i = n; tour.dwell = 0; }
  wake();
}
root.querySelectorAll('[data-act]').forEach(b => b.addEventListener('click', () => {
  const a = b.dataset.act;
  if (a === 'in') { userSteer(); zT -= 0.5 * rate(z); clampT(); }
  if (a === 'out') { userSteer(); zT += 0.5 * rate(z); clampT(); }
  if (a === 'next') next();
  if (a === 'prev') jump(-1);
  if (a === 'tour') { if (back.on) stopBack(); else if (atEnd() || autoBack) goBack(); else setTour(!tour.on); }
  if (a === 'open') openX();
  if (a === 'close') close();
}));
function setTour(on) {
  if (on) { cancelAutoBack(); stopBack(); }
  if (on && !tour.on) { tour.i = Math.max(0, LEVELS.findIndex(l => l.z < z - 0.05)); tour.dwell = 0; if (LEVELS.findIndex(l => l.z < z - 0.05) < 0) on = false; }
  tour.on = on;
  updateControls();
}
function cancelAutoBack() {
  if (autoBack) { clearTimeout(autoBack); autoBack = 0; }
}
function scheduleAutoBack() {
  cancelAutoBack();
  autoBack = setTimeout(() => { autoBack = 0; goBack(); }, END_PAUSE * 1000);
  updateControls();
}
function goBack() {
  cancelAutoBack();
  setTour(false);
  if (atStart() && !back.on) { updateControls(); return; }
  if (reduce) {
    back.on = false;
    z = zPrev = zT = ZMAX; v = 0; lastLevel = -1;
    updateControls(); wake();
    return;
  }
  back.on = true; back.from = z; back.t = 0;
  back.dur = 3 + 2 * Math.max(0, Math.min(1, (ZMAX - z) / (ZMAX - ZMIN)));
  v = 0; zT = z;
  updateControls(); wake();
}
function stopBack() {
  if (!back.on) return;
  back.on = false; zT = z; v = 0;
  updateControls();
}
function userSteer() {
  cancelAutoBack();
  stopBack();
  setTour(false);
}
function showIco(btn, name) {
  if (!btn) return;
  // SVG's .hidden property does not reliably toggle the hidden attribute, so the CSS [hidden] rule would miss it
  btn.querySelectorAll('.zx__ico').forEach(el => {
    if (el.classList.contains('zx__ico--' + name)) el.removeAttribute('hidden');
    else el.setAttribute('hidden', '');
  });
}
let lastCtl = '';
function updateControls() {
  if (!hud.tourBtn) return;
  const end = atEnd(), start = atStart(), returning = back.on, hint = !!autoBack;
  const key = [end, start, returning, hint, tour.on, path].join('|');
  if (key === lastCtl) return;
  lastCtl = key;
  if (hud.prevBtn) hud.prevBtn.disabled = start && !returning;
  if (hud.nextBtn) {
    const toStart = end && !returning;
    hud.nextBtn.dataset.mode = toStart ? 'start' : 'next';
    showIco(hud.nextBtn, toStart ? 'start' : 'fwd');
    hud.nextBtn.setAttribute('aria-label', toStart ? 'Ir ao início' : 'Pular para o próximo nível');
    hud.nextBtn.title = toStart ? 'Ir ao início' : 'Próximo nível';
  }
  const backMode = (end || returning) && !tour.on;
  hud.tourBtn.classList.toggle('zx__tour--back', backMode);
  hud.tourBtn.classList.toggle('zx__tour--hint', hint && backMode);
  showIco(hud.tourBtn, backMode ? 'back' : 'play');
  const span = hud.tourBtn.querySelector('span');
  if (backMode) {
    span.innerHTML = 'Voltar<span class="zx__tour-more"> à vassoura</span>';
    hud.tourBtn.setAttribute('aria-label', 'Voltar à vassoura');
    hud.tourBtn.setAttribute('aria-pressed', returning ? 'true' : 'false');
  } else {
    span.textContent = tour.on ? 'Pausar' : 'Viagem';
    hud.tourBtn.setAttribute('aria-label', tour.on ? 'Pausar' : 'Viagem');
    hud.tourBtn.setAttribute('aria-pressed', tour.on ? 'true' : 'false');
  }
}

// ---------- open / close (fixed overlay; the page under it is locked, Esc and Back close it)
let pushed = false;
function openX() {
  if (open) return; open = true; root.classList.add('zx--open'); document.documentElement.classList.add('zx-lock');
  root.querySelector('.zx__hud').hidden = false; scale = 1; resize(); lastLevel = -1; updateHud(z);
  if (location.hash !== '#explorar') { history.pushState({ zx: 1 }, '', '#explorar'); pushed = true; }
  setTimeout(() => $('.zx__exit').focus({ preventScroll: true }), 50);
  wake();
}
function close() {
  if (!open) return; open = false; cancelAutoBack(); stopBack(); setTour(false); root.classList.remove('zx--open'); document.documentElement.classList.remove('zx-lock');
  root.querySelector('.zx__hud').hidden = true; zT = ZMAX; ptrs.clear(); resize();
  if (pushed) { pushed = false; history.back(); } else if (location.hash === '#explorar') history.replaceState(null, '', location.pathname);
  $('[data-act="open"]').focus({ preventScroll: true });
}
addEventListener('popstate', () => { if (open && location.hash !== '#explorar') { pushed = false; close(); } });

// ---------- loop
let running = false, visible = true, acc = 0, last = performance.now(), lastScaleChange = 0, skip = false;
const FT = new Float32Array(20); let ftN = 0, ftI = 0;
const stats = { frames: 0, slow: 0 };
new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible) wake(); }, { threshold: 0.01 }).observe(root);
document.addEventListener('visibilitychange', () => { if (!document.hidden) wake(); });
function wake() { if (!running) { running = true; last = performance.now(); requestAnimationFrame(loop); } }
function loop(now) {
  if (document.hidden || (!open && !visible)) { running = false; return; }
  const raw = (now - last) / 1000; let dt = Math.min(0.1, raw); last = now; acc += dt;
  keyInput(dt);
  while (acc >= STEP) { zPrev = z; physics(STEP); acc -= STEP; }
  // the inline preview behind the title runs at half rate on phones: it is a backdrop, the page must scroll freely
  skip = !open && Q.mobile ? !skip : false;
  if (!skip) frame(now, zPrev + (z - zPrev) * (acc / STEP));
  // adaptive resolution: if frames take longer than 20 ms, draw fewer pixels; recover slowly when there is room
  if (open) {
    stats.frames++; if (raw > 0.020) stats.slow++;
    FT[ftI] = raw; ftI = (ftI + 1) % FT.length; ftN = Math.min(FT.length, ftN + 1);
    if (ftN === FT.length) {
      let s = 0; for (let i = 0; i < FT.length; i++) s += FT[i]; const avg = s / FT.length;
      if (avg > 0.020 && scale > 0.5 && now - lastScaleChange > 700) { scale = Math.max(0.5, scale - 0.15); resize(); lastScaleChange = now; ftN = 0; }
      else if (avg < 0.0125 && scale < 1 && now - lastScaleChange > 4000) { scale = Math.min(1, scale + 0.1); resize(); lastScaleChange = now; ftN = 0; }
    }
  }
  if (!open && reduce) { running = false; return; }
  requestAnimationFrame(loop);
}
let first = true;
function frame(now, zz) {
  if (zz === undefined) zz = z;
  const t = (now - t0) / 1000, w = rtA.width, h = rtA.height, aspect = W / H;
  // the two heaviest layers, without allocating
  let a = null, wa = 0, b = null, wb = 0;
  for (let i = 0; i < LAYERS.length; i++) { const l = LAYERS[i], wt = weight(l, zz); if (wt <= 0.002) continue; if (wt > wa) { b = a; wb = wa; a = l; wa = wt; } else if (wt > wb) { b = l; wb = wt; } }
  if (!a) return;
  const sum = wa + wb || 1;
  const La = a.ly.L || a.ly.make(), Lb = b ? (b.ly.L || b.ly.make()) : null;
  updateLayer(La, zz, t, aspect, w, h, !open && reduce); renderer.setRenderTarget(rtA); renderer.render(La.scene, La.cam);
  if (Lb) { updateLayer(Lb, zz, t, aspect, w, h, !open && reduce); renderer.setRenderTarget(rtB); renderer.render(Lb.scene, Lb.cam); }
  renderer.setRenderTarget(null);
  const u = comp.uniforms;
  u.tA.value = rtA.texture; u.wA.value = wa / sum; u.linA.value = La.linear ? 1 : 0;
  u.tB.value = rtB.texture; u.wB.value = Lb ? wb / sum : 0; u.linB.value = Lb && Lb.linear ? 1 : 0;
  u.uT.value = t % 100;
  renderer.render(compScene, orthoCam);
  if (open) updateHud(zz);
  if (first) { first = false; performance.mark('zx:first-frame'); requestAnimationFrame(() => { root.classList.add('zx--pronto'); idle(buildSome); }); }
}

// testing hook
window.__zx = { _b: () => broom, get z() { return z; }, set: v2 => { cancelAutoBack(); back.on = false; z = zPrev = zT = v2; v = 0; lastLevel = -1; lastCtl = ''; updateControls(); }, target: v2 => { zT = v2; }, open: openX, close, get scale() { return scale; }, get path() { return path; }, setPath, next, prev: () => jump(-1), goBack,
  get tour() { return tour.on; }, tourState: tour, get back() { return back.on; }, tourOn: () => setTour(true), get levels() { return LEVELS; }, stats, built: () => Object.fromEntries(Object.entries(S).filter(([, l]) => l.make).map(([k, l]) => [k, l.L ? Math.round(l.ms) : null])), partAt };
buildRuler(); hud.parts.forEach(b => b.setAttribute('aria-pressed', b.dataset.part === path ? 'true' : 'false'));
resize(); z = zPrev = zT = ZMAX; updateControls(); wake();
if (location.hash === '#explorar') openX();
