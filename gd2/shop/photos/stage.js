// Room, light, camera and the amateur's phone. A photo is the mean of many renders with a jittered lens, window and sky,
// which gives soft shadows, contact shading, depth of field and hand shake from plain rasterisation.
import { THREE, V, mat, envState, pixelTexture, fbm, noise, hexRgb, mix, clamp, box, cyl, mesh, cached, canvas, texture, cloth, group, put, rgbHex, darker, lighter } from './util.js';

const rgb = (hex, k) => { const c = hexRgb(hex); return [c[0] * k, c[1] * k, c[2] * k]; };

// ---------- surfaces ----------
const planks = (key, hex, width, gap = 0.75) => pixelTexture(`planks/${key}`, 1024, 120, 2.2, (u, v) => {
  const n = 120 / width, row = Math.floor(v * n), shift = noise(row * 7.3, 1.5, 4), cu = (u + shift) * 1.5, col = Math.floor(cu), id = noise(row * 3.7 + 0.5, (((col % 3) + 3) % 3) * 5.1 + 0.5, 11);
  const fv = (v * n) % 1, fu = cu - col, seam = Math.min(fv, 1 - fv) * width < 0.12 || Math.min(fu, 1 - fu) * 80 < 0.12;
  const wave = fbm(u * 4 + row * 3, v * 30, 20 + row, 3, 1 << 16), grain = fbm(u * 10 + row * 5, v * 420, 60 + row, 3, 1 << 16);
  const ringy = Math.abs(Math.sin((v * n * 2.2 + wave * 4 + id * 9) * Math.PI));
  const k = (0.72 + 0.34 * id) * (0.84 + 0.16 * ringy) * (0.8 + 0.34 * grain) * (seam ? 1 - gap : 1);
  const c = rgb(hex, k); return [c[0], c[1] * (0.97 + 0.04 * id), c[2] * (0.9 + 0.12 * id), seam ? -1.5 : grain * 0.5];
});
const SURFACES = {
  oak: () => ({ ...planks('oak', '#d3a878', 12), roughness: 0.42, env: 0.5 }),
  walnut: () => ({ ...planks('walnut', '#8f6040', 10), roughness: 0.38, env: 0.5 }),
  greywood: () => ({ ...planks('grey', '#b3a798', 15), roughness: 0.5, env: 0.4 }),
  deck: () => ({ ...planks('deck', '#a07f62', 14, 0.9), roughness: 0.8, env: 0.2 }),
  table: () => ({ ...planks('table', '#b98452', 30, 0.35), roughness: 0.4, env: 0.5 }),
  granite: () => ({ ...pixelTexture('granite', 1024, 60, 0.15, (u, v) => { const a = fbm(u * 60, v * 60, 3, 3, 60), b = noise(u * 300, v * 300, 9, 300), c = fbm(u * 8, v * 8, 5, 3, 8); const k = 90 + 90 * a + 50 * c + (b > 0.8 ? 60 : b < 0.18 ? -60 : 0); return [k * 1.02, k * 0.97, k * 0.9, 0]; }), roughness: 0.18, env: 0.8 }),
  quartz: () => ({ ...pixelTexture('quartz', 1024, 90, 0.1, (u, v) => { const w = Math.abs(fbm(u * 5, v * 5, 13, 5, 5) - 0.5), k = 232 - 70 * Math.max(0, 1 - w * 28) - 14 * fbm(u * 40, v * 40, 3, 2, 40); return [k, k * 0.985, k * 0.96, 0]; }), roughness: 0.2, env: 0.7 }),
  laminate: () => ({ ...pixelTexture('laminate', 768, 40, 0.2, (u, v) => { const b = noise(u * 220, v * 220, 9, 220), k = 196 + 22 * fbm(u * 30, v * 30, 3, 2, 30) - (b > 0.82 ? 45 : 0); return [k, k * 0.94, k * 0.84, 0]; }), roughness: 0.35, env: 0.5 }),
  carpet: () => ({ ...pixelTexture('carpet', 1024, 60, 5, (u, v) => { const a = fbm(u * 170, v * 170, 3, 2, 170), b = fbm(u * 9, v * 9, 7, 3, 9), k = 120 + 80 * a + 40 * b; return [k, k * 0.94, k * 0.85, a]; }), roughness: 1, env: 0.1 }),
  concrete: () => ({ ...pixelTexture('concrete', 1024, 150, 2, (u, v) => { const a = fbm(u * 200, v * 200, 3, 3, 200), b = fbm(u * 6, v * 6, 7, 4, 6), s = noise(u * 500, v * 500, 9, 500), k = 118 + 45 * a + 60 * (b - 0.3) - (s > 0.86 ? 34 : 0); return [k, k * 0.98, k * 0.94, a]; }), roughness: 0.95, env: 0.15 }),
  tiles: () => ({ ...pixelTexture('tiles', 1024, 90, 1.4, (u, v) => { const fu = (u * 3) % 1, fv = (v * 3) % 1, e = Math.min(fu, 1 - fu, fv, 1 - fv) * 30 < 0.35, a = fbm(u * 12, v * 12, 3, 4, 12), k = e ? 150 : 205 + 34 * (a - 0.5); return [k, k * 0.97, k * 0.91, e ? 0 : 2]; }), roughness: 0.28, env: 0.6 }),
  card: () => ({ ...pixelTexture('card', 768, 60, 0.7, (u, v) => { const a = fbm(u * 200, v * 14, 3, 3, 200, 14), k = 0.86 + 0.2 * a; return [190 * k, 150 * k, 104 * k, a]; }), roughness: 0.95, env: 0.1 }),
};
export const surfaceMat = (name) => { const { env, ...p } = SURFACES[name](); const m = new THREE.MeshStandardMaterial(p); m.envMap = envState.map; m.envMapIntensity = env * (p.roughness > 0.6 ? 0.3 : 0.6); return m; };
function plane(w, d, material, pos, rot) {
  const g = new THREE.PlaneGeometry(w, d), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w, uv.getY(i) * d);
  const m = mesh(g, material, pos, rot); m.userData.room = true; return m;
}

