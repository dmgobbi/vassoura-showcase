// Fragment shaders for the microscopic levels of /zoom. Every level draws in physical units of its own
// (µm, nm, Å, fm, am, Planck lengths) from the shared field of view, so the zoom is continuous across levels.
export const VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';

const COMMON = `
precision highp float;
uniform vec2 uRes; uniform float uW; uniform vec2 uC; uniform float uT; uniform float uRot; uniform float uOff;
vec2 hash22(vec2 p){ vec3 p3 = fract(vec3(p.xyx) * vec3(.1031, .1030, .0973)); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.xx + p3.yz) * p3.zy); }
float hash12(vec2 p){ vec3 p3 = fract(vec3(p.xyx) * .1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float hash13(vec3 p3){ p3 = fract(p3 * .1031); p3 += dot(p3, p3.zyx + 31.32); return fract((p3.x + p3.y) * p3.z); }
float vnoise(vec2 p){ vec2 i = floor(p), f = fract(p); vec2 u = f*f*(3.0-2.0*f);
  return mix(mix(hash12(i), hash12(i+vec2(1,0)), u.x), mix(hash12(i+vec2(0,1)), hash12(i+vec2(1,1)), u.x), u.y); }
float vnoise3(vec3 p){ vec3 i = floor(p), f = fract(p); vec3 u = f*f*(3.0-2.0*f);
  float a = mix(mix(hash13(i), hash13(i+vec3(1,0,0)), u.x), mix(hash13(i+vec3(0,1,0)), hash13(i+vec3(1,1,0)), u.x), u.y);
  float b = mix(mix(hash13(i+vec3(0,0,1)), hash13(i+vec3(1,0,1)), u.x), mix(hash13(i+vec3(0,1,1)), hash13(i+vec3(1,1,1)), u.x), u.y);
  return mix(a, b, u.z); }
float fbm(vec2 p){ float s = 0.0, a = 0.5; for (int i = 0; i < 5; i++){ s += a * vnoise(p); p = p * 2.03 + 17.1; a *= 0.5; } return s; }
float fbm3(vec3 p){ float s = 0.0, a = 0.5; for (int i = 0; i < 4; i++){ s += a * vnoise3(p); p = p * 2.01 + 11.3; a *= 0.5; } return s; }
mat2 rot(float a){ float c = cos(a), s = sin(a); return mat2(c, -s, s, c); }
// screen pixel -> local physical units (uW = field of view across the shorter side)
vec2 world(){ vec2 q = (gl_FragCoord.xy - 0.5 * uRes) / min(uRes.x, uRes.y) - vec2(0.0, uOff); return uC + rot(uRot) * q * uW; }
vec2 scr(){ return (gl_FragCoord.xy - 0.5 * uRes) / min(uRes.x, uRes.y) - vec2(0.0, uOff); }
float pix(){ return uW / min(uRes.x, uRes.y); }
`;

// Voronoi with distance to the cell edge (Inigo Quilez). Ported to JS in zoom.js to pick the zoom target.
const VORO = `
vec3 voro(vec2 x, float jit){
  vec2 n = floor(x), f = fract(x); vec2 mg, mr; float md = 8.0;
  for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++){
    vec2 g = vec2(float(i), float(j)); vec2 o = 0.5 + jit * (hash22(n + g) - 0.5); vec2 r = g + o - f; float d = dot(r, r);
    if (d < md){ md = d; mr = r; mg = g; } }
  md = 8.0;
  for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++){
    vec2 g = mg + vec2(float(i), float(j)); vec2 o = 0.5 + jit * (hash22(n + g) - 0.5); vec2 r = g + o - f;
    if (dot(mr - r, mr - r) > 0.00001) md = min(md, dot(0.5 * (mr + r), normalize(r - mr))); }
  return vec3(md, hash12(n + mg), length(mr));
}`;

