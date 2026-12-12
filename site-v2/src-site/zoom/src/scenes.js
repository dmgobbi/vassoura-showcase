// 3D scenes for /zoom: the broom (metres), cellulose (ångström), the iron crystal (ångström), electron clouds
// (picometres) and nuclei (femtometres). Each scene works in its own unit so float precision never runs out.
// Q.mobile (coarse pointer) trims geometry, particles and texture sizes; nothing changes in what is shown.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

// ---------- small deterministic random + noise
export function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function periodicNoise(R, n) { const ph = [], am = []; for (let i = 0; i < n; i++) { ph.push(R() * 6.283); am.push(1 / (1 + i * 0.6)); } return (u, k) => { let s = 0; for (let i = 0; i < n; i++) s += am[i] * Math.sin(6.283 * u * (k * (i + 1)) + ph[i]); return s; }; }
const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// ---------- procedural textures
// Wood grain: the tone depends only on u (across the grain, periodic) plus a gentle warp in v, so it is computed
// once into a 1D table and looked up per pixel (about 20x faster than evaluating the noise per pixel).
function woodCanvas(w, h, light, dark, seed, rings, varnish) {
  const R = rng(seed), c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'), img = g.createImageData(w, h), d = img.data;
  const nA = periodicNoise(R, 6), nB = periodicNoise(R, 5), warpP = [R() * 6.28, R() * 6.28, R() * 6.28];
  const N = 4096, lut = new Uint8ClampedArray((N + 1) * 3);
  for (let i = 0; i <= N; i++) {
    const u = i / N;
    const band = 0.5 + 0.5 * Math.sin(6.283 * u * rings + 1.6 * nA(u, 3));
    const late = Math.pow(band, 3.2);                    // darker latewood lines
    const fine = 0.5 + 0.12 * nB(u, 40);                 // fine fibre streaks
    const t = 0.16 + 0.42 * late + 0.30 * (fine - 0.5) + 0.06 * Math.sin(6.283 * u * rings * 7.0 + 3.0 * nB(u, 2));
    for (let k = 0; k < 3; k++) lut[i * 3 + k] = light[k] + (dark[k] - light[k]) * t;
  }
  for (let y = 0; y < h; y++) {
    const v = y / h;
    const warp = 0.010 * Math.sin(v * 6.283 * 1.1 + warpP[0]) + 0.004 * Math.sin(v * 6.283 * 2.9 + warpP[1]);
    for (let x = 0; x < w; x++) {
      let u = x / w + warp; u -= Math.floor(u);
      const j = ((u * N) | 0) * 3, i = (y * w + x) * 4;
      d[i] = lut[j]; d[i + 1] = lut[j + 1]; d[i + 2] = lut[j + 2]; d[i + 3] = 255;
    }
  }
  // pores: short dark dashes along the grain
  for (let k = 0; k < w * h / 900; k++) {
    const x = (R() * w) | 0, y0 = (R() * h) | 0, L = 3 + (R() * 10) | 0, a = 0.25 + R() * 0.25;
    for (let y = y0; y < Math.min(h, y0 + L); y++) { const i = (y * w + x) * 4; d[i] *= 1 - a; d[i + 1] *= 1 - a; d[i + 2] *= 1 - a; }
  }
  g.putImageData(img, 0, 0);
  if (varnish) { g.globalCompositeOperation = 'multiply'; g.fillStyle = varnish; g.fillRect(0, 0, w, h); }
  return c;
}
function fibreCanvas(seed) {
  const R = rng(seed), w = 64, h = 512, c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'), img = g.createImageData(w, h), d = img.data, n = periodicNoise(R, 7);
  const nodes = []; for (let i = 0; i < 6; i++) nodes.push([R() * h, 1 + R() * 2]);
  const col = new Float32Array(w); for (let x = 0; x < w; x++) col[x] = 0.62 + 0.18 * n(x / w, 5) / 2.5;
  for (let y = 0; y < h; y++) {
    let nd = 0; for (const [ny, nw] of nodes) nd += 0.18 * Math.exp(-((y - ny) * (y - ny)) / (nw * nw));
    for (let x = 0; x < w; x++) {
      const t = col[x] + 0.08 * Math.sin((x / w) * 6.283 * 24 + 0.3 * Math.sin(y * 0.02)) - nd;
      const v = Math.max(0, Math.min(255, t * 255)); const i = (y * w + x) * 4; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
    }
  }
  g.putImageData(img, 0, 0); return c;
}
function tex(canvas, srgb, rep) { const t = new THREE.CanvasTexture(canvas); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); t.anisotropy = 8; return t; }