const ROOMS = {
  // name: surface, what stands behind it, how far behind
  counter: { floor: ['granite', 'quartz', 'laminate'], back: 'splash', far: [28, 45], light: 'in' },
  table: { floor: ['table', 'oak', 'walnut'], back: 'wall', far: [70, 160], light: 'in' },
  floor: { floor: ['oak', 'walnut', 'greywood', 'carpet', 'tiles'], back: 'skirting', far: [60, 130], light: 'in' },
  bed: { floor: ['duvet'], back: 'headboard', far: [80, 120], light: 'in' },
  driveway: { floor: ['concrete'], back: 'garage', far: [200, 380], light: 'out' },
  deck: { floor: ['deck'], back: 'siding', far: [120, 260], light: 'out' },
  carton: { floor: ['card'], back: 'wall', far: [60, 100], light: 'in' },
};
const WALLS = ['#e6e0d4', '#d9d6cf', '#cfd6d4', '#e8e4dc', '#d5cbb9', '#c5cdd6', '#dcd2c6'];
const DUVETS = ['#e9e6df', '#c9d0d8', '#d8cfc4', '#b9c2b4', '#a9b3c4', '#e2d3cf', '#8d95a3'];

function backdrop(kind, z, R) {
  const wall = R.pick(WALLS), g = new THREE.Group(), painted = new THREE.MeshStandardMaterial({ color: wall, roughness: 0.95 });
  painted.normalMap = pixelTexture('plaster', 256, 30, 0.8, (u, v) => [255, 255, 255, fbm(u * 40, v * 40, 3, 3, 40)]).normalMap; painted.normalScale.setScalar(0.35);
  if (kind === 'splash') {
    const t = pixelTexture(`splash/${R.int(0, 1)}`, 512, 30, 2, (u, v) => { const row = Math.floor(v * 4), fu = (u * 2 + (row % 2) * 0.5) % 1, fv = (v * 4) % 1, e = Math.min(fu, 1 - fu) * 15 < 0.2 || Math.min(fv, 1 - fv) * 7.5 < 0.2, k = e ? 175 : 228 + 12 * noise(Math.floor(u * 2 + (row % 2) * 0.5) * 3.3, row * 2.7, 3); return [k, k * 0.985, k * 0.955, e ? 0 : 1]; });
    const m = new THREE.MeshStandardMaterial({ ...t, roughness: 0.2 }); m.envMap = envState.map; m.envMapIntensity = 0.5; g.add(plane(700, 260, m, [0, 130, z]));
  } else if (kind === 'garage' || kind === 'siding') {
    const c = R.pick(['#c9c4b8', '#a8b1b5', '#b7ab98', '#d9d5cc']);
    const t = pixelTexture(`siding/${c}`, 256, 60, 6, (u, v) => { const f = (v * 4) % 1, k = f < 0.06 ? 0.55 : 0.9 + 0.1 * f; return [...rgb(c, k), f * 3]; });
    g.add(plane(1600, 500, new THREE.MeshStandardMaterial({ ...t, roughness: 0.8 }), [0, 250, z]));
  } else {
    g.add(plane(1400, 420, painted, [0, 210, z]));
    if (kind === 'skirting') g.add(box(1400, 11, 1.6, mat('enamel', '#f0eee8', { roughness: 0.5 }), [0, 5.5, z + 0.8], 0.4));
    if (kind === 'headboard') { const m = mat('wood', R.pick(['#8a6242', '#5d4330', '#c9a77c'])); g.add(box(190, 70, 5, m, [0, 20, z + 4], 1.5)); for (const x of [-48, 45]) g.add(put(cushion(R, '#f1eee8', 62, 40), [x, 13, z + 24], [1.1, 0, R.u(-0.06, 0.06)])); }
  }
  return g;
}
export function cushion(R, hex, w, d, thick = 15, kind = 'fabric') {
  const m = cloth(w, d, (g) => { g.fillStyle = hex; g.beginPath(); g.moveTo(-w / 2, 0); g.quadraticCurveTo(0, d * 0.05, w / 2, 0); g.quadraticCurveTo(w * 0.46, d / 2, w / 2, d); g.quadraticCurveTo(0, d * 0.95, -w / 2, d); g.quadraticCurveTo(-w * 0.46, d / 2, -w / 2, 0); g.fill(); }, { seed: R.int(1, 999), wrinkle: 0.7, thick: 0.4, kind, relief: (x, y) => { const a = clamp(1 - (2 * x / w) ** 2), b = clamp(1 - (2 * y / d - 1) ** 2); return thick * Math.sqrt(a * b) ** 0.8; } });
  return m;
}
function duvet(R) {
  const w = 230, s = 160, g = new THREE.PlaneGeometry(w, w, s, s), p = g.attributes.position, seed = R.int(1, 200), hex = R.pick(DUVETS);
  const dirs = Array.from({ length: 5 }, () => [R.u(0, 3.14), R.u(0.06, 0.16), R.u(0, 6)]);
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i); let f = 0;
    for (const [a, k, o] of dirs) f += (1 - Math.abs(Math.sin((x * Math.cos(a) + y * Math.sin(a)) * k + o + 3 * fbm(x * 0.02 + 5, y * 0.02 + 5, seed, 2)))) ** 4;
    const away = clamp((Math.hypot(x, y) - 14) / 45);
    p.setZ(i, -1.2 + (f * 1.5 + 5 * (fbm(x * 0.025 + 20, y * 0.025 + 20, seed + 5, 3) - 0.5)) * mix(0.18, 1, away));
  }
  g.computeVertexNormals(); g.rotateX(-Math.PI / 2);
  const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w, uv.getY(i) * w);
  const extra = R.chance(0.45) ? { map: pixelTexture(`duvet/${hex}/${seed % 3}`, 256, 24, 1, (u, v) => { const q = seed % 3, on = q === 0 ? (u * 4) % 1 < 0.14 : q === 1 ? ((u * 2) % 1 < 0.1) !== ((v * 2) % 1 < 0.1) : Math.hypot(((u * 3) % 1) - 0.5, ((v * 3) % 1) - 0.5) < 0.13; return [...rgb(on ? darker(hex, 0.28) : hex, 1), 0]; }).map } : {};
  const m = mesh(g, mat('fabric', extra.map ? '#ffffff' : hex, { ...extra, bumpScale: 0.4 })); m.userData.room = true; return m;
}

