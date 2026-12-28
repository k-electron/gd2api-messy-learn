// What went wrong: marks projected on the product, parts that came off, bent shapes, spills, and papers beside it.
import { THREE, V, mat, box, cyl, ball, tube, rod, print, blob, group, put, canvas, texture, normalCanvas, words, darker, lighter, blend, contrast, lum, hexRgb, clamp, mix, mesh, deform, ring, envState, roundRect, fbm } from './util.js';
import { DecalGeometry } from './vendor/DecalGeometry.js';
import { renderer } from './stage.js';
import { build, SOFT, FLAT } from './build.js';
import { carton, packArt } from './home.js';
import { zip } from './wear.js';

const HALF = Math.PI / 2, rayer = new THREE.Raycaster();
const meshes = (o) => { const out = []; o.updateWorldMatrix(true, true); o.traverse((m) => { if (m.isMesh && !m.userData.room && !m.userData.mark) out.push(m); }); return out; };

/** The best place to put a mark: seen by the camera, level, away from edges. Returns null when nothing qualifies. */
export function spot(st, obj, R, { size = 0.3, want = null, prints = true, any = false } = {}) {
  const cam = st.camera, list = meshes(obj).filter((m) => m.material.userData?.kind !== 'glass' && (prints || !m.userData.print)), bounds = new THREE.Box3().setFromObject(obj, true), c = bounds.getCenter(V());
  const span = bounds.getSize(V()), reach = size * Math.cbrt(Math.max(span.x, 1) * Math.max(span.y, 1) * Math.max(span.z, 1)) * 0.5;
  const shoot = (x, y) => { rayer.setFromCamera(new THREE.Vector2(x, y), cam); return rayer.intersectObjects(list, false).find((h) => !h.object.userData.solid || h.object.userData.solid(h.uv)); };
  let x0 = 1, x1 = -1, y0 = 1, y1 = -1; for (let i = 0; i < 8; i++) { const p = V(i & 1 ? bounds.min.x : bounds.max.x, i & 2 ? bounds.min.y : bounds.max.y, i & 4 ? bounds.min.z : bounds.max.z).project(cam); x0 = Math.min(x0, p.x); x1 = Math.max(x1, p.x); y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y); }
  x0 = clamp(x0, -0.86, 0.86); x1 = clamp(x1, -0.86, 0.86); y0 = clamp(y0, -0.84, 0.84); y1 = clamp(y1, -0.84, 0.84);
  let best = null, score = -1;
  for (let i = 0; i < (any ? 600 : 90); i++) {
    const x = mix(x0, x1, R.r()), y = mix(y0, y1, R.r()), h = shoot(x, y); if (!h) continue;
    const n = h.face.normal.clone().transformDirection(h.object.matrixWorld); if (n.dot(rayer.ray.direction) > 0) n.negate();
    const facing = -n.dot(rayer.ray.direction); if (any ? facing < 0.05 : facing < (st.spec?.family === 'table' ? 0.12 : 0.3) || (st.spec?.family === 'table' && n.y < 0.8)) continue; // on a table only the top counts
    const px = reach / (h.distance * st.tv); let level = 0;
    for (let k = 0; k < 6; k++) { const q = shoot(x + (px * Math.cos(k * 1.047)) / cam.aspect, y + px * Math.sin(k * 1.047)); if (!q) continue; const m = q.face.normal.clone().transformDirection(q.object.matrixWorld), off = Math.abs(q.point.clone().sub(h.point).dot(n)); level += off < reach * 0.55 ? 0.5 + 0.5 * Math.abs(m.dot(n)) : 0; }
    const mid = 1 - 0.35 * Math.hypot(x, y), near = want ? 1 / (1 + h.point.distanceTo(want) / reach) ** 2 : 1, s = (level / 6) ** 2 * (0.4 + facing) * mid * near * (h.object.userData.print ? 0.75 : 1);
    if (s > score) { score = s; best = { point: h.point.clone(), normal: n, object: h.object, reach, center: c, level: level / 6 }; }
  }
  return best;
}
/** Rotation that turns +z to the normal and keeps +x level; on level ground +x stays +x. */
export const facing = (n) => { const x = Math.abs(n.y) > 0.93 ? V(1, 0, 0).addScaledVector(n, -n.x).normalize() : V(0, 1, 0).cross(n).normalize(), y = n.clone().cross(x); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, n)); };
/** Colour that is really there: the material's own or, for painted cloth, the product colour. */
const under = (h, spec) => { const m = h.object.material; return m.map && !m.userData.grain ? spec.hex : m.vertexColors ? spec.hex : m.userData.base ?? spec.hex; };

/** Drops the faces that turn away from the projection, where a mark would smear into long streaks. */
function frontOnly(g, n) {
  const old = g.attributes, nor = old.normal, keep = []; if (!nor) return g; for (let i = 0; i < nor.count; i += 3) if (nor.getX(i) * n.x + nor.getY(i) * n.y + nor.getZ(i) * n.z > 0.3) keep.push(i, i + 1, i + 2);
  return pick(g, keep);
}
function pick(g, keep) {
  const old = g.attributes; if (keep.length === old.position.count) return g; const out = new THREE.BufferGeometry(); for (const [name, a] of Object.entries(old)) { const data = new Float32Array(keep.length * a.itemSize); keep.forEach((k, i) => { for (let c = 0; c < a.itemSize; c++) data[i * a.itemSize + c] = a.array[k * a.itemSize + c]; }); out.setAttribute(name, new THREE.BufferAttribute(data, a.itemSize)); } return out;
}

/** Drops the faces that lie beside the cloth, on the clear part of its sheet, so that no mark hangs in the air. */
function onCloth(g, target) {
  const { span, solid } = target.userData, p = g.attributes.position; if (!span || !p.count) return g;
  const back = target.matrixWorld.clone().invert(), v = V(), keep = [];
  for (let i = 0; i < p.count; i += 3) { v.set(0, 0, 0); for (let k = 0; k < 3; k++) v.add(V().fromBufferAttribute(p, i + k)); v.multiplyScalar(1 / 3).applyMatrix4(back); if (solid({ x: v.x / span[0] + 0.5, y: 0.5 - v.z / span[1] })) keep.push(i, i + 1, i + 2); }
  return pick(g, keep);
}

export function stick(obj, h, w, tall, el, { kind = 'matte', roll = 0, normal = null, extra = {}, depth = null, only = false, wrap = false } = {}) {
  const t = texture(el), eye = new THREE.Object3D(); eye.position.copy(h.point); eye.quaternion.copy(facing(h.normal)); eye.rotateZ(roll);
  const m = mat(kind, '#ffffff', { map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6, ...(normal ? { normalMap: texture(normal, { srgb: false }), bumpScale: 1 } : {}), ...extra });
  if (!normal) m.normalMap = null;
  const size = V(w, tall, depth ?? Math.max(w, tall) * 0.8), out = group(), near = new THREE.Sphere(h.point, Math.hypot(w, tall) / 2);
  for (const target of meshes(obj)) {
    if (!new THREE.Box3().setFromObject(target).intersectsSphere(near) || ((only || target.material.userData?.kind === 'glass') && target !== h.object)) continue;
    const raw = new DecalGeometry(target, h.point, eye.rotation, size), g = onCloth(wrap ? raw : frontOnly(raw, h.normal), target); if (!g.attributes.position.count) continue;
    const d = mesh(g, m); d.castShadow = false; d.userData.mark = true; d.renderOrder = 3; out.add(d);
  }
  return out;
}