// ---------- the broom
// Three ways in, one per part: 'cerdas' (a stray bristle's cut end), 'cabo' (the varnished handle) and 'virola'
// (the steel ferrule). Each part has a close-up point (tip) and the direction the camera arrives from (axis).
export const Y0 = 0.55;   // default camera yaw: the handle and ferrule close-ups face it
export function makeBroom(renderer, capCanvas, Q) {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x050608);
  scene.fog = new THREE.Fog(0x050608, 3.5, 11);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; pmrem.dispose();
  scene.environmentIntensity = 0.35;
  const shadows = !Q.mobile;

  const key = new THREE.SpotLight(0xfff1e0, 70, 0, 0.42, 0.85, 2); key.position.set(-1.5, 3.4, 2.0); key.target.position.set(0, 0.5, 0);
  if (shadows) { key.castShadow = true; key.shadow.mapSize.set(1536, 1536); key.shadow.bias = -0.0003; key.shadow.normalBias = 0.002; key.shadow.camera.near = 1; key.shadow.camera.far = 8; key.shadow.radius = 5; }
  const rim = new THREE.DirectionalLight(0xbfd4ff, 2.2); rim.position.set(1.4, 1.8, -2.4);
  const fill = new THREE.DirectionalLight(0xffe2c4, Q.mobile ? 0.5 : 0.35); fill.position.set(2, 0.4, 1.5);
  scene.add(key, rim, fill, key.target);

  const floor = new THREE.Mesh(new THREE.CircleGeometry(60, 64), new THREE.MeshStandardMaterial({ color: 0x0b0c0e, roughness: 0.62, metalness: 0.0, envMapIntensity: 0.4 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = shadows; scene.add(floor);

  const broom = new THREE.Group(); scene.add(broom);
  const BR_LEN = 0.15, HEAD_Y = BR_LEN + 0.026, RS = Q.mobile ? 32 : 64, TX = Q.mobile ? 512 : 1024;
  // handle: varnished eucalyptus
  const handleTex = tex(woodCanvas(TX, TX, [170, 118, 74], [96, 58, 32], 7, 9, '#ead0b4'), true, [1, 3]);
  const handleMat = Q.mobile ? new THREE.MeshStandardMaterial({ map: handleTex, roughness: 0.34, bumpMap: handleTex, bumpScale: 0.6 })
    : new THREE.MeshPhysicalMaterial({ map: handleTex, roughness: 0.42, clearcoat: 0.7, clearcoatRoughness: 0.22, bumpMap: handleTex, bumpScale: 0.6 });
  const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.0112, 0.0118, 1.2, RS, 1), handleMat);
  handle.position.y = HEAD_Y + 0.025 + 0.6; handle.castShadow = shadows; broom.add(handle);
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.0116, 0.0116, 0.035, 32), new THREE.MeshStandardMaterial({ color: 0x15171a, roughness: 0.3 }));
  tip.position.y = handle.position.y + 0.6 + 0.0175; tip.castShadow = shadows; broom.add(tip);
  const ferrule = new THREE.Mesh(new THREE.CylinderGeometry(0.0135, 0.0135, 0.04, RS, 1, true), new THREE.MeshStandardMaterial({ color: 0xb9bcc2, metalness: 1, roughness: 0.28 }));
  ferrule.position.y = HEAD_Y + 0.045; broom.add(ferrule);
  // head: raw pine block
  const headTex = tex(woodCanvas(TX, TX / 4, [184, 146, 102], [128, 92, 58], 11, 9, null), true, [1, 1]);
  const head = new THREE.Mesh(new RoundedBoxGeometry(0.30, 0.05, 0.062, Q.mobile ? 2 : 4, 0.006),
    new THREE.MeshStandardMaterial({ map: headTex, roughness: 0.78, bumpMap: headTex, bumpScale: 0.5 }));
  head.position.y = HEAD_Y; head.castShadow = shadows; head.receiveShadow = shadows; broom.add(head);
  // bristles: piassava, in tufts set into drilled holes (one instanced mesh)
  const fibre = tex(fibreCanvas(5), false, [1, 1]);
  const bgeo = new THREE.CylinderGeometry(0.00062, 0.00042, 1, 6, Q.mobile ? 3 : 6, true); bgeo.translate(0, -0.5, 0);
  { const pos = bgeo.attributes.position; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i); pos.setX(i, pos.getX(i) + 0.010 * y * y); } }
  const bmat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.48, metalness: 0, bumpMap: fibre, bumpScale: 1.2, roughnessMap: fibre });
  const R = rng(42), list = [], PER = Q.mobile ? 22 : 38;
  const rows = [-0.019, -0.0065, 0.0065, 0.019], cols = 17;
  for (const rz of rows) for (let ci = 0; ci < cols; ci++) {
    const hx = -0.132 + (0.264 * ci) / (cols - 1) + (rz > 0 ? 0.004 : -0.004);
    for (let k = 0; k < PER; k++) {
      const a = R() * 6.283, rr = Math.sqrt(R()) * 0.0042;
      const root = new THREE.Vector3(hx + Math.cos(a) * rr, BR_LEN, rz + Math.sin(a) * rr);
      const dir = new THREE.Vector3(hx * 1.05 + (R() - 0.5) * 0.09, -1, rz * 2.6 + (R() - 0.5) * 0.09).normalize();
      const tipY = R() * 0.006;
      list.push([root, dir, (BR_LEN - tipY) / -dir.y]);
    }
  }
  const inst = new THREE.InstancedMesh(bgeo, bmat, list.length);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), down = new THREE.Vector3(0, -1, 0), col = new THREE.Color(), sc = new THREE.Vector3();
  list.forEach(([root, dir, L], i) => {
    q.setFromUnitVectors(down, dir); q.multiply(q2.setFromAxisAngle(down, R() * 6.283));
    m4.compose(root, q, sc.set(1, L, 1)); inst.setMatrixAt(i, m4);
    const t = R(); col.setRGB(0.20 + 0.16 * t, 0.115 + 0.08 * t, 0.06 + 0.04 * t, THREE.SRGBColorSpace); if (R() < 0.06) col.multiplyScalar(1.35); inst.setColorAt(i, col);
  });
  inst.castShadow = shadows; inst.receiveShadow = shadows; broom.add(inst);
  // the stray bristle we dive into, with its cut end
  const heroRoot = new THREE.Vector3(0.118, BR_LEN, 0.024), heroDir = new THREE.Vector3(0.30, -0.42, 1).normalize(), heroLen = 0.13;
  const hgeo = new THREE.CylinderGeometry(0.0005, 0.0005, heroLen, Q.mobile ? 24 : 48, Q.mobile ? 12 : 24, true); hgeo.translate(0, -heroLen / 2, 0);
  const hmat = new THREE.MeshStandardMaterial({ color: new THREE.Color().setRGB(0.32, 0.19, 0.105, THREE.SRGBColorSpace), roughness: 0.46, bumpMap: fibre, bumpScale: 1.5, map: fibre });
  const hero = new THREE.Mesh(hgeo, hmat); hero.quaternion.setFromUnitVectors(down, heroDir); hero.position.copy(heroRoot); hero.castShadow = shadows; broom.add(hero);
  const capTex = new THREE.CanvasTexture(capCanvas); capTex.colorSpace = THREE.SRGBColorSpace; capTex.anisotropy = 8;
  const cap = new THREE.Mesh(new THREE.CircleGeometry(0.0005, 64), new THREE.MeshStandardMaterial({ map: capTex, color: new THREE.Color().setRGB(0.95, 0.78, 0.62, THREE.SRGBColorSpace), roughness: 0.7 }));
  const heroTip = heroRoot.clone().addScaledVector(heroDir, heroLen);
  cap.position.copy(heroTip); cap.lookAt(heroTip.clone().add(heroDir)); broom.add(cap);
  broom.rotation.y = -0.38; broom.updateMatrixWorld(true);

  // the three close-ups (world space). Handle and ferrule: a point on the surface facing the default camera.
  const nrm = new THREE.Vector3(Math.sin(Y0), 0, Math.cos(Y0));
  const PARTS = {
    cerdas: { tip: heroTip.clone().applyMatrix4(broom.matrixWorld), axis: heroDir.clone().transformDirection(broom.matrixWorld) },
    cabo: { tip: new THREE.Vector3(0, 0.70, 0).addScaledVector(nrm, 0.01155), axis: nrm.clone() },
    virola: { tip: new THREE.Vector3(0, HEAD_Y + 0.045, 0).addScaledVector(nrm, 0.0135), axis: nrm.clone() }
  };
  // fat invisible stand-ins for tapping: a 2 cm handle is a few pixels wide on a phone
  const pickers = [];
  const pick = (geo, y, name) => { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial()); m.visible = false; m.position.y = y; m.userData.part = name; broom.add(m); pickers.push(m); };
  pick(new THREE.CylinderGeometry(0.05, 0.05, 1.16, 12), handle.position.y + 0.02, 'cabo');
  pick(new THREE.CylinderGeometry(0.06, 0.06, 0.07, 12), HEAD_Y + 0.05, 'virola');
  pick(new THREE.BoxGeometry(0.40, 0.20, 0.16), 0.08, 'cerdas');
  broom.updateMatrixWorld(true);

  const cam = new THREE.PerspectiveCamera(30, 1, 0.01, 50);
  const center = new THREE.Vector3(0, 0.64, 0), tipNow = PARTS.cerdas.tip.clone(), axisNow = PARTS.cerdas.axis.clone();
  const tmp = new THREE.Vector3(), dirO = new THREE.Vector3(), target = new THREE.Vector3();
  let lastT = 0;
  return {
    scene, cam, linear: true, PARTS, pickers,
    snap(path) { tipNow.copy(PARTS[path].tip); axisNow.copy(PARTS[path].axis); },
    update(z, t, yaw, aspect, still, dpr, minPx, path) {
      // ease between parts (no jump when the visitor picks another one)
      const dt = Math.min(0.1, Math.max(0, t - lastT)); lastT = t; const k = 1 - Math.exp(-dt * 7);
      tipNow.lerp(PARTS[path].tip, k); axisNow.lerp(PARTS[path].axis, k).normalize();
      const W = Math.pow(10, z), minA = Math.min(1, aspect);
      const d = W / (2 * Math.tan((cam.fov * Math.PI) / 360) * minA);
      const s1 = ss(0.25, -1.1, z), s2 = ss(-1.1, -2.55, z);
      const pitch = 0.16 + 0.10 * ss(0.2, -1.2, z);
      dirO.set(Math.sin(yaw) * Math.cos(pitch), Math.sin(pitch), Math.cos(yaw) * Math.cos(pitch));
      tmp.copy(dirO).lerp(axisNow, s2); if (tmp.lengthSq() < 0.04) tmp.y += 0.3; tmp.normalize();
      target.copy(center).lerp(tipNow, s1);
      cam.position.copy(target).addScaledVector(tmp, d);
      cam.near = Math.max(d * 0.02, 1e-6); cam.far = d * 60 + 12; cam.aspect = aspect; cam.updateProjectionMatrix();
      cam.up.set(0, 1, 0); cam.lookAt(target);
      scene.fog.near = d > 0.6 ? d * 0.75 : Math.max(d * 1.6, 0.002); scene.fog.far = d > 0.6 ? d * 2.6 : Math.max(d * 9, 0.02);
    }
  };
}