// ---------- lights reflected in shiny things ----------
function environment(renderer, kind) {
  return cached(`env/${kind}`, () => {
    const s = new THREE.Scene(), lit = (c, k) => new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide });
    const add = (w, h, d, m, x, y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); s.add(b); };
    if (kind === 'out') { s.add(new THREE.Mesh(new THREE.SphereGeometry(50, 24, 12), lit('#a9c4e6', 1.3))); add(90, 0.1, 90, lit('#6c675e', 0.6), 0, -4, 0); add(6, 6, 6, lit('#fff6e0', 25), 20, 30, 14); add(60, 14, 2, lit('#54604a', 0.5), 0, 2, -34); }
    else {
      const evening = kind === 'evening';
      add(20, 12, 20, new THREE.MeshBasicMaterial({ color: new THREE.Color(evening ? '#a68c6c' : '#b9b4aa').multiplyScalar(evening ? 0.32 : 0.5), side: THREE.BackSide }), 0, 2, 0);
      add(18, 0.1, 18, lit('#5e4a38', 0.35), 0, -3.8, 0); add(5, 3, 0.2, lit('#3f3a36', 0.3), 5, -2, -9.5); add(0.2, 7, 3, lit('#57504a', 0.3), 9.6, 0, 3);
      if (evening) { add(1.6, 0.1, 1.6, lit('#ffd9a0', 26), 1, 7.6, 1); add(1.2, 1.4, 1.2, lit('#ffcf90', 9), -8, 1, -5); }
      else { for (const z of [-3.2, 2.2]) for (const y of [1.2, 4.2]) add(0.1, 2.7, 4.4, lit('#eaf2ff', 9), -9.7, y, z); add(3, 0.1, 1, lit('#fff1da', 3), 3, 7.7, 0); }
    }
    const gen = new THREE.PMREMGenerator(renderer), rt = gen.fromScene(s, 0.03, 0.1, 200); gen.dispose(); return rt.texture;
  });
}

