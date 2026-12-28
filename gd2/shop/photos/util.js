// Shared kit: seeded randomness, procedural textures, materials and geometry helpers. All lengths are centimetres.
import * as THREE from './vendor/three.module.js';

export { THREE };

// ---------- randomness ----------
export function hash(text) {
  let h = 2166136261;
  for (const ch of String(text)) h = Math.imul(h ^ ch.codePointAt(0), 16777619);
  h ^= h >>> 15; h = Math.imul(h, 2246822507); h ^= h >>> 13;
  return h >>> 0;
}

export function rng(seed) {
  let a = typeof seed === 'number' ? seed >>> 0 : hash(seed);
  const r = () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const R = {
    r, u: (lo, hi) => lo + (hi - lo) * r(), int: (lo, hi) => lo + Math.floor(r() * (hi - lo + 1)),
    pick: (list) => list[Math.floor(r() * list.length)], chance: (p) => r() < p, sign: () => (r() < 0.5 ? -1 : 1),
    n: () => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(6.283185 * r()),
    sub: (name) => rng(hash(`${seed}/${name}`)),
  };
  return R;
}

const lattice = (x, y, s) => {
  let h = Math.imul(x, 374761393) ^ Math.imul(y, 668265263) ^ Math.imul(s, 1274126177);
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
};
const wrap = (i, p) => ((i % p) + p) % p;

/** Value noise in 0..1 that repeats every `px`, `py` lattice cells. */
export function noise(x, y, s = 0, px = 1 << 20, py = px) {
  const ix = Math.floor(x), iy = Math.floor(y);
  let fx = x - ix, fy = y - iy;
  fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
  const x0 = wrap(ix, px), x1 = wrap(ix + 1, px), y0 = wrap(iy, py), y1 = wrap(iy + 1, py);
  const a = lattice(x0, y0, s), b = lattice(x1, y0, s), c = lattice(x0, y1, s), d = lattice(x1, y1, s);
  return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
}
export function fbm(x, y, s = 0, oct = 4, p = 1 << 16, q = p) {
  let v = 0, amp = 0.5, sum = 0;
  for (let i = 0; i < oct; i++) {
    v += amp * noise(x, y, s + i * 17, p, q); sum += amp;
    x *= 2; y *= 2; p *= 2; q *= 2; amp *= 0.5;
  }
  return v / sum;
}