// ---------- cellulose I-beta, ball-and-stick (Å). Schematic geometry; repeat 10.38 Å per cellobiose.
const ZAX = new THREE.Vector3(0, 0, 1);
const CPK = { C: 0x3d4148, O: 0xd0402f, H: 0xe9eaec };
const RAD = { C: 0.36, O: 0.34, H: 0.21 };
function residue(flip) {
  // ring in the sheet plane (xy), chair pucker in z; C1 at the top, C4 at the bottom
  const R0 = 1.43, s = flip ? -1 : 1, at = [];
  const ang = { C1: 90, C2: 30, C3: -30, C4: -90, C5: -150, O5: 150 };
  const puck = { C1: 0.24, C2: -0.24, C3: 0.24, C4: -0.24, C5: 0.24, O5: -0.24 };
  const P = {};
  for (const k in ang) { const a = (ang[k] * Math.PI) / 180; P[k] = [s * R0 * Math.cos(a), R0 * Math.sin(a), s * puck[k]]; at.push([k[0], P[k], k]); }
  const out = (k, L, dz) => { const p = P[k], n = Math.hypot(p[0], p[1]); return [p[0] + (p[0] / n) * L, p[1] + (p[1] / n) * L * 0.6, p[2] + (dz || 0)]; };
  P.O2 = out('C2', 1.43, 0.1); P.O3 = out('C3', 1.43, -0.1); P.C6 = out('C5', 1.52, 0.2); P.O6 = [P.C6[0] + s * -0.6, P.C6[1] - 1.25, P.C6[2] + 0.35];
  at.push(['O', P.O2, 'O2'], ['O', P.O3, 'O3'], ['C', P.C6, 'C6'], ['O', P.O6, 'O6']);
  P.O1 = [s * 0.42, 2.6, 0.0]; at.push(['O', P.O1, 'O1']);   // glycosidic oxygen to the next residue
  for (const k of ['C1', 'C2', 'C3', 'C4', 'C5']) { const p = P[k]; at.push(['H', [p[0] * 1.05, p[1] * 1.05, p[2] + Math.sign(p[2]) * 1.0], 'H' + k]); }
  at.push(['H', [P.O2[0] + s * 0.55, P.O2[1] + 0.6, P.O2[2]], 'HO2'], ['H', [P.O3[0] + s * 0.6, P.O3[1] - 0.5, P.O3[2]], 'HO3'], ['H', [P.O6[0] - s * 0.8, P.O6[1] - 0.4, P.O6[2]], 'HO6']);
  at.push(['H', [P.C6[0] + s * 0.7, P.C6[1] + 0.6, P.C6[2] + 0.6], 'HC6']);
  const bonds = [['C1', 'C2'], ['C2', 'C3'], ['C3', 'C4'], ['C4', 'C5'], ['C5', 'O5'], ['O5', 'C1'], ['C2', 'O2'], ['C3', 'O3'], ['C5', 'C6'], ['C6', 'O6'], ['C1', 'O1'],
    ['C1', 'HC1'], ['C2', 'HC2'], ['C3', 'HC3'], ['C4', 'HC4'], ['C5', 'HC5'], ['O2', 'HO2'], ['O3', 'HO3'], ['O6', 'HO6'], ['C6', 'HC6']];
  return { at, bonds };
}
export function makeCellulose(env, Q) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x040507); scene.environment = env; scene.environmentIntensity = 0.5;
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(-2, 3, 4); const rim = new THREE.DirectionalLight(0xa8c4ff, 1.6); rim.position.set(3, -1, -3);
  scene.add(key, rim, new THREE.AmbientLight(0x404650, 0.6));
  const group = new THREE.Group(); scene.add(group);
  const atoms = { C: [], O: [], H: [] }, bonds = [], hb = [];
  const NCH = 9, NRES = 14, A = 8.2, REP = 5.19;
  let target = null;
  for (let sheet = 0; sheet < 2; sheet++) for (let c = 0; c < NCH; c++) for (let r = 0; r < NRES; r++) {
    const flip = r % 2 === 1, { at, bonds: bd } = residue(flip);
    const ox = (c - (NCH - 1) / 2) * A + sheet * 4.1, oy = (r - (NRES - 1) / 2) * REP, oz = -sheet * 3.9;
    const P = {};
    for (const [el, p, name] of at) { const v = new THREE.Vector3(p[0] + ox, p[1] + oy, p[2] + oz); P[name] = v; atoms[el].push([v, sheet]); }
    for (const [a, b] of bd) bonds.push([P[a], P[b], sheet]);
    if (r > 0) bonds.push([P.C4, bonds._prevO1, sheet]);
    bonds._prevO1 = P.O1;
    if (sheet === 0 && c === 4 && r === 7) target = P.C1.clone();
    if (sheet === 0 && c < NCH - 1) hb.push([P.O6, new THREE.Vector3(P.O3.x + A, P.O3.y, P.O3.z)]);
  }
  const sph = new THREE.SphereGeometry(1, Q.mobile ? 14 : 24, Q.mobile ? 10 : 16), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), dummy = new THREE.Vector3();
  for (const el of ['C', 'O', 'H']) {
    const mat = Q.mobile ? new THREE.MeshStandardMaterial({ color: CPK[el], roughness: 0.32 }) : new THREE.MeshPhysicalMaterial({ color: CPK[el], roughness: el === 'H' ? 0.35 : 0.3, clearcoat: 0.5, clearcoatRoughness: 0.3 });
    const im = new THREE.InstancedMesh(sph, mat, atoms[el].length); const col = new THREE.Color();
    atoms[el].forEach(([v, sh], i) => { m4.makeScale(RAD[el], RAD[el], RAD[el]).setPosition(v); im.setMatrixAt(i, m4); col.set(CPK[el]); if (sh) col.multiplyScalar(0.45); im.setColorAt(i, col); });
    group.add(im);
  }
  const cyl = new THREE.CylinderGeometry(0.11, 0.11, 1, Q.mobile ? 6 : 10, 1); const bm = new THREE.MeshStandardMaterial({ color: 0x8d939c, roughness: 0.4, metalness: 0.2 });
  const bim = new THREE.InstancedMesh(cyl, bm, bonds.length); const colb = new THREE.Color();
  bonds.forEach(([a, b, sh], i) => { dummy.subVectors(b, a); const L = dummy.length(); q.setFromUnitVectors(up, dummy.normalize()); m4.compose(a.clone().add(b).multiplyScalar(0.5), q, new THREE.Vector3(1, L, 1)); bim.setMatrixAt(i, m4); colb.set(0x8d939c); if (sh) colb.multiplyScalar(0.45); bim.setColorAt(i, colb); });
  group.add(bim);
  // hydrogen bonds: dotted, between chains
  const dots = []; for (const [a, b] of hb) { for (let k = 1; k < 6; k++) dots.push(a.clone().lerp(b, k / 6)); }
  const dim = new THREE.InstancedMesh(new THREE.SphereGeometry(0.07, 8, 6), new THREE.MeshBasicMaterial({ color: 0x7fb6ff }), dots.length);
  dots.forEach((v, i) => { m4.makeTranslation(v.x, v.y, v.z); dim.setMatrixAt(i, m4); }); group.add(dim);
  group.position.copy(target).multiplyScalar(-1);   // target carbon at the origin
  const pivot = new THREE.Group(); pivot.add(group); scene.add(pivot);
  pivot.rotation.z = 0.17;                         // same angle as the microfibrils
  const cam = new THREE.PerspectiveCamera(28, 1, 0.1, 500), look = new THREE.Vector3(), centre = target.clone().multiplyScalar(-1);
  return {
    scene, cam, linear: true,
    update(z, t, yaw, aspect) {
      const W = Math.pow(10, z + 10), minA = Math.min(1, aspect);
      const d = W / (2 * Math.tan((cam.fov * Math.PI) / 360) * minA);
      const s = Math.min(1, Math.max(0, (Math.log10(W) - Math.log10(60)) / (Math.log10(5) - Math.log10(60))));
      const sm = s * s * (3 - 2 * s);
      pivot.rotation.y = (0.35 * Math.sin(t * 0.15) + yaw * 0.3) * (1 - sm) + 0.25 * (1 - sm);
      look.copy(centre).applyAxisAngle(ZAX, 0.17).multiplyScalar(1 - sm);
      cam.position.set(look.x, look.y, d); cam.near = d * 0.05; cam.far = d * 20 + 50; cam.aspect = aspect; cam.updateProjectionMatrix(); cam.lookAt(look);
    }
  };
}