// Cross-section of a piassava bristle (µm): fibre caps around vessels in softer ground tissue, then the layered wall.
export const TISSUE = COMMON + VORO + `
uniform float uCut; // 1 = draw the round bristle outline (cap texture), 0 = same
float wallBands(float e, float tw, float px, out float lay){
  // e: distance from the middle lamella (µm). Layers: ML, P, S1, S2, S3, then lumen.
  lay = 0.0;
  if (e < 0.12) lay = 0.0; else if (e < 0.22) lay = 1.0; else if (e < 0.5) lay = 2.0; else if (e < tw - 0.12) lay = 3.0; else if (e < tw) lay = 4.0; else lay = 5.0;
  return lay;
}
void main(){
  vec2 p = world(); float px = pix(); float r = length(p);
  vec3 bg = vec3(0.012, 0.014, 0.018);
  if (r > 505.0){ gl_FragColor = vec4(bg + 0.01 * hash12(gl_FragCoord.xy + uT), 1.0); return; }
  // fibre bundles: coarse field; plus one bundle forced at the origin (where the zoom goes)
  vec3 cb = voro(p / 95.0 + 31.0, 0.9);
  float bundleD = cb.z * 95.0 + 6.0 * (fbm(p * 0.05) - 0.5); float fib = smoothstep(42.0, 38.0, bundleD);
  fib = max(fib, smoothstep(48.0, 44.0, length(p - vec2(4.0, -2.0))));
  fib = max(fib, smoothstep(440.0, 452.0, r));           // ring of fibres under the epidermis
  bool vessel = cb.z * 95.0 < 9.0 && length(p) > 60.0;   // a vessel at the middle of most bundles
  float h; float lum; float lay = 5.0;
  if (fib > 0.5){
    vec3 v = voro(p / 11.0, 0.85); float e = v.x * 11.0; float tw = 3.7 + 0.8 * v.y;
    wallBands(e, tw, px, lay);
    h = 1.0 - smoothstep(tw - 0.2, tw + 0.25, e);
    lum = mix(0.04 + 0.06 * smoothstep(tw + 3.0, tw, e), 0.62, h);
    float ml = 1.0 - smoothstep(0.0, 0.16, e); lum -= 0.16 * ml;                     // middle lamella: darker seam
    float vis = clamp(1.4 - px * 14.0, 0.0, 1.0);                                   // layers appear as you zoom in
    lum += vis * (lay == 1.0 ? 0.08 : lay == 2.0 ? -0.05 : lay == 4.0 ? 0.07 : 0.0);
    float lam = sin(e * 6.2831 / 0.07) * 0.5 + 0.5; float lamV = clamp(1.0 - fwidth(e / 0.07) * 1.6, 0.0, 1.0);
    lum += (lay == 3.0 || lay == 2.0 ? 0.06 : 0.0) * lam * lamV;
  } else {
    vec3 v = voro(p / 24.0 + 7.0, 0.9); float e = v.x * 24.0;
    h = 1.0 - smoothstep(0.7, 1.4, e);
    lum = mix(0.05 + 0.07 * smoothstep(7.0, 1.5, e), 0.44, h) + 0.04 * (v.y - 0.5);
  }
  if (vessel){ float d = cb.z * 95.0; lum = mix(lum, 0.05, smoothstep(8.2, 7.4, d)); lum += 0.25 * (smoothstep(7.3, 8.0, d) - smoothstep(8.0, 9.0, d)); }
  // SEM-style relief: slopes glow, light from the upper left
  vec2 g = vec2(dFdx(lum), dFdy(lum)) / max(px, 1e-6);
  lum += clamp(length(g) * px * 2.5, 0.0, 0.35) + clamp(dot(g, vec2(-0.7, 0.7)) * px * 1.2, -0.12, 0.12);
  lum *= 1.0 - 0.25 * smoothstep(380.0, 505.0, r);
  lum += 0.30 * smoothstep(496.0, 501.0, r) * smoothstep(505.0, 501.0, r);           // cuticle rim
  lum += 0.045 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);                  // detector noise
  vec3 col = mix(bg, vec3(0.93, 0.89, 0.82), clamp(lum, 0.0, 1.0));
  gl_FragColor = vec4(col, 1.0);
}`;