// ---------- colour ----------
export const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v));
export const mix = (a, b, t) => a + (b - a) * t;
export const hexRgb = (hex) => { const n = parseInt(hex.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
export const rgbHex = (c) => '#' + c.map((v) => Math.round(clamp(v, 0, 255)).toString(16).padStart(2, '0')).join('');
export const blend = (a, b, t) => rgbHex(hexRgb(a).map((v, i) => mix(v, hexRgb(b)[i], t)));
export const lum = (hex) => { const [r, g, b] = hexRgb(hex); return (0.3 * r + 0.59 * g + 0.11 * b) / 255; };
export const darker = (hex, t = 0.3) => blend(hex, '#000000', t);
export const lighter = (hex, t = 0.3) => blend(hex, '#ffffff', t);
export const contrast = (hex, dark = '#1c1c1e', light = '#f4f2ec') => (lum(hex) > 0.5 ? dark : light);

// ---------- canvases and textures ----------
export function canvas(w, h, draw) {
  const el = document.createElement('canvas');
  el.width = Math.round(w); el.height = Math.round(h);
  const g = el.getContext('2d', { willReadFrequently: true });
  if (draw) draw(g, el.width, el.height);
  return el;
}
export function texture(el, { srgb = true, repeat = null } = {}) {
  const t = new THREE.CanvasTexture(el);
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}

const cache = new Map();
export function cached(key, make) {
  if (!cache.has(key)) { const v = make(); cache.set(key, v); return v; }
  return cache.get(key);
}

/** Colour and normal map from one function (u, v in 0..1) -> [r, g, b, height]. Cached: they are reused by many photos. */
export function pixelTexture(key, size, tile, strength, fn) {
  return cached(`px/${key}`, () => {
    const rgb = new Uint8ClampedArray(size * size * 4), height = new Float32Array(size * size);
    for (let y = 0, i = 0; y < size; y++) for (let x = 0; x < size; x++, i++) {
      const p = fn(x / size, y / size);
      rgb[i * 4] = p[0]; rgb[i * 4 + 1] = p[1]; rgb[i * 4 + 2] = p[2]; rgb[i * 4 + 3] = 255;
      height[i] = p[3];
    }
    const color = canvas(size, size, (g) => g.putImageData(new ImageData(rgb, size, size), 0, 0));
    return {
      map: texture(color, { repeat: [1 / tile, 1 / tile] }),
      normalMap: texture(normalCanvas(height, size, size, strength), { srgb: false, repeat: [1 / tile, 1 / tile] }),
    };
  });
}
export function normalCanvas(height, w, h, strength) {
  const out = new Uint8ClampedArray(w * h * 4);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) {
    const dx = (height[y * w + ((x + 1) % w)] - height[y * w + ((x + w - 1) % w)]) * strength;
    const dy = (height[((y + 1) % h) * w + x] - height[((y + h - 1) % h) * w + x]) * strength;
    const l = 1 / Math.hypot(dx, dy, 1);
    out[i * 4] = 127.5 - dx * l * 127.5; out[i * 4 + 1] = 127.5 + dy * l * 127.5; out[i * 4 + 2] = 127.5 + l * 127.5; out[i * 4 + 3] = 255;
  }
  return canvas(w, h, (g) => g.putImageData(new ImageData(out, w, h), 0, 0));
}

const NORMALS = {
  weave: [256, 4, 1.6, (u, v) => { const a = Math.sin(u * 201.06) * 0.5 + 0.5, b = Math.sin(v * 201.06) * 0.5 + 0.5; return ((Math.floor(u * 32) + Math.floor(v * 32)) % 2 ? a : b) + 0.6 * fbm(u * 8, v * 8, 3, 3, 8); }],
  knit: [256, 6, 3.5, (u, v) => { const c = (u * 16) % 1, s = Math.abs(c - 0.5) * 2; return Math.abs(Math.sin((v * 16 + s * 0.6) * Math.PI)) * (1 - s * s * 0.7) + 0.3 * fbm(u * 12, v * 12, 5, 2, 12); }],
  leather: [256, 3.2, 1.5, (u, v) => { const n = fbm(u * 24, v * 24, 9, 3, 24); return 1 - Math.abs(n - 0.5) * 3 + 0.3 * fbm(u * 6, v * 6, 2, 2, 6); }],
  fleece: [256, 7, 5, (u, v) => fbm(u * 30, v * 30, 21, 3, 30)],
  plastic: [256, 3, 0.18, (u, v) => fbm(u * 60, v * 60, 31, 2, 60)],
  brushed: [256, 12, 0.6, (u, v) => fbm(u * 3, v * 128, 41, 2, 3, 128)],
  cardboard: [256, 20, 0.8, (u, v) => 0.5 * fbm(u * 24, v * 24, 51, 3, 24, 24) + 0.06 * Math.sin(u * 150.8)],
  hammered: [256, 14, 2, (u, v) => fbm(u * 9, v * 9, 61, 2, 9)],
  cord: [128, 2, 2, (u, v) => Math.sin(u * 25.13) * 0.6 + Math.sin((u + v) * 50.3) * 0.4],
};
export function bump(kind) {
  const [size, tile, strength, fn] = NORMALS[kind];
  return cached(`bump/${kind}`, () => {
    const h = new Float32Array(size * size);
    for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) h[y * size + x] = fn(x / size, y / size);
    return texture(normalCanvas(h, size, size, strength), { srgb: false, repeat: [1 / tile, 1 / tile] });
  });
}