// ---------- electron clouds (pm). Points are drawn where an electron is likely to be found, sampled from
// hydrogen-like orbitals with Slater effective charges. Schematic.
//   'C'  carbon: 1s² plus four sp³ hybrids (the bonds of cellulose).
//   'Fe' iron: [Ar] 3d⁶ 4s², shells 1s, 2sp, 3sp, 3d, 4s (Slater: Z_eff 25.70, 21.85, 14.75, 6.25, 3.75).
function gammaSampler(R) {
  const gauss = () => { const u = R(), v = R(); return Math.sqrt(-2 * Math.log(u + 1e-12)) * Math.cos(6.283 * v); };
  // Marsaglia and Tsang, shape k >= 1
  return k => { const d = k - 1 / 3, c = 1 / Math.sqrt(9 * d); for (;;) { let x, v; do { x = gauss(); v = 1 + c * x; } while (v <= 0); v = v * v * v; const u = R(); if (Math.log(u + 1e-12) < 0.5 * x * x + d - d * v + d * Math.log(v)) return d * v; } };
}
export function makeCloud(kind, Q) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x030407);
  const a0 = 52.918, R = rng(kind === 'Fe' ? 26 : 9), pts = [], cols = [], f = Q.mobile ? 0.34 : 1;
  const dirU = () => { const z = 2 * R() - 1, a = 6.283 * R(), s = Math.sqrt(1 - z * z); return [s * Math.cos(a), s * Math.sin(a), z]; };
  const G = gammaSampler(R);
  let nucD = 0.005;   // nucleus diameter (pm)
  if (kind === 'C') {
    // 1s, Zeff 5.67: r ~ Gamma(3, 1/(2Z))
    for (let i = 0; i < 4200 * f; i++) { const r = G(3) / (2 * 5.67) * a0, d = dirU(); pts.push(d[0] * r, d[1] * r, d[2] * r); cols.push(1.0, 0.92, 0.8); }
    // sp3 hybrids, Zeff 3.14
    const Z = 3.14, T = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]].map(v => v.map(x => x / Math.sqrt(3)));
    const psi = (x, y, z, n) => { const r = Math.hypot(x, y, z), e = Math.exp(-Z * r / 2); const s2 = (2 - Z * r) * e / Math.sqrt(8); const p = (Z * r) * e / Math.sqrt(24) * Math.sqrt(3) * ((x * n[0] + y * n[1] + z * n[2]) / (r + 1e-9)); return (s2 + Math.sqrt(3) * p) / 2; };
    for (const n of T) {
      let max = 0; for (let i = 0; i < 4000; i++) { const x = (R() - 0.5) * 6, y = (R() - 0.5) * 6, z = (R() - 0.5) * 6; max = Math.max(max, psi(x, y, z, n) ** 2); }
      let got = 0; const want = 9000 * f; while (got < want) { const x = (R() - 0.5) * 7, y = (R() - 0.5) * 7, z = (R() - 0.5) * 7; const p = psi(x, y, z, n) ** 2; if (R() * max < p) { pts.push(x * a0, y * a0, z * a0); cols.push(0.55, 0.75, 1.0); got++; } }
    }
  } else {
    nucD = 0.0092;
    // radial density of a Slater orbital: P(r) ~ r^(2n*) exp(-2 Z r / (n* a0))  ->  r ~ Gamma(2n* + 1, n* a0 / (2 Z))
    const SH = [[1, 25.70, 2, 's', [1.0, 0.95, 0.85]], [2, 21.85, 8, 's', [1.0, 0.9, 0.75]], [3, 14.75, 8, 's', [1.0, 0.82, 0.62]],
      [3, 6.25, 6, 'd', [1.0, 0.62, 0.32]], [3.7, 3.75, 2, 's', [0.55, 0.75, 1.0]]];
    // 3d⁶: one orbital with two electrons (d_z²), four with one; filled s and p shells are spherical
    const dAng = (x, y, z) => 2 * 0.0995 * (3 * z * z - 1) ** 2 + 1.194 * (x * x * y * y + x * x * z * z + y * y * z * z) + 0.2984 * (x * x - y * y) ** 2;
    for (const [n, Z, ne, ang, c] of SH) {
      const per = (ang === 'd' ? 2200 : n === 3.7 ? 4200 : 520) * f;
      for (let i = 0; i < ne * per; i++) {
        let d; if (ang === 'd') { do { d = dirU(); } while (R() * 2.0 > dAng(d[0], d[1], d[2])); } else d = dirU();
        const r = G(2 * n + 1) * n / (2 * Z) * a0; pts.push(d[0] * r, d[1] * r, d[2] * r); cols.push(c[0], c[1], c[2]);
      }
    }
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3)); geo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
  const seeds = new Float32Array(pts.length / 3); for (let i = 0; i < seeds.length; i++) seeds[i] = R() * 100; geo.setAttribute('seed', new THREE.BufferAttribute(seeds, 1));
  const mat = new THREE.ShaderMaterial({
    uniforms: { uT: { value: 0 }, uPx: { value: 2 }, uFade: { value: 1 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexColors: true,
    vertexShader: 'attribute float seed; uniform float uT; uniform float uPx; varying vec3 vC; varying float vA; void main(){ vC = color; vA = 0.35 + 0.65 * (0.5 + 0.5 * sin(uT * (1.5 + fract(seed) * 2.5) + seed)); vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mv; gl_PointSize = uPx; }',
    fragmentShader: 'uniform float uFade; varying vec3 vC; varying float vA; void main(){ vec2 d = gl_PointCoord - 0.5; float a = smoothstep(0.5, 0.0, length(d)); gl_FragColor = vec4(vC * a * vA * 0.62 * uFade, 1.0); }'
  });
  const cloud = new THREE.Points(geo, mat); scene.add(cloud);
  // the nucleus: never smaller than a couple of pixels so you know where it is
  const nucMat = new THREE.ShaderMaterial({ uniforms: { uS: { value: 1 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: 'uniform float uS; void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(0.0, 0.0, 0.0, 1.0); gl_PointSize = uS; }',
    fragmentShader: 'void main(){ vec2 d = gl_PointCoord - 0.5; float r = length(d) * 2.0; float a = exp(-r * r * 6.0); gl_FragColor = vec4(vec3(1.0, 0.72, 0.5) * a * 1.4, 1.0); }' });
  const nuc = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0], 3)), nucMat); scene.add(nuc);
  const cam = new THREE.PerspectiveCamera(30, 1, 0.001, 1e5);
  // denser cloud (iron: 26 electrons) -> smaller points so it does not burn out
  const pxK = kind === 'Fe' ? 2.3 : 2.4;
  return {
    scene, cam, linear: true,
    update(z, t, yaw, aspect, still, dpr, hpx) {
      const W = Math.pow(10, z + 12), minA = Math.min(1, aspect), d = W / (2 * Math.tan((cam.fov * Math.PI) / 360) * minA);
      cam.position.set(0, 0, d); cam.near = d * 0.01; cam.far = d + 400; cam.aspect = aspect; cam.updateProjectionMatrix(); cam.lookAt(0, 0, 0);
      cloud.rotation.y = t * 0.05 + yaw * 0.5; cloud.rotation.x = 0.4;
      mat.uniforms.uT.value = t; mat.uniforms.uPx.value = pxK * dpr;
      const pxPerPm = hpx / W;
      nucMat.uniforms.uS.value = Math.max(3 * dpr, Math.min(1500, nucD * pxPerPm * 3));
    }
  };
}