// The handle (µm): eucalyptus wood on its tangential face, under the varnish. From far, varnished grain; closer,
// long fibres (about 21 µm wide, walls ~3.7 µm, ~1.1 mm long), a vessel (~125 µm, elements ~450 µm long, pitted
// walls) and uniseriate rays (one cell wide, ~260 µm tall). After the E. grandis anatomy papers cited on the page.
// The origin sits inside the wall of one fibre, where the zoom goes on into the microfibrils.
export const WOOD = COMMON + `
void main(){
  vec2 p = world(); float px = pix(); vec2 s = scr();
  // gentle waviness of the grain, zero at the origin
  float wv = 5.0 * (vnoise(p * vec2(0.006, 0.0018) + 3.0) - vnoise(vec2(3.0)));
  vec2 q = vec2(p.x + wv, p.y);
  // ---- fibres
  float wf = 21.0; float ci = floor((q.x + 2.0) / wf); float xf = q.x + 2.0 - ci * wf;
  float L = 1100.0; float off = ci == 0.0 ? 0.5 * L : hash12(vec2(ci, 1.0)) * L;
  float yj = q.y + off; float fj = floor(yj / L); float yf = yj - fj * L;
  float taper = smoothstep(0.0, 120.0, yf) * smoothstep(L, L - 120.0, yf);
  float hw = 0.5 * wf * mix(0.2, 1.0, taper);
  float e = hw - abs(xf - 0.5 * wf);
  float tw = 3.5 + 0.5 * hash12(vec2(ci, fj + 7.0));
  float lum; float bw = max(0.18, px * 1.2);
  if (e < bw) lum = 0.40 - 0.12 * smoothstep(bw, 0.0, abs(e));                 // middle lamella between fibres
  else if (e < tw) {
    lum = 0.66 + 0.05 * (hash12(vec2(ci, fj)) - 0.5);
    // S2 layer face: microfibrils ~10 degrees from the cell axis, visible only up close
    vec2 r = rot(0.17) * p; float lam = 0.5 + 0.5 * sin(r.x * 6.2831 / 0.06); float lv = clamp(1.0 - fwidth(r.x / 0.06) * 1.5, 0.0, 1.0);
    lum += 0.05 * lam * lv + 0.03 * (fbm(r * vec2(0.6, 0.08)) - 0.5) * clamp(1.0 - px * 2.0, 0.0, 1.0);
    // simple pits: small slits in the wall
    vec2 pc = vec2(ci, floor(q.y / 26.0)); float hp = hash12(pc + 5.0);
    vec2 pp = vec2(xf - 0.5 * wf + sign(hp - 0.5) * (hw - tw * 0.5), q.y - (pc.y + 0.5) * 26.0);
    float pit = step(0.55, hp) * smoothstep(1.0, 0.6, length(pp / vec2(0.7, 2.0))) * step(30.0, length(p)) * smoothstep(1.2, 0.5, px);
    lum -= 0.32 * pit;
  } else lum = 0.07 + 0.08 * smoothstep(tw + 4.0, tw, e);                      // lumen, empty
  // ---- rays: spindles of small cells, one cell wide
  vec2 rc = floor(q / vec2(80.0, 320.0)); vec2 rh = hash22(rc + 11.0);
  vec2 ro = (rc + vec2(0.5, 0.5) + vec2(0.3, 0.25) * (rh - 0.5)) * vec2(80.0, 320.0);
  float H = 90.0 + 60.0 * rh.y; vec2 rd = q - ro; float rw = 9.0 * sqrt(max(0.0, 1.0 - (rd.y * rd.y) / (H * H)));
  if (rh.x > 0.25 && length(ro) > 70.0 && abs(rd.x) < rw + bw){
    float cy = fract(rd.y / 12.0 + rh.x * 3.0); float wall = 1.0 - smoothstep(0.0, 0.09, cy) * smoothstep(1.0, 0.91, cy);
    wall *= smoothstep(2.6, 1.0, px);                                            // cell walls only once resolved
    float edge = smoothstep(rw - 1.4, rw + bw, abs(rd.x));
    lum = mix(0.52 + 0.06 * rh.y - 0.14 * wall, 0.36, edge);
  }
  // ---- a vessel every ~400 µm across (never at the origin)
  float vi = floor((q.x + 135.0) / 460.0); vec2 vh = hash22(vec2(vi, 3.0));
  float vx = vi * 460.0 + 100.0 + 90.0 * (vh.x - 0.5) * step(0.5, abs(vi)); float VR = 58.0 + 12.0 * vh.y;
  float dv = abs(q.x - vx);
  if (dv < VR){
    float ve = VR - dv;
    float ly = fract((q.y + vh.x * 900.0) / 450.0) * 450.0;
    vec2 g = vec2(q.x * 0.866 + q.y * 0.5, q.y) / 7.0;                         // intervessel pits, alternate
    vec2 gi = floor(g + 0.5); float pd = length((g - gi) * 7.0);
    float pits = smoothstep(2.4, 1.6, pd) * smoothstep(0.6, 1.2, pd) * smoothstep(1.6, 0.7, px);
    lum = 0.42 + 0.16 * pits - 0.10 * smoothstep(VR * 0.6, VR, dv) + 0.28 * smoothstep(3.0, 0.0, ve);
    lum -= 0.18 * smoothstep(4.0, 0.0, min(ly, 450.0 - ly));                     // end of one element
  }
  // SEM-style relief, like the bristle section
  vec2 gg = vec2(dFdx(lum), dFdy(lum)) / max(px, 1e-6);
  lum += clamp(length(gg) * px * 2.0, 0.0, 0.3) + clamp(dot(gg, vec2(-0.7, 0.7)) * px, -0.1, 0.1);
  lum += 0.04 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);
  float micro = smoothstep(7.0, 2.0, px);                                        // cells resolve below ~7 µm/pixel
  lum = mix(0.46, lum, micro);
  vec3 sem = mix(vec3(0.012, 0.014, 0.018), vec3(0.93, 0.89, 0.82), clamp(lum, 0.0, 1.0));
  // ---- from far: varnished wood, like the handle (growth bands across, fibre streaks, vessel dashes)
  float band = pow(0.5 + 0.5 * sin(6.2831 * q.x / 8000.0 + 1.6 * fbm(vec2(q.x / 3000.0, 0.0))), 3.2);
  float streak = vnoise(vec2(q.x / 40.0, q.y / 1500.0)) - 0.5;
  float dash = smoothstep(0.0, 1.0, (VR - dv) / VR) * smoothstep(5.0, 15.0, px);
  float t = clamp(0.16 + 0.42 * band + 0.35 * streak + 0.30 * dash, 0.0, 1.0);
  vec3 wood = mix(vec3(0.62, 0.40, 0.22), vec3(0.33, 0.18, 0.08), t);
  wood *= 0.92 + 0.18 * lum * micro;
  wood += vec3(1.0, 0.92, 0.8) * 0.10 * exp(-pow((s.x + 0.22) * 4.0, 2.0));        // varnish highlight
  float far = smoothstep(2.6, 10.0, px);
  gl_FragColor = vec4(mix(sem, wood, far), 1.0);
}`;