// ---------- materials ----------
const KINDS = {
  fabric: { roughness: 0.92, bump: 'weave', sheen: 0.25 }, knit: { roughness: 0.96, bump: 'knit', sheen: 0.3 },
  fleece: { roughness: 1, bump: 'fleece', sheen: 0.4 }, leather: { roughness: 0.52, bump: 'leather' }, satin: { roughness: 0.42, sheen: 0.4 },
  plastic: { roughness: 0.42, bump: 'plastic' }, gloss: { roughness: 0.16 }, matte: { roughness: 0.75, bump: 'plastic' }, rubber: { roughness: 0.82, bump: 'plastic' },
  ceramic: { roughness: 0.14, env: 0.7 }, metal: { roughness: 0.26, metalness: 1, bump: 'brushed', env: 1.15 }, chrome: { roughness: 0.08, metalness: 1, env: 1.2 },
  enamel: { roughness: 0.22, env: 0.7 }, paper: { roughness: 0.9 }, cardboard: { roughness: 0.92, bump: 'cardboard' }, skin: { roughness: 0.62 },
  gold: { roughness: 0.2, metalness: 1, env: 1.3 }, foil: { roughness: 0.3, metalness: 0.35, env: 1 }, hammered: { roughness: 0.3, metalness: 1, bump: 'hammered', env: 1.1 },
  glass: { roughness: 0.04, env: 1.2 }, wood: { roughness: 0.55 },
};
export const envState = { map: null };
export function mat(kind, color = '#888888', extra = {}) {
  const { bump: b, env = 0.22, sheen = 0, ...rest } = KINDS[kind];
  const Type = sheen ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial;
  const m = new Type({ color, ...rest, ...extra });
  if (sheen) { m.sheen = sheen; m.sheenRoughness = 0.6; m.sheenColor = new THREE.Color(lighter(color, 0.4)); }
  if (b && !extra.normalMap) { m.normalMap = bump(b); m.normalScale.setScalar(extra.bumpScale ?? 0.7); }
  m.envMap = envState.map; m.envMapIntensity = env;
  if (kind === 'glass') { m.transparent = true; m.opacity = extra.opacity ?? 0.32; m.depthWrite = false; }
  if (kind === 'wood' && !extra.map) { const t = woodGrain(color); m.map = t.map; m.color.set('#ffffff'); }
  m.userData = { kind, base: color };
  return m;
}
/** 1 for wood tones, 0 for painted colours: paint hides the grain. */
const woody = (hex) => { const [r, g, b] = hexRgb(hex); return r >= g && g >= b && r - b > 25 && r - b < 130 && g - b > 8 ? 1 : 0; };
export function woodGrain(hex) {
  const c = hexRgb(hex);
  return pixelTexture(`grain/${hex}`, 384, 45, 1, (u, v) => {
    const bend = fbm(u * 2, v * 3, 5, 2, 2, 3) * 1.1, ring = Math.abs(Math.sin((v * 26 + bend * 5) * Math.PI)), dye = 0.35 + 0.65 * woody(hex);
    const fine = fbm(u * 6, v * 90, 8, 3, 6, 90), k = 0.93 + dye * (-0.17 + 0.13 * ring + 0.24 * (fine - 0.3));
    return [c[0] * k, c[1] * k * 0.985, c[2] * k * 0.96, fine];
  });
}

// ---------- geometry ----------
const V = (x, y, z) => new THREE.Vector3(x, y, z);
export { V };