// ---------- the stage ----------
export const VIEW = { long: 1024, short: 768 };
let gl = null, rts = null;
export function renderer() {
  if (!gl) { gl = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: false }); gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.BasicShadowMap; gl.toneMapping = THREE.NoToneMapping; gl.setPixelRatio(1); }
  return gl;
}

export class Stage {
  constructor(R, { room = 'table', surface = null, quality = 0.8, dark = null, far = null, mood = null } = {}) {
    const def = ROOMS[room];
    this.R = R; this.quality = quality; this.room = room; this.scene = new THREE.Scene(); this.subject = new THREE.Group(); this.scene.add(this.subject);
    const L = R.sub('light');
    this.mood = mood ?? (def.light === 'out' ? 'out' : L.chance(0.3 + 0.3 * (1 - quality)) ? 'evening' : 'day');
    envState.map = environment(renderer(), this.mood);
    this.back = -(far ?? L.u(...def.far));
    const s = surface ?? R.sub('surface').pick(def.floor);
    this.surface = s;
    if (s === 'duvet') this.scene.add(duvet(R.sub('duvet')), put(plane(1600, 1600, surfaceMat(L.pick(['oak', 'walnut', 'carpet']))), [0, -48, 0], [-Math.PI / 2, 0, 0]));
    else { const m = plane(1600, 1600, surfaceMat(s), [0, 0, 0], [-Math.PI / 2, 0, 0]); m.material.map.offset.set(0, 0); this.scene.add(put(m, [L.u(-50, 50), 0, L.u(-50, 50)], [-Math.PI / 2, 0, L.chance(0.35) && room !== 'counter' ? Math.PI / 2 : 0])); }
    this.scene.add(backdrop(def.back, this.back, R.sub('back')));
    this.scene.background = new THREE.Color(this.mood === 'out' ? '#b9cbe0' : '#6d675f');
    this.side = L.sign(); this.keyDir = V(this.side * L.u(0.5, 1), L.u(0.7, 1.3), L.u(0.15, 1)).normalize();
    this.flash = (dark ?? (quality < 0.55 && L.chance(0.35))) && this.mood !== 'out';
    const tone = { day: ['#fff4e6', '#dfe8f5'], evening: ['#ffd7a4', '#ffe2bd'], out: ['#fff3dd', '#cfe0f7'] }[this.mood];
    this.key = new THREE.DirectionalLight(tone[0], this.mood === 'out' ? 3.4 : 2.5); this.sky = new THREE.DirectionalLight(tone[1], this.mood === 'out' ? 1.5 : 2.1);
    if (this.flash) { this.key.intensity = 3.2; this.key.color.set('#f4f6ff'); this.sky.intensity = 0.7; }
    this.soft = this.flash ? 0.012 : this.mood === 'out' ? L.pick([0.02, 0.4]) : L.u(0.12, 0.3);
    for (const l of [this.key, this.sky]) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0006; l.shadow.normalBias = 0.02; this.scene.add(l, l.target); }
    this.fill = new THREE.HemisphereLight('#ffffff', '#8c7a66', 0.16); this.scene.add(this.fill);
    this.extra = [];
  }

  add(...things) { for (const t of things) if (t) this.subject.add(t); return this; }
  behind(...things) { for (const t of things) if (t) this.scene.add(t); return this; }

  /** Bounds of what must be in the picture. */
  bounds(obj = this.subject) { obj.updateWorldMatrix(true, true); return new THREE.Box3().setFromObject(obj, true); }

  /** Points the phone. az: 0 is the front, el: height, both in degrees; fill: share of the short side taken by the target. */
  aim({ target = null, size = null, az = 20, el = 35, fill = 0.75, roll = 0, fov = 58, portrait = false, shift = [0, 0] } = {}) {
    const b = this.bounds(), c = target ?? b.getCenter(V()), box3 = target ? null : b;
    this.w = portrait ? VIEW.short : VIEW.long; this.h = portrait ? VIEW.long : VIEW.short;
    const vfov = portrait ? fov : (2 * Math.atan(Math.tan((fov * Math.PI) / 360) * 0.75) * 180) / Math.PI;
    const cam = this.camera = new THREE.PerspectiveCamera(vfov, this.w / this.h, 1, 4000), a = (az * Math.PI) / 180, e = (el * Math.PI) / 180;
    const dir = V(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e));
    const tv = Math.tan((vfov * Math.PI) / 360), th = tv * cam.aspect;
    cam.up.set(0, 1, 0); cam.position.copy(dir); cam.lookAt(0, 0, 0); cam.updateMatrixWorld();
    let dist;
    if (size) dist = size / 2 / (Math.min(tv, th) * fill);
    else { // the closest distance at which all corners fit
      dist = 0; const x = V().setFromMatrixColumn(cam.matrixWorld, 0), y = V().setFromMatrixColumn(cam.matrixWorld, 1);
      for (let i = 0; i < 8; i++) { const p = V(i & 1 ? box3.min.x : box3.max.x, i & 2 ? box3.min.y : box3.max.y, i & 4 ? box3.min.z : box3.max.z).sub(c), f = p.dot(dir); dist = Math.max(dist, f + Math.abs(p.dot(x)) / (th * fill), f + Math.abs(p.dot(y)) / (tv * fill)); }
    }
    cam.near = Math.max(0.5, dist * 0.05); cam.far = dist * 20 + 2000;
    cam.position.copy(c).addScaledVector(dir, dist);
    if (cam.position.z < this.back + 5) cam.position.z = this.back + 5;
    if (cam.position.y < 3) cam.position.y = 3;
    cam.lookAt(c); cam.rotateZ((roll * Math.PI) / 180); cam.updateMatrixWorld();
    const right = V().setFromMatrixColumn(cam.matrixWorld, 0), up = V().setFromMatrixColumn(cam.matrixWorld, 1);
    cam.position.addScaledVector(right, shift[0] * dist * th).addScaledVector(up, shift[1] * dist * tv); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
    this.focus = c.clone(); this.dist = cam.position.distanceTo(c); this.reach = Math.max(12, dist * 1.25); this.tv = tv; return this;
  }

  /** Renders and returns linear light as Float32 RGBA. */
  expose(samples, { blur = 0, defocus = 0 } = {}) {
    const g = renderer(), { w, h, R } = this, S = R.sub('shake'), cam = this.camera;
    if (!rts || rts.w !== w) {
      if (rts) { rts.frame.dispose(); rts.sum.dispose(); }
      const o = { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter };
      rts = { w, frame: new THREE.WebGLRenderTarget(w, h, o), sum: new THREE.WebGLRenderTarget(w, h, { ...o, type: THREE.FloatType, depthBuffer: false }) };
    }
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ uniforms: { t: { value: rts.frame.texture }, k: { value: 1 / samples } }, vertexShader: 'varying vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D t; uniform float k; varying vec2 u; void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(6.))*k,1.);}', blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false }));
    const flat = new THREE.Scene(); flat.add(quad); const ortho = new THREE.Camera();
    g.setSize(w, h, false); g.setRenderTarget(rts.sum); g.setClearColor(0, 0); g.clear(); g.autoClear = true;
    const pos = cam.position.clone(), rot = cam.quaternion.clone(), px = (2 * this.tv) / h, ang = S.u(0, 6.28), curve = S.u(-1, 1);
    const right = V().setFromMatrixColumn(cam.matrixWorld, 0), up = V().setFromMatrixColumn(cam.matrixWorld, 1), look = V().setFromMatrixColumn(cam.matrixWorld, 2).negate();
    const lens = this.dist * (0.0035 + defocus), far = this.reach;
    for (const l of [this.key, this.sky]) { const c = l.shadow.camera; c.left = c.bottom = -far; c.right = c.top = far; c.near = 1; c.far = far * 8; c.updateProjectionMatrix(); l.target.position.copy(this.focus); }
    const focal = this.dist * (defocus ? 1 + defocus * 14 : 1), golden = 2.399963;
    for (let i = 0; i < samples; i++) {
      const t = (i + 0.5) / samples, rr = Math.sqrt(t) * lens, th = i * golden + ang;
      const p = pos.clone().addScaledVector(right, rr * Math.cos(th)).addScaledVector(up, rr * Math.sin(th));
      cam.position.copy(p); cam.quaternion.copy(rot);
      const s = (((i * 7) % samples) + 0.5) / samples * 2 - 1, mx = blur * (s * Math.cos(ang) + curve * s * s * 0.5 * Math.sin(ang)), my = blur * (s * Math.sin(ang) - curve * s * s * 0.5 * Math.cos(ang));
      cam.setViewOffset(w, h, S.u(-0.5, 0.5) + mx - (rr * Math.cos(th)) / (focal * px), S.u(-0.5, 0.5) + my + (rr * Math.sin(th)) / (focal * px), w, h);
      cam.updateMatrixWorld();
      const a = i * golden * 1.7, q = Math.sqrt((i * 0.618034 + 0.31) % 1), k = this.flash ? V().copy(pos).addScaledVector(right, 2.5).addScaledVector(up, 4).sub(this.focus).normalize() : this.keyDir.clone();
      const n1 = V(k.y, k.z, k.x).cross(k).normalize(), n2 = n1.clone().cross(k);
      k.addScaledVector(n1, this.soft * q * Math.cos(a)).addScaledVector(n2, this.soft * q * Math.sin(a)).normalize();
      this.key.position.copy(this.focus).addScaledVector(k, far * 4);
      const u = Math.sqrt((i + 0.5) / samples) * 0.96, b = i * golden * 3.1 + 1;
      this.sky.position.copy(this.focus).add(V(u * Math.cos(b), Math.sqrt(1 - u * u), u * Math.sin(b)).multiplyScalar(far * 4));
      g.setRenderTarget(rts.frame); g.render(this.scene, cam);
      g.setRenderTarget(rts.sum); g.autoClear = false; g.render(flat, ortho); g.autoClear = true;
    }
    const out = new Float32Array(w * h * 4); g.readRenderTargetPixels(rts.sum, 0, 0, w, h, out); g.setRenderTarget(null);
    cam.position.copy(pos); cam.quaternion.copy(rot); quad.geometry.dispose(); quad.material.dispose(); return out;
  }

  /** Everything after the lens: exposure, white balance, noise, sharpening, thumb. Returns a canvas. */
  shoot({ samples = 14, blur = null, defocus = null, thumb = null } = {}) {
    const q = this.quality, P = this.R.sub('phone'), { w, h } = this;
    const shake = blur ?? (q < 0.5 ? P.u(0.5, 1) * (0.5 - q) * 12 : P.u(0, 0.8));
    const F = this.R.sub('focus'), miss = F.chance(0.1 + 0.25 * (1 - q)) ? F.u(0.003, 0.009) * (this.sharp ? 0.25 : 1) : 0, tilt = F.chance(0.55) ? F.u(0.12, 0.42) : 0, ta = F.u(0, 6.28), tx = Math.cos(ta) * tilt, ty = Math.sin(ta) * tilt; // missed focus; light that falls off to one side
    const lin = this.expose(samples, { blur: shake, defocus: defocus ?? miss });
    // Exposure: a phone meters the middle of the frame.
    let sum = 0, weight = 0;
    for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { const i = (y * w + x) * 4, d = Math.hypot(x / w - 0.5, y / h - 0.5), k = Math.max(0.1, 1 - 1.4 * d), l = 0.3 * lin[i] + 0.59 * lin[i + 1] + 0.11 * lin[i + 2]; sum += k * Math.log(l + 0.003); weight += k; }
    const mean = Math.exp(sum / weight), aim = 0.2 * (mean < 0.12 ? 0.8 : mean > 0.4 ? 1.35 : 1) * mix(0.62, 1.08, clamp(q * 1.3)) * P.u(0.9, 1.12), gain = Math.min(aim / mean, 6);
    const warm = (this.mood === 'evening' ? P.u(-0.02, 0.09) : P.u(-0.08, 0.05)) + (1 - q) * P.u(-0.02, 0.06), green = P.u(-0.025, 0.03);
    const wb = [gain * (1 + warm), gain * (1 + green), gain * (1 - warm * 1.15)], vig = P.u(0.12, 0.3);
    const out = new Float32Array(w * h * 3), lut = new Float32Array(4097);
    for (let i = 0; i <= 4096; i++) { const x = (i / 4096) * 8 * 1.05; lut[i] = Math.pow(clamp((x * (2.51 * x + 0.12)) / (x * (2.43 * x + 0.59) + 0.14)), 1 / 2.12); }
    const curve = (v) => { const t = v * 512; if (t >= 4096) return lut[4096]; const i = t | 0; return lut[i] + (lut[i + 1] - lut[i]) * (t - i); };
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = ((h - 1 - y) * w + x) * 4, o = (y * w + x) * 3, dx = (x / w - 0.5) * 2, dy = (y / h - 0.5) * 2, v = (1 - vig * (dx * dx + dy * dy) * 0.5) * (1 + tx * dx + ty * dy);
      const r = curve(lin[i] * v * wb[0]), g = curve(lin[i + 1] * v * wb[1]), b = curve(lin[i + 2] * v * wb[2]), l = 0.3 * r + 0.59 * g + 0.11 * b;
      out[o] = l + (r - l) * 0.84; out[o + 1] = l + (g - l) * 0.84; out[o + 2] = l + (b - l) * 0.84;
    }
    // Noise first, then the phone's own smoothing and sharpening.
    const amp = mix(0.026, 0.005, clamp(q * 1.1)) * (this.mood === 'evening' ? 1.4 : 1), N = this.R.sub('noise'), cw = Math.ceil(w / 3), chroma = new Float32Array(cw * Math.ceil(h / 3) * 2);
    for (let i = 0; i < chroma.length; i++) chroma[i] = (N.r() - 0.5) * amp * 1.9;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = (y * w + x) * 3, l = out[o + 1], a = (N.r() + N.r() - 1) * amp * (1.5 - l), c = (Math.floor(y / 3) * cw + Math.floor(x / 3)) * 2; out[o] += a + chroma[c]; out[o + 1] += a - (chroma[c] + chroma[c + 1]) * 0.3; out[o + 2] += a + chroma[c + 1]; }
    const sharp = mix(0.2, 0.45, q), data = new Uint8ClampedArray(w * h * 4);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const o = (y * w + x) * 3, l = x ? o - 3 : o, r = x < w - 1 ? o + 3 : o, u = y ? o - w * 3 : o, d = y < h - 1 ? o + w * 3 : o, i = (y * w + x) * 4;
      for (let c = 0; c < 3; c++) data[i + c] = 255 * (out[o + c] + sharp * (out[o + c] - (out[l + c] + out[r + c] + out[u + c] + out[d + c]) / 4));
      data[i + 3] = 255;
    }
    const pic = canvas(w, h, (g) => g.putImageData(new ImageData(data, w, h), 0, 0)), finger = thumb ?? (P.chance(0.06) ? 1 : 0);
    if (finger) this.finger(pic, P, finger);
    return pic;
  }

  finger(pic, P, size) {
    const g = pic.getContext('2d'), { w, h } = this, x = P.pick([0, w]), y = P.chance(0.75) ? h : 0, r = Math.min(w, h) * (size === 1 ? P.u(0.16, 0.24) : size * P.u(0.9, 1.2));
    const skin = P.pick([[205, 140, 112], [176, 112, 84], [122, 76, 55], [222, 160, 134]]), k = this.quality < 0.4 ? 0.6 : 0.85;
    const grad = g.createRadialGradient(x, y, r * 0.5, x, y, r); const c = skin.map((v) => Math.round(v * k));
    grad.addColorStop(0, `rgba(${c},1)`); grad.addColorStop(0.55, `rgba(${c.map((v) => Math.round(v * 0.86))},0.97)`); grad.addColorStop(1, `rgba(${c.map((v) => Math.round(v * 0.7))},0)`);
    g.save(); g.translate(x, y); g.rotate(P.u(-0.5, 0.5)); g.scale(1.25, 0.95); g.translate(-x, -y); g.fillStyle = grad; g.fillRect(x - 2 * r, y - 2 * r, 4 * r, 4 * r); g.restore();
  }

  dispose() { this.scene.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material && !Array.isArray(o.material)) { for (const m of [o.material.map, o.material.normalMap]) if (m && !m.userData.keep && m.isCanvasTexture && !shared(m)) m.dispose(); o.material.dispose(); } }); for (const l of [this.key, this.sky]) l.shadow.map?.dispose(); }
}
const shared = (t) => t.repeat.x !== 1; // tiled textures are cached and reused