// The ferrule (µm): thin low-carbon steel sheet. From far, rolled and brushed metal with scratches. Closer, as if
// polished and etched for the microscope: ferrite grains (tens of µm) with dark boundaries. Inside one grain, a
// TEM-like view of dislocations; then a high-resolution image of the body-centred cubic lattice seen along [001]:
// columns of atoms on a square grid 0.203 nm apart (a / sqrt 2, a = 0.2866 nm). Schematic.
export const METAL = COMMON + VORO + `
uniform vec2 uG;   // a point deep inside one grain (µm): the lattice and the zoom are centred on it
void main(){
  vec2 p = world(); float px = pix(); vec2 s = scr();
  // ---- far: rolled sheet, brushed along x, a few scratches
  float br = vnoise(vec2(p.x / 900.0, p.y / 5.0)) * 0.6 + vnoise(vec2(p.x / 300.0, p.y / 1.6)) * 0.4;
  float sc = 0.0;
  for (int i = 0; i < 7; i++){
    vec2 h = hash22(vec2(float(i), 4.0)); vec2 c = (h - 0.5) * 3000.0; float a = (h.y - 0.5) * 0.9 + (h.x > 0.5 ? 0.0 : 1.4);
    vec2 n = vec2(-sin(a), cos(a)); vec2 dd = p - c; float along = dot(dd, vec2(n.y, -n.x));
    float wdt = max(2.0 + 5.0 * h.x, px * 1.2);
    sc += smoothstep(wdt, 0.0, abs(dot(dd, n))) * smoothstep(1400.0, 600.0, abs(along));
  }
  float sheen = 0.55 + 0.28 * smoothstep(-0.7, 0.5, s.y + 0.15 * s.x) + 0.10 * exp(-pow((s.x - 0.25) * 3.5, 2.0));
  vec3 steel = vec3(0.60, 0.63, 0.67) * (sheen + 0.10 * (br - 0.5)) - 0.12 * min(sc, 1.0) + 0.06 * min(sc, 1.0) * smoothstep(-0.2, 0.6, s.y);
  // ---- etched: ferrite grains
  vec3 G = voro(p / 20.0, 0.9); float ge = G.x * 20.0;
  float bw = max(0.35, px * 1.3);
  float tone = 0.74 + 0.16 * (G.y - 0.5);
  float lum = mix(0.16, tone, smoothstep(bw * 0.5, bw, ge));
  lum += 0.03 * (fbm(p * 0.4) - 0.5);
  // ---- TEM: bend contours and tangled dislocations, none right at the target
  float tem = 0.58 + 0.10 * (fbm(p * 0.35) - 0.5) - 0.18 * smoothstep(0.05, 0.0, abs(fbm(p * 0.25 + 9.0) - 0.5));
  float dn = vnoise(p * 1.6 + 2.0) * 0.65 + vnoise(p * 4.1) * 0.35;
  float lw = max(0.012, px * 1.5);
  float dl = smoothstep(lw * 1.6, 0.0, abs(dn - 0.5) / max(length(vec2(dFdx(dn), dFdy(dn))) / max(px, 1e-6), 1e-4));
  float keep = smoothstep(0.25, 0.9, length(p - uG));
  tem -= 0.42 * dl * keep;
  float temV = smoothstep(0.05, 0.012, px);                                       // field below ~30 µm
  lum = mix(lum, tem, temV);
  // ---- lattice image: atom columns (bright) on a square grid, origin on a column
  vec2 dn2 = (p - uG) * 1000.0;                                                  // nm
  vec2 v = vec2(dn2.x + dn2.y, dn2.x - dn2.y) / 0.2866;
  vec2 f = fract(v + 0.5) - 0.5; float r = length(f) * 0.2866 / 1.41421;
  float sig = max(0.032, px * 1000.0 * 0.8);
  float col = exp(-r * r / (2.0 * sig * sig));
  float latt = 0.16 + 0.72 * col + 0.04 * (vnoise(dn2 * 3.0) - 0.5);
  float latV = smoothstep(0.00012, 0.00004, px);                                  // columns resolve below ~0.1 nm/pixel
  float avg = mix(lum, 0.42, smoothstep(0.0008, 0.00012, px) * (1.0 - latV));   // in between: an even grey
  lum = mix(avg, latt, latV);
  lum += 0.035 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);
  vec3 micro = mix(vec3(0.012, 0.014, 0.018), vec3(0.86, 0.88, 0.90), clamp(lum, 0.0, 1.0));
  float etch = smoothstep(4.0, 1.0, px);                                          // grains appear below ~4 µm/pixel
  gl_FragColor = vec4(mix(steel, micro, etch), 1.0);
}`;