/** Texture coordinates in centimetres, projected along the dominant axis of the normal. */
export function boxUV(geo) {
  const p = geo.attributes.position, n = geo.attributes.normal, uv = new Float32Array(p.count * 2);
  for (let i = 0; i < p.count; i++) {
    const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i));
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const q = ay >= ax && ay >= az ? [x, z] : ax >= az ? [z, y] : [x, y];
    uv[i * 2] = q[0]; uv[i * 2 + 1] = q[1];
  }
  geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  return geo;
}
export function mesh(geo, material, pos = null, rot = null) {
  const m = new THREE.Mesh(geo, material);
  m.castShadow = m.receiveShadow = true;
  if (pos) m.position.set(...pos);
  if (rot) m.rotation.set(...rot);
  return m;
}
export function boxGeo(w, h, d, r = 0.3, seg = 6) {
  r = Math.min(r, w / 2, h / 2, d / 2) * 0.999;
  const geo = new THREE.BoxGeometry(1, 1, 1, seg + 4, seg + 4, seg + 4), p = geo.attributes.position, n = geo.attributes.normal;
  const inner = [w / 2 - r, h / 2 - r, d / 2 - r], full = [w / 2, h / 2, d / 2], v = V(), q = V();
  const N = seg + 4;
  const spread = (t, i) => { // two extra rings inside each rounded edge
    const k = Math.round((t + 0.5) * N), R = full[i], I = inner[i];
    if (k <= 2) return [-R, -R + r * 0.35, -I][k];
    if (k >= N - 2) return [R, R - r * 0.35, I][N - k];
    return -I + (2 * I * (k - 2)) / (N - 4);
  };
  for (let i = 0; i < p.count; i++) {
    v.set(spread(p.getX(i), 0), spread(p.getY(i), 1), spread(p.getZ(i), 2));
    q.set(clamp(v.x, -inner[0], inner[0]), clamp(v.y, -inner[1], inner[1]), clamp(v.z, -inner[2], inner[2]));
    const o = v.clone().sub(q);
    if (o.lengthSq() > 1e-9) { o.normalize(); n.setXYZ(i, o.x, o.y, o.z); v.copy(q).addScaledVector(o, r); }
    p.setXYZ(i, v.x, v.y, v.z);
  }
  return boxUV(geo);
}
export const box = (w, h, d, material, pos, r = 0.3, rot = null, seg = 6) => mesh(boxGeo(w, h, d, r, seg), material, pos, rot);
export const cyl = (r1, r2, h, material, pos, rot = null, seg = 40, open = false) => {
  const g = new THREE.CylinderGeometry(r1, r2, h, seg, 6, open); return mesh(boxUV(g), material, pos, rot);
};
export const ball = (r, material, pos, scale = null) => {
  const g = new THREE.SphereGeometry(r, 36, 24); if (scale) { g.scale(...scale); g.computeVertexNormals(); } return mesh(boxUV(g), material, pos);
};
/** Body of revolution from [radius, y] pairs, smoothed unless `sharp`. */
export function lathe(points, material, pos = null, { sharp = false, seg = 56 } = {}) {
  let pts = points.map(([r, y]) => new THREE.Vector2(Math.max(r, 0.001), y));
  if (!sharp) pts = new THREE.CatmullRomCurve3(pts.map((p) => V(p.x, p.y, 0)), false, 'catmullrom', 0.15).getPoints(points.length * 6).map((p) => new THREE.Vector2(Math.max(p.x, 0.001), p.y));
  const g = new THREE.LatheGeometry(pts, seg);
  const m = mesh(boxUV(g), material, pos); m.material.side = THREE.DoubleSide; return m;
}
export function tube(points, r, material, { closed = false, seg = null, radial = 10, pos = null } = {}) {
  const curve = new THREE.CatmullRomCurve3(points.map((p) => V(...p)), closed, 'catmullrom', 0.5);
  return mesh(boxUV(new THREE.TubeGeometry(curve, seg ?? points.length * 10, r, radial, closed)), material, pos);
}
export function rod(a, b, r, material, r2 = r) {
  const A = V(...a), B = V(...b), d = B.clone().sub(A), len = d.length();
  const m = cyl(r2, r, len, material, null, null, 18);
  m.position.copy(A).addScaledVector(d, 0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize());
  return m;
}
export function extrude(points, depth, material, { bevel = 0.2, pos = null, rot = null, holes = [], smooth = false } = {}) {
  const shape = smooth ? new THREE.Shape(new THREE.SplineCurve(points.map((p) => new THREE.Vector2(...p))).getPoints(points.length * 8)) : new THREE.Shape(points.map((p) => new THREE.Vector2(...p)));
  for (const h of holes) shape.holes.push(new THREE.Path(h.map((p) => new THREE.Vector2(...p))));
  const g = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: bevel > 0, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 3, curveSegments: 12 });
  g.translate(0, 0, -depth / 2); return mesh(boxUV(g), material, pos, rot);
}
export const ring = (R, r, material, pos, rot = null) => mesh(boxUV(new THREE.TorusGeometry(R, r, 14, 56)), material, pos, rot);
/** A printed surface. `draw(g, w, h)` works in pixels; `ppc` is pixels per centimetre. */
export function print(w, h, ppc, draw, { pos = null, rot = null, kind = 'paper', glow = 0, alpha = false } = {}) {
  const t = texture(canvas(Math.max(8, w * ppc), Math.max(8, h * ppc), draw));
  const m = mat(kind, '#ffffff', { map: t, ...(alpha ? { transparent: true, alphaTest: 0.3 } : {}) });
  if (glow) { m.emissive = new THREE.Color('#ffffff'); m.emissiveMap = t; m.emissiveIntensity = glow; }
  m.polygonOffset = true; m.polygonOffsetFactor = -1; m.polygonOffsetUnits = -1;
  const out = mesh(new THREE.PlaneGeometry(w, h), m, pos, rot); out.castShadow = false; out.userData.print = true; return out;
}
/** Printed band round a cylinder; the middle of the drawing faces +z. */
export function wrapLabel(r, h, arc, ppc, draw, pos, { r2 = r, alpha = false } = {}) {
  const t = texture(canvas(r * arc * ppc, h * ppc, draw));
  const g = new THREE.CylinderGeometry(r2 + 0.05, r + 0.05, h, 48, 1, true, -arc / 2, arc);
  const m = mesh(g, mat('paper', '#ffffff', { map: t, side: THREE.DoubleSide, ...(alpha ? { transparent: true, alphaTest: 0.3 } : {}) }), pos); m.castShadow = false; m.userData.print = true; return m;
}
const plain = THREE.Object3D.prototype.add;
THREE.Object3D.prototype.add = function add(...items) { for (const i of items.flat(Infinity)) if (i) plain.call(this, i); return this; }; // takes nested lists and gaps
export function group(...items) { return new THREE.Group().add(items); }
export function put(obj, pos, rot = null, scale = null) {
  if (pos) obj.position.set(...pos); if (rot) obj.rotation.set(...rot); if (scale) obj.scale.setScalar(scale); return obj;
}