// ---------- drawings, 512 px, transparent ----------
const wander = (R, x, y, a, len, step, wild) => { const p = [[x, y]]; for (let i = 0; i < len; i++) { a += R.n() * wild; x += Math.cos(a) * step; y += Math.sin(a) * step; p.push([x, y]); } return { p, a }; };
const trace = (g, p, w0, w1, color) => { g.strokeStyle = color; g.lineCap = 'round'; for (let i = 1; i < p.length; i++) { g.lineWidth = mix(w0, w1, i / p.length); g.beginPath(); g.moveTo(...p[i - 1]); g.lineTo(...p[i]); g.stroke(); } };
const jag = (R, n, r, rough) => Array.from({ length: n }, (_, i) => { const a = (i / n) * 6.2832, k = r * (1 + (R.r() - 0.5) * rough); return [256 + Math.cos(a) * k, 256 + Math.sin(a) * k]; });
const poly = (g, p) => { g.beginPath(); p.forEach((q, i) => (i ? g.lineTo(...q) : g.moveTo(...q))); g.closePath(); };

const drawCrack = (R, hex, glass) => canvas(512, 512, (g) => {
  if (glass) { // splinters round the point of impact
    g.strokeStyle = 'rgba(240,248,255,0.95)'; const arms = R.int(11, 15), ends = [];
    for (let i = 0; i < arms; i++) { const w = wander(R, 256, 256, (i / arms) * 6.28 + R.u(-0.15, 0.15), R.int(12, 21), 13, 0.13); trace(g, w.p, 4.5, 1.5, 'rgba(240,248,255,0.95)'); ends.push(w.p); }
    for (const k of [2, 4, 7, 10]) { g.lineWidth = 2.4; g.beginPath(); ends.forEach((p, i) => { const q = p[Math.min(k, p.length - 1)]; if (i) g.lineTo(...q); else g.moveTo(...q); }); g.closePath(); g.stroke(); }
    g.fillStyle = 'rgba(250,252,255,0.9)'; poly(g, jag(R, 9, 17, 0.9)); g.fill(); return;
  }
  const dark = lum(hex) > 0.22, ink = dark ? '#120d0b' : '#efe9df', edge = dark ? lighter(hex, 0.55) : '#050505', a = R.u(-0.4, 0.4), main = [wander(R, 256, 256, a, 21, 11, 0.42), wander(R, 256, 256, a + Math.PI, 21, 11, 0.42)], all = main.map((w) => w.p);
  for (const w of main) for (const at of [5, 10, 15]) if (R.chance(0.85)) { const o = w.p[at]; all.push(wander(R, ...o, a + (w === main[1] ? Math.PI : 0) + R.sign() * R.u(0.6, 1.2), R.int(5, 11), 10, 0.45).p); }
  for (const p of all) trace(g, p.map(([x, y]) => [x + 2.5, y + 3]), 5, 2, edge); all.forEach((p, i) => trace(g, p, i < 2 ? 9 : 4.5, 1.2, ink));
  g.fillStyle = blend(hex, '#e7ddca', 0.72); poly(g, jag(R, 11, 24, 1)); g.fill(); g.globalAlpha = 0.6; g.strokeStyle = ink; g.lineWidth = 2; g.stroke();
});
const drawScratch = (R, hex) => canvas(512, 512, (g) => { const pale = lum(hex) < 0.6; g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const y = 256 + R.n() * 46, x0 = R.u(20, 120), x1 = R.u(360, 492), t = R.u(-26, 26), deep = i < 3; for (const [o, col, w] of [[3, pale ? 'rgba(10,8,8,0.75)' : 'rgba(255,255,255,0.8)', deep ? 9 : 4], [0, pale ? '#eeeae2' : '#3a332e', deep ? 8 : 3]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x0, y - t + o); g.quadraticCurveTo(256, y + R.u(-9, 9) + o, x1, y + t + o); g.stroke(); } } });
/** A picture made point by point: `f(u, v)` gives [r, g, b, alpha] for u, v from -1 to 1. */
const field = (f, n = 300) => canvas(n, n, (g) => { const img = g.createImageData(n, n); for (let y = 0, i = 0; y < n; y++) for (let x = 0; x < n; x++, i += 4) { const c = f((x / n) * 2 - 1, (y / n) * 2 - 1); img.data[i] = c[0]; img.data[i + 1] = c[1]; img.data[i + 2] = c[2]; img.data[i + 3] = 255 * clamp(c[3]); } g.putImageData(img, 0, 0); });
const ease = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const drawStain = (R, hex) => {
  const dark = lum(hex) < 0.3, core = hexRgb(dark ? '#d8d0bd' : R.pick(['#5d3318', '#4a2a16', '#6d2430'])), s = R.int(1, 900), way = R.u(0, 6.28), spots = [[0, 0, R.u(0.5, 0.6)], [Math.cos(way) * 0.24, Math.sin(way) * 0.2, R.u(0.3, 0.42)]]; for (let i = R.int(2, 7); i > 0; i--) { const a = way + R.n() * 0.7, d = R.u(0.62, 0.9); spots.push([Math.cos(a) * d, Math.sin(a) * d, R.u(0.015, 0.07)]); }
  return field((u, v) => { let d = 9; for (const [x, y, r] of spots) d = Math.min(d, 1 + (Math.hypot(u - x, v - y) - r) / 0.5); const e = d + 0.62 * (fbm(u * 2 + s, v * 2 + s, 5, 3) - 0.5) + 0.12 * (fbm(u * 11 + s, v * 11, 8, 2) - 0.5), edge = ease(0.7, 0.96, e), a = (1 - ease(0.93, 1.05, e)) * (dark ? 0.16 + 0.42 * fbm(u * 3 + s, v * 3, 9, 3) + 0.24 * edge : 0.5 + 0.34 * fbm(u * 3 + s, v * 3, 9, 3) + 0.14 * edge), k = 1 - 0.18 * edge; return [core[0] * k, core[1] * k, core[2] * k, a]; });
};
export const drawTear = (R, hex, fabric) => canvas(512, 256, (g) => {
  const top = [], low = []; for (let i = 0; i <= 26; i++) { const t = i / 26, open = Math.sin(t * Math.PI) ** 0.7 * 78; top.push([24 + 464 * t, 128 - open + R.n() * 7]); low.push([24 + 464 * t, 128 + open + R.n() * 7]); }
  poly(g, [...top, ...low.reverse()]); g.filter = 'blur(3px)'; g.strokeStyle = darker(hex, 0.3); g.lineWidth = 7; g.globalAlpha = 0.7; g.stroke(); g.globalAlpha = 1; g.filter = 'blur(1px)'; g.fillStyle = '#100c0b'; g.fill(); g.filter = 'none'; low.reverse();
  g.lineWidth = 1.4; for (let k = 0; k < 3; k++) for (let i = 1; i < 26; i++) for (const [side, s] of [[top, 1], [low, -1]]) if (R.chance(0.75)) { const [x, y] = side[i], l = R.u(14, fabric ? 58 : 24); g.strokeStyle = R.pick([hex, lighter(hex, 0.25), darker(hex, 0.15)]); g.beginPath(); g.moveTo(x + R.u(-8, 8), y - s * 5); g.quadraticCurveTo(x + R.u(-14, 14), y + s * l * 0.5, x + R.u(-20, 20), y + s * l); g.stroke(); }
});
/** Cloth worn thin: the weave comes apart in loose threads, no hole. */
const drawFray = (R, hex) => canvas(512, 320, (g) => {
  const pale = lighter(hex, 0.5), deep = darker(hex, 0.45), s = g.createRadialGradient(0, 0, 10, 0, 0, 235), rgba = (k, a) => `rgba(${hexRgb(blend(hex, '#fffaf0', k)).map(Math.round)},${a})`; s.addColorStop(0, rgba(0.5, 0.9)); s.addColorStop(0.5, rgba(0.35, 0.6)); s.addColorStop(1, rgba(0.3, 0)); g.save(); g.translate(256, 160); g.scale(1, 0.6); g.fillStyle = s; g.fillRect(-256, -256, 512, 512); g.restore();
  for (let i = 0; i < 150; i++) { const x = 256 + R.n() * 100, y = 160 + R.n() * 55, along = R.chance(0.5), l = R.u(20, 80); if (Math.hypot((x - 256) / 230, (y - 160) / 130) > 1) continue; g.strokeStyle = R.chance(0.55) ? pale : deep; g.lineWidth = R.u(1.5, 3.5); g.beginPath(); g.moveTo(x - (along ? l : R.u(-6, 6)), y - (along ? R.u(-6, 6) : l * 0.7)); g.quadraticCurveTo(x + R.u(-14, 14), y + R.u(-14, 14), x + (along ? l : R.u(-6, 6)), y + (along ? R.u(-6, 6) : l * 0.7)); g.stroke(); }
});
const drawPeel = (R, hex) => canvas(512, 512, (g) => { const p = jag(R, 18, 178, 0.55); poly(g, p); g.fillStyle = lum(hex) > 0.6 ? '#8a7a66' : '#d9ccb4'; g.fill(); g.save(); g.clip(); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(90,70,50,${R.u(0, 0.22)})`; g.fillRect(R.u(60, 450), R.u(60, 450), R.u(2, 22), R.u(1, 4)); } g.restore(); g.globalAlpha = 0.6; g.strokeStyle = darker(hex, 0.35); g.lineWidth = 3; g.stroke(); });
const drawMold = (R) => {
  const s = R.int(1, 900), spots = Array.from({ length: R.int(9, 15) }, () => { const a = R.u(0, 6.28), d = R.r() ** 0.7 * 0.62; return [Math.cos(a) * d, Math.sin(a) * d, R.u(0.1, 0.34) * (1.2 - d)]; });
  return field((u, v) => { let m = 0; for (const [x, y, r] of spots) m = Math.max(m, 1 - Math.hypot(u - x, v - y) / (r * 1.5)); const fuzz = fbm(u * 9 + s, v * 9 + s, 7, 4), fine = fbm(u * 42 + s, v * 42, 3, 2), e = m + 0.75 * (fuzz - 0.5) + 0.3 * (fine - 0.5), c = ease(0.22, 0.6, e), g = fbm(u * 4 + s, v * 4, 11, 2), tint = [mix(206, mix(58, 84, g), c), mix(211, mix(76, 104, g), c), mix(198, mix(56, 78, g), c)]; return [...tint.map((q) => q * (0.8 + 0.4 * fine)), ease(0.02, 0.3, e) * 0.94]; });
};

// ---------- papers and gauges ----------
/** Several things side by side: `what` is a number of this product, or a list of specs and ready-made objects. */
export function many(spec, R, what) {
  const list = Array.isArray(what) ? what : Array(what).fill(spec), out = group(), all = list.map((q) => (q.isObject3D ? q : build({ ...spec, ...q }, R))), d = all.map(size), n = all.length, flat = FLAT.has(spec.family);
  const cols = n > 3 ? Math.ceil(n / 2) : flat && d[0].x > d[0].z * 1.3 ? 1 : n, W = Math.max(...d.map((v) => v.x)) * 1.12, D = Math.max(...d.map((v) => v.z)) * 1.12, rows = Math.ceil(n / cols);
  all.forEach((p, i) => { p.position.x += ((i % cols) - (cols - 1) / 2) * W; p.position.z += (Math.floor(i / cols) - (rows - 1) / 2) * D + (cols > 1 ? (i % cols) * D * 0.04 : 0); out.add(p); }); out.userData = { parts: [] }; return out;
}
/** A small clean studio picture of a product, as printed in a shop. */
export function productShot(spec, R, count = 1, px = 360) {
  const s = new THREE.Scene(), p = many(spec, R, count), b = new THREE.Box3().setFromObject(p, true), c = b.getCenter(V()), rad = b.getSize(V()).length() / 2; s.background = new THREE.Color(lum(spec.hex) > 0.5 ? '#c3ccd2' : '#ffffff');
  const cam = new THREE.PerspectiveCamera(28, 1, 0.5, rad * 30); cam.position.copy(c).addScaledVector((FLAT.has(spec.family) ? V(0.12, 1, 0.45) : V(0.45, 0.62, 1)).normalize(), rad / Math.sin(0.244) * 0.86); cam.lookAt(c);
  const l = new THREE.DirectionalLight('#ffffff', 2.4); l.position.set(-2, 4, 3); s.add(p, l, new THREE.HemisphereLight('#ffffff', '#cfcac2', 2));
  const g = renderer(), rt = new THREE.WebGLRenderTarget(px, px, { samples: 4 }), data = new Uint8Array(px * px * 4); rt.texture.colorSpace = THREE.SRGBColorSpace; const was = g.shadowMap.enabled; g.shadowMap.enabled = false; g.setClearColor(s.background, 1); g.setRenderTarget(rt); g.clear(); g.render(s, cam); g.readRenderTargetPixels(rt, 0, 0, px, px, data); g.setRenderTarget(null); g.shadowMap.enabled = was; rt.dispose();
  const out = new Uint8ClampedArray(data.length); for (let y = 0; y < px; y++) out.set(data.subarray((px - 1 - y) * px * 4, (px - y) * px * 4), y * px * 4);
  return canvas(px, px, (q) => q.putImageData(new ImageData(out, px, px), 0, 0));
}
/** The printed order page: picture of what was ordered, name, and the facts that matter. */
export function orderPage(spec, R, facts, count = 1) {
  const pic = productShot(spec, R, count);
  return canvas(720, 960, (g, w, h) => {
    g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, w, h); g.fillStyle = '#23262b'; words(g, 'YOUR ORDER', 48, 40, 620, 50); g.fillRect(48, 104, w - 96, 4);
    g.drawImage(pic, 130, 118, 460, 460); g.strokeStyle = '#c9c6be'; g.lineWidth = 3; g.strokeRect(130, 118, 460, 460);
    g.fillStyle = '#23262b'; let y = words(g, spec.title || spec.family.replace(/_/g, ' '), 48, 600, 624, 46, { lines: 2 }) + 12;
    for (const [k, v, swatch] of facts) { g.fillStyle = '#5b5f66'; words(g, k, 48, y + 8, 230, 40, { weight: 'normal' }); g.fillStyle = '#16181c'; words(g, v, swatch ? 330 : 250, y, w - (swatch ? 370 : 290), 56, { lines: 1 }); if (swatch) { g.fillStyle = swatch; g.fillRect(250, y - 2, 62, 58); g.strokeStyle = '#777'; g.strokeRect(250, y - 2, 62, 58); } y += 78; }
  });
}
const paperMat = (el) => { const t = texture(el), m = mat('paper', '#ffffff', { map: t, side: THREE.DoubleSide }); return m; };
export function sheet(el, w, h) { const g = new THREE.PlaneGeometry(w, h, 14, 14), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.012 * w * Math.sin(p.getX(i) / w * 3 + 1) + 0.05 * w * clamp(p.getY(i) / h - 0.36, 0, 1)); g.computeVertexNormals(); const m = mesh(g, paperMat(el)); m.userData.mark = true; m.castShadow = false; return m; }
/** Puts a sheet where the camera sees it well: on the ground beside small things, held up in front of large ones. */
export function showPaper(st, el, side = 1) {
  const cam = st.camera, tall = st.h > st.w, k = st.dist * st.tv, d = 0.5, Q = st.R.sub('paper'), high = Q.chance(0.4), w = (tall ? 0.98 : 0.92) * Q.u(0.86, 1.02) * k * d, h = (w * el.height) / el.width, p = sheet(el, w, h), g = group(p);
  const thumb = blob([{ cap: [[0, 0, 0], [0, -w * 0.22, w * 0.02]], r: w * 0.085, r2: w * 0.095 }, { cap: [[0, -w * 0.22, w * 0.02], [0, -w * 1.7, w * 0.05]], r: w * 0.095, r2: w * 0.13, k: w * 0.03 }], mat('skin', st.R.sub('skin').pick(['#d9a58a', '#b98062', '#8a5a42', '#e3b69c'])), { res: 26 }); const where = Q.int(high ? 1 : 0, 2) * (high && Q.chance(0.3) ? 0 : 1), edge = high || where === 1; thumb.position.set(edge ? side * w * 0.36 : Q.u(-0.25, 0.25) * w, edge ? h * Q.u(-0.35, 0.2) : -h * 0.38, w * 0.04); if (edge) thumb.rotation.z = side * Q.u(1.2, 1.5); thumb.userData.mark = true; if (where) g.add(thumb);
  cam.updateMatrixWorld(); g.position.set(side * (st.tv * cam.aspect * st.dist * d - w * 0.56), (high ? 1 : -1) * (st.tv * st.dist * d - h * Q.u(0.48, 0.56)), -st.dist * d).applyMatrix4(cam.matrixWorld); g.quaternion.copy(cam.quaternion); g.rotateY(-side * 0.16); g.rotateX(-0.1); g.rotateZ(Q.u(-0.12, 0.12)); g.userData.mark = true; st.sharp = true; st.behind(g); return g;
}
/** Yellow steel tape; `inches` long, numbers every inch (or every other when long). */
export function tape(inches, { wide = 2.5, step = null, shown = null } = {}) {
  const L = inches * 2.54, s = step ?? (inches > 60 ? 6 : inches > 30 ? 2 : 1), ppi = Math.min(90, 3800 / inches), H = Math.round((wide / 2.54) * ppi);
  const strip = print(L, wide, 1, () => {}, {}); strip.material.map = texture(canvas(inches * ppi, H, (g, w, h) => { g.fillStyle = '#f2c81e'; g.fillRect(0, 0, w, h); g.fillStyle = '#17150f'; for (let i = 0; i <= inches * 8; i++) { const l = i % 8 ? (i % 4 ? 0.16 : 0.28) : 0.42; if (i % 8 && ppi < 40 && i % 4) continue; g.fillRect((i * ppi) / 8, 0, Math.max(1.6, ppi * 0.028), h * l); } g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `bold ${Math.min(h * 0.62, ppi * s * 0.72)}px "Liberation Sans"`; for (let i = s; i < inches; i += s) g.fillText(String(i), i * ppi, h * 0.95); if (shown) g.fillText(String(shown), shown * ppi, h * 0.95); }));
  strip.material.map.anisotropy = 8; strip.castShadow = true; strip.material.side = THREE.DoubleSide; const hook = box(0.25, 1.2, wide, mat('chrome', '#ccc'), [-L / 2, -0.3, 0], 0.05), g = group(put(strip, [0, 0, 0], [-HALF, 0, 0]), hook); g.userData.mark = true; return g;
}
export const tapeCase = (s = 1) => put(group(box(7, 7, 4, mat('rubber', '#26272b'), [0, 3.5, 0], 1.4), cyl(2.4, 2.4, 0.3, mat('gloss', '#f2c81e'), [0, 3.7, 2], [HALF, 0, 0])), null, null, s);

export function puddle(R, w, d, color, opacity = 0.62) {
  const pts = Array.from({ length: 30 }, (_, i) => { const a = (i / 30) * 6.2832, k = 0.72 + 0.4 * fbm(Math.cos(a) * 1.6 + 7, Math.sin(a) * 1.6 + 7, R.int(1, 90) && 3, 2) + R.u(-0.03, 0.03); return new THREE.Vector2(Math.cos(a) * w * k * 0.62, Math.sin(a) * d * k * 0.62); }), g = new THREE.ShapeGeometry(new THREE.Shape(new THREE.SplineCurve([...pts, pts[0]]).getPoints(160)));
  const m = mat('gloss', color, { transparent: true, opacity, roughness: 0.03, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }); m.envMapIntensity = 1.5;
  const rim = mesh(g.clone(), mat('gloss', darker(color, 0.5), { transparent: true, opacity: opacity * 0.3, depthWrite: false }), [0, 0.03, 0], [-HALF, 0, 0]); rim.scale.setScalar(1.04); const out = group(rim, mesh(g, m, [0, 0.12, 0], [-HALF, 0, 0])); out.traverse((q) => { q.userData.mark = true; q.castShadow = false; }); return out;
}
export function powerStrip() { // lit switch, a charger with a green light
  const w = mat('plastic', '#efede8'), dark = mat('matte', '#1b1b1d'), g = group(box(30, 3, 5.4, w, [0, 1.5, 0], 0.7)); for (const x of [-8, -2, 4, 10]) for (const s of [-0.7, 0.7]) g.add(box(0.35, 0.1, 1, dark, [x + s, 3.02, 0], 0.03));
  g.add(box(2.6, 0.9, 2, mat('gloss', '#ff3b22', { emissive: new THREE.Color('#ff2a10'), emissiveIntensity: 2.6 }), [-12.6, 3.1, 0], 0.3), box(3.4, 4.4, 3.6, dark, [-2, 5, 0], 0.7), box(4, 4.6, 4, w, [10, 5.2, 0], 0.8), ball(0.45, mat('gloss', '#7dff8a', { emissive: new THREE.Color('#39ff55'), emissiveIntensity: 4 }), [10, 6, 2.05]), tube([[-15, 1.4, 0], [-22, 0.6, -3], [-34, 0.5, -10]], 0.45, w)); return g;
}

// ---------- the defects ----------
const other = { shoe: 'boot', top: 'pants', pants: 'top', dress: 'top', pan: 'pot', pot: 'pan', headphones: 'speaker', speaker: 'headphones', controller: 'headphones', toy: 'plush', plush: 'toy', book: 'board_game', tool: 'power_tool', power_tool: 'tool', watch: 'jewelry', jewelry: 'watch' };
export const size = (o) => new THREE.Box3().setFromObject(o, true).getSize(V());
const ground = (o) => { const b = new THREE.Box3().setFromObject(o, true); o.position.y -= b.min.y - 0.02; };

/** Detaches the part the builder offered and, unless it is to be missing, leaves it on the ground in front. */
function comeOff(st, p, R, lost) {
  const parts = p.userData.parts, d = size(p), big = Math.max(d.x, d.y, d.z); let part = parts.find((q) => q.sock) ?? parts[0];
  if (!part) { // nothing removable: a corner piece breaks off
    const h = spot(st, p, R, { size: 0.22 }); if (!h) return; const r = big * 0.075; st.behind(stick(p, h, r * 3, r * 3, canvas(256, 256, (g) => { poly(g, jag(R, 10, 200, 0.4).map(([x, y]) => [x / 2, y / 2])); g.fillStyle = '#14100d'; g.fill(); g.globalAlpha = 0.6; g.lineWidth = 4; g.strokeStyle = darker(st.spec.hex, 0.3); g.stroke(); })));
    if (!lost) { const s = blob([{ box: [0, 0, 0], s: [r, r * 0.35, r * 0.8], r: r * 0.2 }], mat('matte', st.spec.hex), { res: 22 }); s.position.set(d.x * 0.2, r * 0.36, d.z / 2 + r * 2.4); st.add(s); } return;
  }
  const { obj, sock, dir, r = 0.6, tilt, gone } = part, holder = p.userData.inner; p.updateWorldMatrix(true, true);
  const keep = obj.matrixWorld.clone(); obj.removeFromParent();
  if (sock) { // broken mount: dark hole, raw rim, two empty screw holes
    const s = group(cyl(r * 1.15, r * 1.15, r * 0.24, mat('matte', '#d8c7a4')), cyl(r * 0.86, r * 0.86, r * 0.3, mat('matte', '#0c0a09')), [-1, 1].map((k) => cyl(r * 0.24, r * 0.24, r * 0.3, mat('matte', '#0c0a09'), [k * r * 1.75, 0, 0])));
    s.quaternion.setFromUnitVectors(V(0, 1, 0), V(...dir).normalize()); s.position.set(...sock); let host = holder; while (host.children.length === 1 && host.children[0].isGroup) host = host.children[0]; (parts.host ?? host).add(s);
  }
  if (tilt) { p.rotation.z += 0.09; p.rotation.x += 0.05; ground(p); }
  if (!lost) {
    const g = group(); keep.decompose(obj.position, obj.quaternion, obj.scale); obj.position.set(0, 0, 0); g.add(obj); const e = size(g); if (e.y > Math.max(e.x, e.z) * 1.1 || e.x > d.x * 0.8) g.rotation.z = gone && e.y < 6 ? 0 : HALF * 0.97; g.rotation.y = R.u(-0.7, 0.7);
    st.add(g); g.updateWorldMatrix(true, true); const b = new THREE.Box3().setFromObject(g, true), c = b.getCenter(V()); const box0 = new THREE.Box3().setFromObject(p, true); g.position.x += -c.x + (dir?.[2] > 0.5 ? (box0.min.x + box0.max.x) / 2 + d.x * 0.5 + (b.max.x - b.min.x) * R.u(0.3, 0.5) : d.x * R.u(0.05, 0.3)); // beside an open front, not before it
    g.position.z += box0.max.z - b.min.z + big * 0.07; g.position.y -= b.min.y - 0.02;
    if (big > 6) for (let i = 0; i < 2; i++) { const k = clamp(big * 0.012, 0.2, 0.7); st.add(put(group(cyl(k * 1.9, k * 1.9, k * 0.8, mat('chrome', '#aaa')), cyl(k, k * 0.7, k * 5, mat('chrome', '#aaa'), [0, -k * 2.6, 0])), [-c.x * 0 + d.x * (-0.12 - 0.1 * i), k * 1.6, box0.max.z + big * (0.1 + 0.05 * i)], [HALF * 1.12, 0, R.u(0, 3)])); }
  }
}
/** A cover or sheet creased across one corner, which now stands up. */
function curl(p, R) {
  p.updateWorldMatrix(true, true); let best = null; for (const m of meshes(p)) { const b = new THREE.Box3().setFromObject(m, true), e = b.getSize(V()), s = e.x * e.z; if (!best || s > best.s) best = { s, b, e }; }
  const { b, e } = best, side = R.sign(), n = V(side, 0, 1).normalize(), corner = V(side > 0 ? b.max.x : b.min.x, 0, b.max.z), reach = Math.min(e.x, e.z) * 0.62, M = p.matrixWorld.clone(), I = M.clone().invert(), lift = 0.95, w = reach * 0.12, base = b.min.y;
  deform(p, (v) => { v.applyMatrix4(M); const t = v.clone().sub(corner).setY(0).dot(n) + reach; if (t > -w && v.x > b.min.x - 1 && v.x < b.max.x + 1 && v.z < b.max.z + 1) { const a = lift * clamp((t + w) / (2 * w)), u = v.y - base, s = Math.max(t, 0); v.addScaledVector(n, s * (Math.cos(a) - 1) - u * Math.sin(a)); v.y = base + u * Math.cos(a) + s * Math.sin(a); } v.applyMatrix4(I); }); ground(p);
}
function bend(p, R, family) {
  if (['book', 'stationery', 'board_game'].includes(family) && size(p).y < 0.4 * size(p).x) return curl(p, R);
  const paper = family === 'stationery';
  const d = size(p), tall = family === 'stroller' || d.y > 0.95 * Math.max(d.x, d.z), along = tall ? 'y' : d.x >= d.z ? 'x' : 'z', b = new THREE.Box3().setFromObject(p, true), L = d[along], at = b.min[along] + L * (paper ? 0.3 : 0.56), ang = tall ? (family === 'shelf' ? 0.32 : 0.55) : paper ? 0.75 : 0.5, s = tall ? R.sign() : 1, up = tall ? 'x' : 'y', base = tall ? (b.min.x + b.max.x) / 2 : b.min.y, w = L * 0.1;
  p.updateWorldMatrix(true, true); const inv = p.matrixWorld.clone(), back = inv.clone().invert();
  deform(p, (v) => { v.applyMatrix4(inv); const t = v[along] - at; if (t > -w) { const k = clamp((t + w) / (2 * w)), a = ang * k * s, u = v[up] - base; v[along] = at + (t < 0 ? t : t * Math.cos(a)) - u * Math.sin(a) * k; v[up] = base + u * Math.cos(a) + Math.max(0, t) * Math.sin(a); } v.applyMatrix4(back); });
  ground(p);
}
export function strands(p, h, R, hex, wire) {
  const g = group(), r = wire ?? h.reach * 0.05;
  if (wire) { // copper shows where the jacket is gone
    const { tangent, point } = h, copper = mat('metal', '#d07a3a', { roughness: 0.3 }), a = V(0, 1, 0).cross(tangent).normalize();
    for (const s of [1, -1]) for (let i = 0; i < 13; i++) { const o = a.clone().multiplyScalar(R.u(-1, 1)).add(V(0, R.u(0, 1.4), 0)), l = r * R.u(5, 11), from = point.clone().addScaledVector(tangent, -s * r * 6); g.add(tube([from, from.clone().addScaledVector(tangent, s * l * 0.5).addScaledVector(o, r * 0.8), from.clone().addScaledVector(tangent, s * l).addScaledVector(o, r * R.u(1, 4.5))].map((q) => [q.x, Math.max(q.y, 0.05), q.z]), r * 0.13, copper, { radial: 5, seg: 8 })); }
    return g;
  }
  const n = h.normal, a = Math.abs(n.y) > 0.8 ? V(1, 0, 0) : V(0, 1, 0).cross(n).normalize(), b = n.clone().cross(a).normalize(); for (let i = 0; i < 60; i++) { const x = R.u(-1, 1), from = h.point.clone().addScaledVector(a, x * h.reach * 1.1).addScaledVector(b, R.u(-0.12, 0.12) * h.reach), l = h.reach * R.u(0.4, 1.1), q = R.u(-0.5, 0.5); g.add(tube([[0, 0, 0], [0.5, 0.5, q], [1, 0.42, q * 1.6 + 0.35]].map(([t, u, s]) => { const z = from.clone().addScaledVector(b, -t * l).addScaledVector(n, u * l * 0.5 + 0.03 * h.reach).addScaledVector(a, s * l); return [z.x, z.y, z.z]; }), h.reach * R.u(0.005, 0.009), mat('fabric', R.pick([hex, lighter(hex, 0.22), darker(hex, 0.18)])), { radial: 5, seg: 10 })); } return g;
}
/** The thinnest long tube of the product, for frayed cables. */
function wireOf(p) { let best = null; for (const m of meshes(p)) { const q = m.geometry.parameters; if (m.geometry.type === 'TubeGeometry' && q.path.getLength() > 14 * q.radius * 2) { const s = q.path.getLength() / q.radius; if (!best || s > best.s) best = { s, m, path: q.path, r: q.radius }; } } return best; }

/** Where a mark matters most: the lit screen, the table top, the dial. */
function face(p, spec, e) {
  if (spec.family === 'screen') { const lit = meshes(p).find((m) => m.userData.print && m.material.emissiveMap); if (lit) return new THREE.Box3().setFromObject(lit, true).getCenter(V()); }
  return ['table', 'watch'].includes(spec.family) ? e.getCenter(V()).setY(e.max.y) : null;
}
/** The middle of a crib's front rail; the general search would pick the mattress behind the bars. */
function topRail(p, e) {
  const mid = e.getCenter(V()); let h = null;
  for (let y = e.max.y - 1; y > mid.y && !h; y -= 1.5) { rayer.set(V(mid.x, y, e.max.z + 30), V(0, 0, -1)); h = rayer.intersectObjects(meshes(p), false).find((q) => q.point.z > mid.z + 5); }
  return h && { point: h.point, normal: V(0, 0.35, 1).normalize(), object: h.object, reach: 8 };
}

/** Splits the triangles near a point until they are smaller than `edge`, so that the surface there can be shaped. */
function refine(m, at, far, edge) {
  const src = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(), names = Object.keys(src.attributes), wide = names.map((k) => src.attributes[k].itemSize), pos = names.indexOf('position'), off = wide.map((_, i) => wide.slice(0, i).reduce((a, b) => a + b, 0)), W = wide.reduce((a, b) => a + b, 0), M = m.matrixWorld, w = [V(), V(), V()], sphere = new THREE.Sphere(at, far), tri = new THREE.Triangle(), hit = V();
  const vert = (i) => { const r = new Float32Array(W); names.forEach((k, n) => { const a = src.attributes[k]; for (let c = 0; c < wide[n]; c++) r[off[n] + c] = a.array[i * wide[n] + c]; }); return r; }, mid = (a, b) => a.map((v, i) => (v + b[i]) / 2), done = [];
  let list = []; for (let i = 0; i < src.attributes.position.count; i += 3) list.push([vert(i), vert(i + 1), vert(i + 2)]);
  for (let pass = 0; pass < 9 && list.length; pass++) { const next = []; for (const t of list) { t.forEach((v, i) => w[i].fromArray(v, off[pos]).applyMatrix4(M)); const long = Math.max(w[0].distanceTo(w[1]), w[1].distanceTo(w[2]), w[2].distanceTo(w[0])); tri.set(...w).closestPointToPoint(at, hit); if (long < edge || hit.distanceTo(at) > sphere.radius || next.length > 90000) { done.push(t); continue; } const [a, b, c] = t, p = mid(a, b), q = mid(b, c), r = mid(c, a); next.push([a, p, r], [p, b, q], [r, q, c], [p, q, r]); } list = next; } done.push(...list);
  const out = new THREE.BufferGeometry(); names.forEach((k, n) => { const d = new Float32Array(done.length * 3 * wide[n]); let i = 0; for (const t of done) for (const v of t) for (let c = 0; c < wide[n]; c++) d[i++] = v[off[n] + c]; out.setAttribute(k, new THREE.BufferAttribute(d, wide[n])); }); m.geometry = out;
}
/** Two uneven runs of clear liquid, each ending in a drop. */
const drips = (R, col) => canvas(300, 512, (g) => {
  const c = hexRgb(col); for (const [x, w, l] of [[R.u(90, 120), R.u(40, 54), R.u(400, 480)], [R.u(180, 215), R.u(26, 40), R.u(220, 340)]]) {
    const sway = R.u(-16, 16), at = (t) => x + sway * Math.sin(t * 4), half = (t) => w * (t > 0.86 ? 0.42 * Math.sqrt(Math.max(0, 1 - ((t - 0.86) / 0.14) ** 2)) : 0.2 + 0.22 * t ** 3 + 0.04 * Math.sin(t * 17)), side = (k) => Array.from({ length: 41 }, (_, i) => [at(i / 40) + k * half(i / 40), 8 + (l * i) / 40]);
    poly(g, [...side(-1), ...side(1).reverse()]); g.fillStyle = `rgba(${c.map((v) => v * 0.6)},0.42)`; g.fill(); g.filter = 'blur(2px)'; g.strokeStyle = `rgba(${c.map((v) => v * 0.35)},0.4)`; g.lineWidth = 3; g.stroke(); g.strokeStyle = 'rgba(255,255,255,0.6)'; g.lineWidth = w * 0.09; g.beginPath(); for (let i = 26; i < 38; i++) g.lineTo(at(i / 40) - half(i / 40) * 0.4, 8 + (l * i) / 40); g.stroke(); g.filter = 'none';
  }
});
/** Grains that ran out of a split pack: a low heap against it and scattered bits. */
function spill(st, spec, b, w, R) {
  const t = spec.title, [hex, g] = /coffee|espresso|ethiopian|beans/i.test(t) ? ['#4a2f1f', /whole|beans/i.test(t) ? 0.5 : 0.16] : /flour|powder|collagen|creatine|formula|litter/i.test(t) ? ['#ece4d2', 0.18] : /plant food|potting/i.test(t) ? ['#54402e', 0.3] : /rice|quinoa|barley|oats/i.test(t) ? ['#e6d8b4', 0.28] : /candy/i.test(t) ? ['#c94f5a', 0.7] : /dog|cat|kitten|puppy|chews/i.test(t) ? ['#8a5a36', 0.6] : /tablets|vitamin|softgels|gummies/i.test(t) ? ['#d9b36a', 0.5] : ['#c39a62', 0.4];
  const x = b.min.x + (b.max.x - b.min.x) * R.u(0.6, 0.95), z = b.max.z + w * 0.12, r = w * 0.42, m = mat('matte', hex), geo = new THREE.IcosahedronGeometry(1, 1), n = Math.round(clamp(900 / (g * 3), 500, 1600)), grains = new THREE.InstancedMesh(geo, m, n), o = new THREE.Object3D(), low = g < 0.35 ? 1 : 0.8;
  st.behind(put(blob([{ ell: [0, 0, 0], s: [r * 0.85, r * 0.3 * low, r * 0.7] }, { ell: [r * 0.5, 0, r * 0.4], s: [r * 0.6, r * 0.16, r * 0.45], k: r * 0.2 }], m, { res: 40 }), [x, 0, z]));
  for (let i = 0; i < n; i++) { const a = R.u(0, 6.28), d = Math.abs(R.n()) * 0.75, h0 = Math.max(0, 1 - d / 0.85) * r * 0.3 * low, s = g * R.u(0.6, 1.1); o.position.set(x + Math.cos(a) * d * r * 1.15, h0 + s * 0.4, z + Math.sin(a) * d * r + (d > 1 ? r * 0.2 : 0)); o.rotation.set(R.u(0, 3), R.u(0, 3), 0); o.scale.set(s, s * 0.6, s * 0.8); o.updateMatrix(); grains.setMatrixAt(i, o.matrix); }
  grains.castShadow = grains.receiveShadow = true; grains.userData.mark = true; grains.frustumCulled = false; st.behind(grains);
}
/** Presses the surface itself in, with a crease across, and turns its normals along. */
function pushIn(p, h, R) {
  const r = h.reach * 1.05, x = V(1, 0, 0).applyQuaternion(facing(h.normal)).applyAxisAngle(h.normal, R.u(0, 3)), y = h.normal.clone().cross(x), s = R.int(1, 99), low = h.normal.y > 0.7 && h.point.y < h.reach * 0.6, deep = h.reach * (low ? -0.26 : 0.3); // the floor of a pan is knocked in from below
  const depth = (a, b) => { const d = Math.hypot(a, b * 1.25) / r + 0.22 * (fbm(a / r * 2 + 7, b / r * 2 + 7, s, 2) - 0.5), t = clamp(1.05 - d), k = Math.min(1, t * 2.1); return deep * (k * k * (3 - 2 * k) + 0.55 * Math.max(0, 1 - Math.abs(b / r - 0.12 * Math.sin(a / r * 3)) / 0.13) * Math.min(1, t * 2)); };
  for (const m of meshes(p)) { if (!new THREE.Box3().setFromObject(m).intersectsSphere(new THREE.Sphere(h.point, r))) continue; refine(m, h.point, r * 1.25, r * 0.07); const g = m.geometry.attributes, I = m.matrixWorld.clone().invert(), v = V(), n = V(), e = r * 0.03;
    for (let i = 0; i < g.position.count; i++) { v.fromBufferAttribute(g.position, i).applyMatrix4(m.matrixWorld).sub(h.point); const out = v.dot(h.normal), a = v.dot(x), b = v.dot(y); if (Math.hypot(a, b) > r * 1.25 || out < -r * 1.2) continue; const D = depth(a, b); if (!D) continue; n.fromBufferAttribute(g.normal, i).transformDirection(m.matrixWorld); const side = n.dot(h.normal); if (side < 0.05 && out < -r * 0.3) continue; if (Math.abs(side) > 0.05) n.multiplyScalar(Math.sign(side)).addScaledVector(x, (depth(a + e, b) - depth(a - e, b)) / (2 * e)).addScaledVector(y, (depth(a, b + e) - depth(a, b - e)) / (2 * e)).normalize().multiplyScalar(Math.sign(side)); v.addScaledVector(h.normal, -D).add(h.point).applyMatrix4(I); g.position.setXYZ(i, v.x, v.y, v.z); n.transformDirection(I); g.normal.setXYZ(i, n.x, n.y, n.z); }
    g.position.needsUpdate = g.normal.needsUpdate = true; }
}

/** Steel, aluminium and copper cookware does not crack, it dents. */
const METAL = /steel|alumin|copper/i, dents = (s) => ['pan', 'pot', 'baking_tin', 'kettle'].includes(s.family) && METAL.test(s.title) && !/cast iron|enamel/i.test(s.title);

export function applyDefect(st, p, kind, R) {
  if (kind === 'crack' && dents(st.spec)) kind = 'dent';
  const spec = st.spec, soft = SOFT.has(spec.family), big = Math.max(...size(p).toArray());
  const mark = (el, k, ratio = 1, o = {}) => { const h = o.at ?? spot(st, p, R, { size: k * 1.1, ...o }) ?? spot(st, p, R, { size: k * 0.6, ...o, any: true }); if (!h) throw new Error(`no visible place for ${kind} on ${spec.family}`); const w = h.reach * 2.1; st.behind(stick(p, h, w, w * ratio, typeof el === 'function' ? el(h) : el, o)); if (!st.lastMark) { st.lastMark = h.point.clone(); st.markSize = h.reach; } return h; };
  switch (kind) {
    case 'crack': { const e = new THREE.Box3().setFromObject(p, true), rail = spec.family === 'crib' ? topRail(p, e) : null, glassy = ['screen', 'gadget', 'aquarium', 'watch'].includes(spec.family), h = mark((q) => drawCrack(R, glassy ? '#101010' : under(q, spec), glassy), 0.62, 1, { roll: R.u(-0.8, 0.8), kind: 'matte', at: rail, want: face(p, spec, e) }); if (!glassy && !rail) for (let i = 0; i < 3; i++) { const r = h.reach * R.u(0.07, 0.17), s = blob([{ box: [0, 0, 0], s: [r, r * 0.3, r * 0.8], r: r * 0.08, rot: [0, R.u(0, 3), R.u(-0.2, 0.2)] }], mat('ceramic', under(h, spec)), { res: 14 }), b = new THREE.Box3().setFromObject(p, true); st.add(put(s, [h.point.x + R.u(-0.8, 0.8) * h.reach, r * 0.35, b.max.z + h.reach * R.u(0.15, 0.6)])); } break; }
    case 'scratch': { const e = new THREE.Box3().setFromObject(p, true); mark((q) => drawScratch(R, under(q, spec)), 0.62, 1, { roll: R.u(-0.7, 0.7), want: face(p, spec, e) }); break; }
    case 'stain': mark((q) => drawStain(R, under(q, spec)), 0.6, 1, { roll: R.u(0, 6), kind: soft ? 'fabric' : 'gloss' }); break;
    case 'tear': { const h = mark((q) => drawTear(R, under(q, spec), soft), 0.6, 0.5, { roll: R.u(-0.6, 0.6) }); if (soft) st.behind(strands(p, { ...h, reach: h.reach * 0.6 }, R, spec.hex)); break; }
    case 'mold': for (const k of [0.62, 0.4, 0.34]) mark(drawMold(R), k, 1, { roll: R.u(0, 6) }); break;
    case 'dent': { const h = spot(st, p, R, { size: spec.family === 'blender' ? 0.32 : 0.62 }) ?? spot(st, p, R, { size: 0.4, any: true }); st.lastMark = h.point.clone(); st.markSize = h.reach; pushIn(p, h, R); break; }
    case 'peeling': {
      const h = mark((q) => drawPeel(R, under(q, spec)), 0.62, 1, { roll: R.u(0, 6) }), hex = under(h, spec), eye = new THREE.Object3D(); eye.position.copy(h.point); eye.lookAt(h.point.clone().add(h.normal));
      for (let i = 0; i < 4; i++) { const w = h.reach * R.u(0.45, 0.75), l = h.reach * R.u(0.5, 0.8), g = new THREE.PlaneGeometry(w, l, 8, 14), q = g.attributes.position; for (let k = 0; k < q.count; k++) { const t = q.getY(k) / l + 0.5, a = t * 2.5, rad = l / 2.5, taper = 1 - 0.55 * t * t + 0.1 * Math.sin(q.getX(k) * 9 / w); q.setXYZ(k, q.getX(k) * taper, Math.sin(a) * rad, (1 - Math.cos(a)) * rad); } g.computeVertexNormals(); const f = mesh(g, mat(h.object.material.userData.kind ?? 'plastic', hex, { side: THREE.DoubleSide })), hold = group(put(f, [0, -h.reach * 0.78, 0.02 * h.reach])); hold.rotation.z = i * 1.57 + R.u(-0.4, 0.4); const o = group(hold); o.position.copy(eye.position); o.quaternion.copy(eye.quaternion); o.userData.mark = true; st.behind(o); } break;
    }
    case 'broken_zip': {
      const el = canvas(900, 300, (g) => { const hex = spec.hex, top = [], low = []; for (let i = 0; i <= 60; i++) { const t = i / 60, o = 16 + 74 * Math.sin(clamp((t - 0.14) / 0.72) * Math.PI) ** 0.8; top.push([t * 900, 150 - o]); low.push([t * 900, 150 + o]); } const tape0 = lum(hex) > 0.3 ? darker(hex, 0.45) : lighter(hex, 0.35); poly(g, [...top.map(([x, y]) => [x, y - 46]), ...low.map(([x, y]) => [x, y + 46]).reverse()]); g.fillStyle = tape0; g.fill(); poly(g, [...top, ...[...low].reverse()]); g.fillStyle = '#0a0807'; g.fill(); for (const [side, s] of [[top, 1], [low, -1]]) for (let i = 0; i < 60; i += 1) { if (i > 24 && i < 33 && s > 0) continue; const [x, y] = side[i]; g.fillStyle = '#e2ded2'; g.fillRect(x + (s > 0 ? 0 : 7), y - 9, 8, 18); g.fillStyle = '#55524a'; g.fillRect(x + (s > 0 ? 8 : 15), y - 7, 2, 14); } });
      const h = mark(el, 0.72, 1 / 3, { roll: ['coat', 'pants', 'dress', 'top'].includes(spec.family) ? HALF + p.rotation.y : spec.family === 'boot' ? HALF : R.u(-0.2, 0.2), want: ['coat', 'boot', 'tent', 'backpack', 'suitcase', 'pants', 'dress', 'top'].includes(spec.family) ? zipAt(p, spec.family) : null }), k = h.reach * 0.13, pull = group(box(k * 1.5, k * 0.5, k * 1.9, mat('metal', '#cfcac0'), null, k * 0.15), ring(k * 0.55, k * 0.13, mat('metal', '#cfcac0'), [0, 0.1 * k, k * 1.6], [HALF, 0, 0]), box(k * 0.8, k * 0.18, k * 2.6, mat('metal', '#cfcac0'), [0, 0.1 * k, k * 3.2], k * 0.08)); const b = new THREE.Box3().setFromObject(p, true); st.add(put(pull, [h.point.x + h.reach * 0.6, FLAT_Y(h, b) + k * 0.4, FLAT_Y(h, b) > 0.5 ? h.point.z + h.reach * 0.85 : b.max.z + k * 5], [0, R.u(-1, 1), 0])); break;
    }
    case 'frayed': {
      const w = ['cable', 'headphones', 'leash', 'hose', 'kettle', 'lamp', 'speaker', 'coffee_machine', 'blender', 'appliance_box', 'screen'].includes(spec.family) ? wireOf(p) : null;
      if (w && spec.family !== 'headphones') { let bestT = 0.5, d0 = 1e9; for (let t = 0.12; t < 0.9; t += 0.04) { const q = w.path.getPointAt(t).applyMatrix4(w.m.matrixWorld), s = q.clone().project(st.camera), e = Math.hypot(s.x, s.y) - q.y * 0.02; rayer.setFromCamera(new THREE.Vector2(s.x, s.y), st.camera); const f = rayer.intersectObjects(meshes(p), false)[0]; if (f && f.point.distanceTo(q) < w.r * 3 && e < d0) { d0 = e; bestT = t; } } const point = w.path.getPointAt(bestT).applyMatrix4(w.m.matrixWorld), tangent = w.path.getTangentAt(bestT).transformDirection(w.m.matrixWorld), wide = Math.max(w.r, big * 0.012); st.behind(strands(p, { point, tangent }, R, spec.hex, wide)); st.behind(put(rod(point.clone().addScaledVector(tangent, -wide * 6).toArray(), point.clone().addScaledVector(tangent, wide * 6).toArray(), wide * 0.75, mat('metal', '#d07a3a')), null)); for (const s of [1, -1]) st.behind(rod(point.clone().addScaledVector(tangent, s * wide * 5.4).toArray(), point.clone().addScaledVector(tangent, s * wide * 7.4).toArray(), wide * 1.35, mat('rubber', darker(spec.hex, 0.45)))); st.near = { point, size: big * 0.3 }; }
      else { const e = new THREE.Box3().setFromObject(p, true), hem = V(mix(e.min.x, e.max.x, 0.5), e.max.y, mix(e.min.z, e.max.z, 0.88)), h = mark((q) => drawFray(R, under(q, spec)), 0.6, 0.6, { roll: R.u(-0.2, 0.2), kind: 'fabric', want: hem }); st.behind(strands(p, h, R, spec.hex), strands(p, { ...h, point: h.point.clone().addScaledVector(h.normal, 0.02) }, R, spec.hex)); } break;
    }
    case 'loose_part': comeOff(st, p, R, false); break;
    case 'missing_part': comeOff(st, p, R, true); break;
    case 'bent': bend(p, R, spec.family); break;
    case 'leak': {
      const f = spec.family, t = spec.title, pack = ['bottle', 'jar', 'tube', 'can', 'pouch', 'paint_craft', 'baby_bottle', 'box_pack'].includes(f), d = size(p), b = new THREE.Box3().setFromObject(p, true), w = Math.max(d.x, d.z);
      const dry = f === 'bag_of_food' || (f === 'pouch' && !/puree/i.test(t)) || (f === 'can' && /powder|coffee|creatine|collagen|peptide|formula|flakes/i.test(t)) || (f === 'jar' && /tablets|chews|gummies|softgels|pretzel|vitamin|rub\b/i.test(t)) || (f === 'box_pack' && !/conditioner|wash|drops|pods|sampler|treatment|wipes|compact/i.test(t)) || f === 'cat_litter';
      if (dry) { spill(st, spec, b, w, R); break; }
      const col = pack ? (f === 'baby_bottle' ? '#f2efe4' : blend(spec.hex, '#c98f3a', 0.35)) : '#46606e', h = spot(st, p, R, { size: 0.5, want: V(b.max.x * 0.2, b.min.y + d.y * 0.35, b.max.z) }); if (pack && h && Math.abs(h.normal.y) < 0.7) st.behind(stick(p, h, h.reach * 1.5, Math.min(d.y * 0.7, h.reach * 2.4), drips(R, col), { kind: 'gloss', extra: { roughness: 0.04 } }));
      st.behind(put(puddle(R, w * 1.55 + 7, Math.max(d.z, w * 0.5) * 1.3 + 7, col, pack ? 0.55 : 0.46), [w * 0.12, 0, d.z * 0.42 + 1.5])); for (let i = 0; i < 6; i++) st.behind(put(puddle(R, w * R.u(0.05, 0.14) + 0.4, w * R.u(0.05, 0.12) + 0.4, col, pack ? 0.55 : 0.42), [w * R.u(-0.9, 1), 0, d.z * 0.6 + w * R.u(0.6, 1)])); break;
    }
    default: throw new Error(`unknown defect ${kind}`);
  }
}
const zipAt = (p, family) => { const b = new THREE.Box3().setFromObject(p, true), c = b.getCenter(V()); return ['coat', 'top'].includes(family) ? c.setY(b.max.y) : ['pants', 'dress'].includes(family) ? V(c.x, b.max.y, mix(b.min.z, b.max.z, family === 'pants' ? 0.1 : 0.2)) : family === 'boot' ? V(b.min.x + (b.max.x - b.min.x) * 0.3, mix(b.min.y, b.max.y, 0.68), b.max.z) : V(c.x, mix(b.min.y, b.max.y, 0.62), b.max.z); };
const FLAT_Y = (h, b) => (Math.abs(h.normal.y) > 0.75 ? h.point.y : b.min.y);
export { other, carton, packArt };