// Microfibrils in the S2 layer (nm), side view: ~3 nm fibrils at ~10° from the cell axis, in bundles, in a matrix.
export const FIBRIL = COMMON + `
void main(){
  vec2 p = world(); float px = pix();
  vec2 q = rot(0.17) * p;
  float pitch = 3.7; float bw = 4.0 * pitch + 6.0;                 // bundle = 4 fibrils + matrix gap
  float bi = floor((q.x + 2.0) / bw);
  float wav = 0.8 * sin(q.y * 0.031 + bi * 1.7) + 0.4 * sin(q.y * 0.083 + bi);
  float x = q.x + 2.0 + wav - bi * bw;
  float nF = 3.0 + floor(hash12(vec2(bi, 3.0)) * 2.99);          // 3 to 5 fibrils per bundle
  float fi = floor(x / pitch); float u = (x - (fi + 0.5) * pitch) / 1.55;
  float inF = step(fi, nF - 1.0) * step(0.0, fi) * step(abs(u), 1.0);
  float hgt = sqrt(max(0.0, 1.0 - u * u));
  // matrix: hemicellulose + lignin, amorphous
  float m = fbm(q * 0.35 + vec2(0.0, uT * 0.02)) * 0.9 + 0.1 * fbm(q * 2.2);
  float lum = 0.16 + 0.14 * m;
  if (inF > 0.5){
    float shade = 0.35 + 0.55 * clamp(dot(normalize(vec3(-u, 0.0, hgt)), normalize(vec3(-0.5, 0.2, 0.85))), 0.0, 1.0);
    float chains = 0.5 + 0.5 * cos(u * 3.14159 * 2.8);           // chains inside the fibril, ~0.5 nm apart
    float cv = clamp(1.2 - px * 4.0, 0.0, 1.0);
    float rep = 0.5 + 0.5 * cos(q.y * 6.2831 / 1.04);             // cellobiose repeat, 1.04 nm
    lum = 0.30 + 0.55 * shade * (1.0 - 0.25 * cv * chains) * (1.0 - 0.08 * cv * rep);
    lum = mix(0.16 + 0.14 * m, lum, smoothstep(1.0, 0.85, abs(u)));
  }
  lum += 0.04 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);
  float far = smoothstep(2.0, 14.0, px * 12.0);                      // seen from far: averaged streaks
  lum = mix(lum, 0.32 + 0.10 * sin(q.x * 0.28) + 0.06 * m, far * 0.6);
  vec3 bg = vec3(0.012, 0.014, 0.018);
  gl_FragColor = vec4(mix(bg, vec3(0.93, 0.89, 0.82), clamp(lum, 0.0, 1.0)), 1.0);
}`;