// ---------- nuclei (fm). Nucleons relaxed into a compact cluster (radius 0.84 fm, contact ~1.7 fm).
// Schematic: nucleons are not hard balls. The proton we dive into is the one nearest the camera.
export function makeNucleus(env, Z, N, seed, Q) {
  const A = Z + N, scene = new THREE.Scene(); scene.background = new THREE.Color(0x030306);
  const R = rng(seed), P = [], r0 = 1.2 * Math.cbrt(A);
  for (let i = 0; i < A; i++) P.push(new THREE.Vector3((R() - 0.5) * 2 * r0, (R() - 0.5) * 2 * r0, (R() - 0.5) * 2 * r0));
  const d = new THREE.Vector3();
  for (let it = 0; it < 400; it++) for (let i = 0; i < A; i++) {
    P[i].multiplyScalar(0.985);
    for (let j = 0; j < A; j++) if (i !== j) { d.subVectors(P[i], P[j]); const L = d.length(); if (L < 1.72 && L > 1e-6) P[i].addScaledVector(d, (1.72 - L) * 0.5 / L); }
  }
  let iT = 0; for (let i = 1; i < A; i++) if (P[i].z > P[iT].z) iT = i;
  const off = P[iT].clone(); P.forEach(p => p.sub(off));
  // protons: the target plus Z - 1 others spread through the cluster
  const isP = P.map(() => false); isP[iT] = true;
  const order = P.map((_, i) => i).filter(i => i !== iT).sort((a, b) => rng(seed + a)() - rng(seed + b)());
  for (let k = 0; k < Z - 1; k++) isP[order[k]] = true;
  const geo = new THREE.SphereGeometry(0.84, Q.mobile ? 24 : 40, Q.mobile ? 16 : 28);
  const orb = (c, rim) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uC: { value: new THREE.Color(c) }, uR: { value: new THREE.Color(rim) } },
    vertexShader: 'varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix * instanceMatrix * vec4(position, 1.0); vN = normalize(normalMatrix * mat3(instanceMatrix) * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }',
    fragmentShader: 'uniform vec3 uC; uniform vec3 uR; varying vec3 vN; varying vec3 vV; void main(){ float d = clamp(dot(normalize(vN), normalize(vV)), 0.0, 1.0); float core = pow(d, 2.2); float lit = 0.55 + 0.45 * clamp(dot(normalize(vN), normalize(vec3(-0.4, 0.6, 0.7))), 0.0, 1.0); gl_FragColor = vec4(uC * core * lit * 0.9 + uR * pow(1.0 - d, 3.0) * 0.25, 1.0); }' });
  const groups = [[true, orb(0xff8a5c, 0xffc7a3)], [false, orb(0x7fa6d9, 0xc4dcff)]].map(([p, mat]) => {
    const idx = P.map((_, i) => i).filter(i => isP[i] === p); const im = new THREE.InstancedMesh(geo, mat, idx.length);
    im.frustumCulled = false; scene.add(im); return { im, idx };
  });
  const ph = P.map(() => R() * 10), m4 = new THREE.Matrix4();
  const centre = P.reduce((a, p) => a.add(p), new THREE.Vector3()).multiplyScalar(1 / A);
  const cam = new THREE.PerspectiveCamera(30, 1, 0.01, 1e5), look = new THREE.Vector3();
  const near = P.map((p, i) => [p.length(), i]).filter(x => x[1] !== iT).sort((a, b) => a[0] - b[0]).slice(0, 11);
  const neighbours = near.map(([, i]) => [P[i].x, P[i].y, isP[i] ? 1 : 0]);
  const wide = Math.log10(Math.max(10, 2.6 * r0));   // start centring on the target proton below this field of view
  return {
    scene, cam, linear: true, neighbours,
    update(z, t, yaw, aspect) {
      const W = Math.pow(10, z + 15), minA = Math.min(1, aspect), dd = W / (2 * Math.tan((cam.fov * Math.PI) / 360) * minA);
      const s = Math.min(1, Math.max(0, (Math.log10(W) - wide) / (Math.log10(2.5) - wide))), sm = s * s * (3 - 2 * s);
      for (const { im, idx } of groups) {
        for (let k = 0; k < idx.length; k++) { const i = idx[k], p = P[i], h = ph[i]; m4.makeTranslation(p.x + 0.06 * Math.sin(t * 1.3 + h), p.y + 0.06 * Math.sin(t * 1.1 + h * 2), p.z + 0.06 * Math.sin(t * 0.9 + h * 3)); im.setMatrixAt(k, m4); }
        im.instanceMatrix.needsUpdate = true;
      }
      look.copy(centre).multiplyScalar(1 - sm);
      cam.position.set(look.x, look.y, dd); cam.near = 0.05; cam.far = dd + 60; cam.aspect = aspect; cam.updateProjectionMatrix(); cam.lookAt(look);
    }
  };
}