/** Bends every vertex of an object, in its own coordinates. Works because the helpers above subdivide their faces. */
export function deform(obj, fn) {
  obj.updateWorldMatrix(true, true);
  const root = obj.matrixWorld.clone().invert(), v = V();
  obj.traverse((m) => {
    if (!m.isMesh) return;
    const M = root.clone().multiply(m.matrixWorld), I = M.clone().invert();
    m.geometry = m.geometry.clone();
    const p = m.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(M); fn(v, i); v.applyMatrix4(I); p.setXYZ(i, v.x, v.y, v.z); }
    p.needsUpdate = true; m.geometry.computeVertexNormals();
  });
}

// ---------- soft shapes from distance fields ----------
/** Primitives: {cap:[a,b], r, r2} {ell:c, s:[x,y,z], rot} {box:c, s, r, rot}; `sub` cuts away; `col` colours; `k` blends. */
export function blob(prims, material, { k = 1, res = 56, pos = null, rot = null, colors = false } = {}) {
  const list = prims.map((p) => {
    const q = { ...p, k: p.k ?? k };
    if (p.rot) q.inv = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...p.rot)).invert().elements;
    if (p.col) q.rgb = new THREE.Color(p.col);
    return q;
  });
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (const p of list) if (!p.sub) {
    const pts = p.cap ? p.cap : [p.ell ?? p.box], rad = p.cap ? [Math.max(p.r, p.r2 ?? p.r)] : p.rot ? [Math.hypot(...p.s)] : p.s;
    for (const c of pts) for (let i = 0; i < 3; i++) { const e = rad[i % rad.length]; lo[i] = Math.min(lo[i], c[i] - e); hi[i] = Math.max(hi[i], c[i] + e); }
  }
  const step = Math.max(...hi.map((h, i) => h - lo[i])) / res, pad = step * 2.5;
  const one = (p, x, y, z) => {
    if (p.cap) {
      const [a, b] = p.cap, bx = b[0] - a[0], by = b[1] - a[1], bz = b[2] - a[2], px = x - a[0], py = y - a[1], pz = z - a[2];
      const t = clamp((px * bx + py * by + pz * bz) / (bx * bx + by * by + bz * bz || 1));
      return Math.hypot(px - bx * t, py - by * t, pz - bz * t) - mix(p.r, p.r2 ?? p.r, t);
    }
    const c = p.ell ?? p.box; let dx = x - c[0], dy = y - c[1], dz = z - c[2];
    if (p.inv) { const e = p.inv, a = dx, b = dy, d = dz; dx = e[0] * a + e[4] * b + e[8] * d; dy = e[1] * a + e[5] * b + e[9] * d; dz = e[2] * a + e[6] * b + e[10] * d; }
    if (p.ell) {
      const s = p.s, k0 = Math.hypot(dx / s[0], dy / s[1], dz / s[2]), k1 = Math.hypot(dx / (s[0] * s[0]), dy / (s[1] * s[1]), dz / (s[2] * s[2]));
      return k1 < 1e-9 ? -Math.min(...s) : (k0 * (k0 - 1)) / k1;
    }
    const r = p.r ?? 0, qx = Math.abs(dx) - p.s[0] + r, qy = Math.abs(dy) - p.s[1] + r, qz = Math.abs(dz) - p.s[2] + r;
    return Math.hypot(Math.max(qx, 0), Math.max(qy, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qy, qz), 0) - r;
  };
  const field = (x, y, z) => {
    let d = 1e9;
    for (const p of list) {
      const e = one(p, x, y, z), kk = p.k;
      if (p.sub) { const h = clamp(0.5 - (0.5 * (d + e)) / kk); d = mix(d, -e, h) + kk * h * (1 - h); }
      else if (d > 1e8) d = e;
      else { const h = clamp(0.5 + (0.5 * (e - d)) / kk); d = mix(e, d, h) - kk * h * (1 - h); }
    }
    return d;
  };
  const N = [0, 1, 2].map((i) => Math.ceil((hi[i] - lo[i] + 2 * pad) / step) + 1), at = (i, j, l) => i + N[0] * (j + N[1] * l);
  const X = (i) => lo[0] - pad + i * step, Y = (j) => lo[1] - pad + j * step, Z = (l) => lo[2] - pad + l * step;
  const val = new Float32Array(N[0] * N[1] * N[2]);
  for (let l = 0; l < N[2]; l++) for (let j = 0; j < N[1]; j++) for (let i = 0; i < N[0]; i++) val[at(i, j, l)] = field(X(i), Y(j), Z(l));
  const cell = new Int32Array(val.length).fill(-1), P = [], C = [], idx = [];
  for (let l = 0; l < N[2] - 1; l++) for (let j = 0; j < N[1] - 1; j++) for (let i = 0; i < N[0] - 1; i++) {
    let n = 0, sx = 0, sy = 0, sz = 0;
    const edge = (a, b, c, d, e, f) => {
      const u = val[at(i + a, j + b, l + c)], w = val[at(i + d, j + e, l + f)];
      if (u < 0 !== w < 0) { const t = u / (u - w); sx += a + (d - a) * t; sy += b + (e - b) * t; sz += c + (f - c) * t; n++; }
    };
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) { edge(0, a, b, 1, a, b); edge(a, 0, b, a, 1, b); edge(a, b, 0, a, b, 1); }
    if (n) { cell[at(i, j, l)] = P.length / 3; P.push(X(i + sx / n), Y(j + sy / n), Z(l + sz / n)); }
  }
  const quad = (a, b, c, d, flip) => { if (Math.min(a, b, c, d) < 0) return; if (flip) idx.push(a, c, b, a, d, c); else idx.push(a, b, c, a, c, d); };
  for (let l = 1; l < N[2] - 1; l++) for (let j = 1; j < N[1] - 1; j++) for (let i = 1; i < N[0] - 1; i++) {
    const v0 = val[at(i, j, l)] < 0;
    if (v0 !== val[at(i + 1, j, l)] < 0) quad(cell[at(i, j - 1, l - 1)], cell[at(i, j, l - 1)], cell[at(i, j, l)], cell[at(i, j - 1, l)], !v0);
    if (v0 !== val[at(i, j + 1, l)] < 0) quad(cell[at(i - 1, j, l - 1)], cell[at(i - 1, j, l)], cell[at(i, j, l)], cell[at(i, j, l - 1)], !v0);
    if (v0 !== val[at(i, j, l + 1)] < 0) quad(cell[at(i - 1, j - 1, l)], cell[at(i, j - 1, l)], cell[at(i, j, l)], cell[at(i - 1, j, l)], !v0);
  }
  const normals = [], e = step * 0.5;
  for (let i = 0; i < P.length; i += 3) {
    const [x, y, z] = [P[i], P[i + 1], P[i + 2]];
    const n = V(field(x + e, y, z) - field(x - e, y, z), field(x, y + e, z) - field(x, y - e, z), field(x, y, z + e) - field(x, y, z - e)).normalize();
    normals.push(n.x, n.y, n.z);
    if (colors) {
      let best = null, bd = 1e9;
      for (const p of list) if (p.rgb) { const d = one(p, x, y, z) - (p.bias ?? 0); if (p.sub ? Math.abs(d) < step && d < bd : d < bd) { bd = d; best = p.rgb; } }
      C.push(best.r, best.g, best.b);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
  if (colors) { g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); material.vertexColors = true; material.color.set('#ffffff'); }
  g.setIndex(idx);
  return mesh(boxUV(g), material, pos, rot);
}