// Inside a proton (fm): three valence quarks joined by a Y-shaped gluon flux tube, a lumpy gluon field and
// short-lived quark-antiquark pairs. Schematic, after lattice QCD visualisations (D. Leinweber, Adelaide).
export const PROTON = COMMON + `
uniform vec2 uQ[3]; uniform vec3 uN[11];   // quark positions (fm); neighbour nucleons (x, y, isProton)
vec3 qc(int i){ return i == 0 ? vec3(1.0, 0.36, 0.3) : i == 1 ? vec3(0.35, 1.0, 0.5) : vec3(0.38, 0.55, 1.0); }
float seg(vec2 p, vec2 a, vec2 b){ vec2 pa = p - a, ba = b - a; float h = clamp(dot(pa, ba) / dot(ba, ba), 0.0, 1.0); return length(pa - ba * h); }
void main(){
  vec2 p = world(); float px = pix(); float r = length(p);
  vec3 col = vec3(0.006, 0.006, 0.012);
  // neighbours in the nucleus (faint)
  for (int i = 0; i < 11; i++){ float d = length(p - uN[i].xy); col += (uN[i].z > 0.5 ? vec3(0.9, 0.45, 0.3) : vec3(0.45, 0.55, 0.75)) * 0.10 * exp(-d * d / 0.45); }
  float dens = exp(-r * r / 0.42);                                        // charge radius 0.84 fm
  float field = fbm3(vec3(p * 5.5, uT * 0.35)); float deep = smoothstep(0.12, 0.5, uW); float lump = smoothstep(0.52, 0.72, field) * deep; float edge = (smoothstep(0.50, 0.53, field) - smoothstep(0.53, 0.58, field)) * deep * 0.5;
  col += (vec3(0.95, 0.5, 0.2) * lump * 0.42 + vec3(1.0, 0.8, 0.5) * edge * 0.35) * dens + vec3(0.32, 0.14, 0.42) * dens * 0.14 * (0.3 + 0.7 * deep);
  col += vec3(0.6, 0.5, 0.9) * 0.08 * smoothstep(0.03, 0.0, abs(r - 0.84)) ;
  vec2 J = (uQ[0] + uQ[1] + uQ[2]) / 3.0;
  for (int i = 0; i < 3; i++){
    float d = seg(p, uQ[i], J); float flow = 0.6 + 0.4 * sin(length(p - J) * 26.0 - uT * 6.0 + float(i) * 2.0);
    float tw2 = max(min(0.0012, uW * uW * 0.004), px * px * 9.0); col += mix(qc(i), vec3(1.0, 0.85, 0.6), 0.45) * (exp(-d * d / tw2) * 0.9 + exp(-d * d / min(0.012, uW * uW * 0.03)) * 0.18) * flow;
    float dq = length(p - uQ[i]); float core = exp(-dq * dq / max(0.0009, px * px * 6.0));
    float hs = min(0.012, uW * uW * 0.02); col += qc(i) * (core * 1.6 + exp(-dq * dq / hs) * 0.45);
  }
  // sea quarks: pairs that pop in and out
  vec2 g = p / 0.16; vec2 id = floor(g); float hh = hash12(id); float life = fract(uT * (0.25 + 0.5 * hh) + hh * 7.0);
  if (hh > 0.62 && dens > 0.05){
    vec2 c = (id + 0.3 + 0.4 * hash22(id + 3.0)) * 0.16; vec2 o = vec2(0.018 + 0.03 * life, 0.0) * rot(hh * 6.28);
    float a = sin(life * 3.14159) * dens; float s2 = max(0.00012, px * px * 3.0);
    col += vec3(0.85, 0.9, 1.0) * a * 0.7 * (exp(-dot(p - c - o, p - c - o) / s2) + exp(-dot(p - c + o, p - c + o) / s2));
  }
  col += 0.012 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);
  gl_FragColor = vec4(col, 1.0);
}`;