// ---------- alpha iron (ferrite), body-centred cubic, a = 2.87 Å. Seen first along [001], where the corner and
// centre atoms line up into columns (the same pattern as the lattice image before it), then turning.
export function makeBCC(env, Q) {
  const a = 2.8665, scene = new THREE.Scene(); scene.background = new THREE.Color(0x040507); scene.environment = env; scene.environmentIntensity = 0.7;
  scene.fog = new THREE.Fog(0x040507, 10, 40);
  const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(-2, 3, 4); const rim = new THREE.DirectionalLight(0xa8c4ff, 1.5); rim.position.set(3, -1, -3);
  scene.add(key, rim, new THREE.AmbientLight(0x404650, 0.5));
  const pos = [], NX = 4, NY = 7, NZ = 2;
  for (let i = -NX; i <= NX; i++) for (let j = -NY; j <= NY; j++) for (let k = -NZ; k <= 0; k++) {
    pos.push([i * a, j * a, k * a]);                                         // body centres (target at the origin)
    pos.push([(i + 0.5) * a, (j + 0.5) * a, (k + 0.5) * a]);                 // corners
  }
  const sph = new THREE.SphereGeometry(0.62, Q.mobile ? 14 : 22, Q.mobile ? 10 : 16);
  const mat = new THREE.MeshStandardMaterial({ color: 0x9aa1ab, metalness: 0.55, roughness: 0.32 });
  const im = new THREE.InstancedMesh(sph, mat, pos.length), m4 = new THREE.Matrix4(), col = new THREE.Color();
  pos.forEach((p, i) => { m4.makeTranslation(p[0], p[1], p[2]); im.setMatrixAt(i, m4); const c = Math.abs(p[0]) < 1e-6 && Math.abs(p[1]) < 1e-6 && Math.abs(p[2]) < 1e-6; col.set(c ? 0xd8a878 : 0x9aa1ab); im.setColorAt(i, col); });
  const pivot = new THREE.Group(); pivot.add(im); scene.add(pivot);
  // the unit cell around the target atom
  const h = a / 2, E = [];
  const C = [[-h, -h, -h], [h, -h, -h], [h, h, -h], [-h, h, -h], [-h, -h, h], [h, -h, h], [h, h, h], [-h, h, h]];
  for (const [p, q] of [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]]) E.push(...C[p], ...C[q]);
  const cell = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(E, 3)), new THREE.LineBasicMaterial({ color: 0xf2c12e, transparent: true, opacity: 0.0 }));
  cell.position.z = -h; pivot.add(cell);
  const cam = new THREE.PerspectiveCamera(6, 1, 0.1, 2000);
  return {
    scene, cam, linear: true,
    update(z, t, yaw, aspect) {
      const W = Math.pow(10, z + 10), minA = Math.min(1, aspect);
      const d = W / (2 * Math.tan((cam.fov * Math.PI) / 360) * minA);
      const turn = ss(-8.9, -9.45, z) * (1 - ss(-9.5, -9.8, z));
      pivot.rotation.x = 0.42 * turn; pivot.rotation.y = (0.5 + 0.15 * Math.sin(t * 0.2) + yaw * 0.2) * turn;
      cell.material.opacity = 0.75 * turn;
      cam.position.set(0, 0, d + 0.62); cam.near = Math.max(0.05, d * 0.2); cam.far = d + 60; cam.aspect = aspect; cam.updateProjectionMatrix(); cam.lookAt(0, 0, 0);
      scene.fog.near = d + 2; scene.fog.far = d + 22;
    }
  };
}