// ---------- cloth ----------
function blur(src, w, h, r) {
  const tmp = new Float32Array(src.length), out = new Float32Array(src.length), n = 2 * r + 1;
  for (let y = 0; y < h; y++) { let s = 0; for (let x = -r; x < w; x++) { s += x + r < w ? src[y * w + x + r] : 0; if (x - r - 1 >= 0) s -= src[y * w + x - r - 1]; if (x >= 0) tmp[y * w + x] = s / n; } }
  for (let x = 0; x < w; x++) { let s = 0; for (let y = -r; y < h; y++) { s += y + r < h ? tmp[(y + r) * w + x] : 0; if (y - r - 1 >= 0) s -= tmp[(y - r - 1) * w + x]; if (y >= 0) out[y * w + x] = s / n; } }
  return out;
}
/**
 * A soft flat thing (shirt, towel, glove): `draw(g)` paints it in centimetres (x from -w/2, y down from 0); what stays
 * unpainted is cut away, the rest is puffed up and wrinkled. Lies in the xz plane, top edge at -z.
 */
export function cloth(w, h, draw, { thick = 1.5, wrinkle = 0.8, seed = 1, kind = 'fabric', folds = 5, grid = 110, relief = null } = {}) {
  const pad = Math.max(w, h) * 0.04, W = w + 2 * pad, H = h + 2 * pad, ppc = 1000 / Math.max(W, H);
  const el = canvas(W * ppc, H * ppc, (g) => { g.scale(ppc, ppc); g.translate(W / 2, pad); g.lineJoin = g.lineCap = 'round'; draw(g); });
  const n = 160, small = canvas(n, n, (g) => g.drawImage(el, 0, 0, n, n)).getContext('2d').getImageData(0, 0, n, n).data;
  let mask = new Float32Array(n * n); for (let i = 0; i < n * n; i++) mask[i] = small[i * 4 + 3] / 255;
  const raw = mask; mask = blur(blur(mask, n, n, 3), n, n, 4);
  const geo = new THREE.PlaneGeometry(W, H, grid, Math.round((grid * H) / W) > 160 ? 160 : Math.round((grid * H) / W)), p = geo.attributes.position, uv = geo.attributes.uv;
  const R = rng(seed), dirs = Array.from({ length: folds }, () => ({ a: R.u(0, 3.14), f: R.u(1.2, 3.2) / Math.max(w, h) * 6.28, p: R.u(0, 6.28), s: R.u(0.4, 1) }));
  for (let i = 0; i < p.count; i++) {
    const u = uv.getX(i), v = 1 - uv.getY(i), x = p.getX(i), y = p.getY(i);
    const m = mask[Math.min(n - 1, Math.floor(v * n)) * n + Math.min(n - 1, Math.floor(u * n))];
    let f = 0;
    for (const d of dirs) { const t = (x * Math.cos(d.a) + y * Math.sin(d.a)) * d.f + d.p + 2.2 * fbm(x * 0.05 + 9, y * 0.05 + 9, seed & 255, 2); f += d.s * (1 - Math.abs(Math.sin(t))) ** 3; }
    const edge = clamp((m - 0.35) / 0.65);
    let z = thick * Math.sqrt(edge) + wrinkle * edge * (f * 0.75 + 0.8 * (fbm(x * 0.12 + 40, y * 0.12 + 40, 7 + (seed & 63), 3) - 0.4)) + 0.12;
    if (relief) z += relief(x, H / 2 - y - pad) * edge;
    p.setZ(i, Math.max(z, 0.1));
  }
  geo.computeVertexNormals(); geo.rotateX(-Math.PI / 2); geo.translate(0, 0, 0);
  const b = KINDS[kind].bump ? bump(KINDS[kind].bump).clone() : null;
  if (b) b.repeat.set(W * bump(KINDS[kind].bump).repeat.x, H * bump(KINDS[kind].bump).repeat.y);
  const m = mat(kind, '#ffffff', { map: texture(el), alphaTest: 0.5, side: THREE.DoubleSide, ...(b ? { normalMap: b } : {}) });
  if (m.sheenColor) m.sheen = 0.08;
  const out = mesh(geo, m);
  out.userData.span = [W, H]; out.userData.solid = (q) => raw[clamp(Math.floor((1 - q.y) * n), 0, n - 1) * n + clamp(Math.floor(q.x * n), 0, n - 1)] > 0.95;
  return out;
}

// ---------- text ----------
export function words(g, text, x, y, maxW, size, { font = 'Liberation Sans', weight = 'bold', align = 'left', lines = 3, gap = 1.12 } = {}) {
  g.textAlign = align; g.textBaseline = 'top';
  const set = (s) => { g.font = `${weight} ${s}px "${font}"`; };
  let rows;
  for (let s = size; ; s *= 0.92) {
    set(s); rows = []; let row = '';
    for (const w of String(text).split(/\s+/)) { const t = row ? `${row} ${w}` : w; if (g.measureText(t).width > maxW && row) { rows.push(row); row = w; } else row = t; }
    rows.push(row);
    if ((rows.length <= lines && rows.every((r) => g.measureText(r).width <= maxW)) || s < 6) { size = s; break; }
  }
  rows.slice(0, lines).forEach((r, i) => g.fillText(r, x, y + i * size * gap));
  return y + Math.min(rows.length, lines) * size * gap;
}
export function roundRect(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