// Below the proton: a point-like quark, then the unmeasured "desert", then quantum foam at the Planck length.
// Endless zoom: octaves are tied to absolute powers of two of the field of view, so detail keeps arriving.
export const VACUUM = COMMON + `
uniform float uL;      // log2(field of view in Planck lengths)
uniform float uQuark;  // 1 near the quark, 0 in the desert
uniform float uFoam;   // 0 -> 1 near the Planck length
uniform vec3 uQc;
void main(){
  vec2 q = scr();
  float fl = floor(uL), fr = uL - fl;
  float acc = 0.0, stars = 0.0, foam = 0.0, wsum = 0.0;
  for (int i = 0; i < 8; i++){
    float e = float(i) + fr;                      // cells across the screen = 2^e
    float k = fl - float(i);                      // absolute octave: seeds stay put while you zoom
    float w = smoothstep(0.0, 1.6, e) * smoothstep(8.0, 6.0, e);
    vec2 sp = q * exp2(e) + vec2(hash12(vec2(k, 1.7)), hash12(vec2(k, 9.1))) * 97.0;
    acc += w * vnoise3(vec3(sp, uT * (0.4 + 0.08 * float(i)) + k)); wsum += w;
    // twinkles: one candidate per cell
    vec2 id = floor(sp); vec2 f = fract(sp) - 0.5 - 0.35 * (hash22(id + k) - 0.5);
    float on = step(0.93, hash12(id + k * 3.1)); float tw = 0.5 + 0.5 * sin(uT * 3.0 + hash12(id) * 40.0);
    float ds = length(f) / exp2(e); stars += w * on * tw * smoothstep(0.0022 + 0.0016 * (8.0 - e) / 8.0, 0.0, ds);
    // foam: cellular bubbles
    vec2 fs = sp * 1.5; vec2 fi = floor(fs); float md = 9.0, md2 = 9.0;
    for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++){
      vec2 gg = vec2(float(x), float(y)); vec2 o = 0.5 + 0.45 * sin(uT * 0.9 + 6.28 * hash22(fi + gg + k));
      float d = length(gg + o - fract(fs)); if (d < md){ md2 = md; md = d; } else if (d < md2) md2 = d; }
    foam += w * smoothstep(0.12, 0.0, md2 - md);
  }
  acc /= max(wsum, 1e-3); foam /= max(wsum, 1e-3);
  float r = length(q);
  vec3 col = vec3(0.004, 0.005, 0.012);
  // quark: point-like at the centre, dressed by a fluctuating field
  float pt = exp(-r * r * 9000.0);
  col += uQuark * (uQc * (pt * 2.2 + exp(-r * r * 40.0) * 0.18) + mix(uQc, vec3(0.9, 0.7, 1.0), 0.5) * (pow(acc, 3.0) * 0.5 + smoothstep(0.62, 0.66, acc) * 0.25) + vec3(0.8, 0.85, 1.0) * stars * 0.35);
  // desert: faint vacuum fluctuations and points of light streaming outward
  col += (1.0 - uFoam) * (vec3(0.35, 0.45, 0.7) * pow(acc, 4.0) * 0.22 + vec3(0.8, 0.85, 1.0) * stars * 0.55) * (1.0 - 0.6 * uQuark);
  // foam
  vec3 fc = mix(vec3(0.15, 0.35, 0.95), vec3(0.75, 0.45, 1.0), acc);
  col += uFoam * (fc * foam * 0.85 + vec3(0.06, 0.08, 0.2) * acc);
  col += 0.01 * (hash12(gl_FragCoord.xy + floor(uT * 24.0)) - 0.5);
  gl_FragColor = vec4(col, 1.0);
}`;

// Final pass: crossfade two layers, tone-map 3D layers, vignette and grain.
export const COMPOSITE = `
precision highp float;
uniform sampler2D tA; uniform sampler2D tB; uniform float wA; uniform float wB; uniform float linA; uniform float linB;
uniform vec2 uRes; uniform float uT; uniform float uExp;
varying vec2 vUv;
vec3 aces(vec3 x){ return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0); }
vec3 toSRGB(vec3 c){ return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
vec3 grab(sampler2D t, float lin){ vec3 c = texture2D(t, vUv).rgb; return lin > 0.5 ? toSRGB(aces(c * uExp)) : c; }
void main(){
  vec3 c = grab(tA, linA) * wA;
  if (wB > 0.001) c += grab(tB, linB) * wB;
  vec2 q = vUv - 0.5; q.x *= uRes.x / uRes.y;
  c *= 1.0 - 0.32 * smoothstep(0.35, 1.05, length(q));
  c += (fract(sin(dot(gl_FragCoord.xy + uT, vec2(12.9898, 78.233))) * 43758.5453) - 0.5) / 255.0 * 2.0;
  gl_FragColor = vec4(c, 1.0);
}`;
