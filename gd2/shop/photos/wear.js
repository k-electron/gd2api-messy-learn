// Clothes, shoes, accessories, bedding. Each builder returns a group standing on y = 0 with its front towards +z.
import { THREE, V, mat, box, cyl, ball, lathe, tube, rod, extrude, ring, print, blob, cloth, group, put, words, canvas, darker, lighter, blend, contrast, lum, mix, clamp, roundRect, mesh, texture } from './util.js';
import { cushion } from './stage.js';

const ray = new THREE.Raycaster();
/** Height (or other coordinate) at which a ray meets an object: used to lay laces, buttons and straps on curved bodies. */
export function hit(obj, from, dir) {
  obj.updateWorldMatrix(true, true); ray.set(V(...from), V(...dir).normalize()); return ray.intersectObject(obj, true)[0] ?? null;
}
export const has = (c, ...keys) => keys.some((k) => c.title.toLowerCase().includes(k));

const line = (g, pts, color, w = 0.3, dash = null) => { g.save(); g.strokeStyle = color; g.lineWidth = w; if (dash) g.setLineDash(dash); g.beginPath(); pts.forEach((p, i) => (i ? (p.length === 4 ? g.quadraticCurveTo(...p) : g.lineTo(...p)) : g.moveTo(...p))); g.stroke(); g.restore(); };
const fill = (g, pts, color) => { g.fillStyle = color; g.beginPath(); pts.forEach((p, i) => (i ? (p.length === 4 ? g.quadraticCurveTo(...p) : g.lineTo(...p)) : g.moveTo(...p))); g.closePath(); g.fill(); };
export { line, fill };
/** Fabric that is not perfectly even. */
export function heather(g, w, h, R, k = 0.05) { g.save(); g.globalCompositeOperation = 'source-atop'; for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(${R.chance(0.5) ? '0,0,0' : '255,255,255'},${R.u(0, k)})`; g.fillRect(R.u(-w / 2, w / 2), R.u(0, h), R.u(0.3, 5), R.u(0.1, 0.5)); } g.restore(); }

// ---------- shoes ----------
/** One shoe, toe towards +x, 28 cm long. */
export function shoe(c, { boot = false, style = null, flip = 1, bulge = 0, shaft = null } = {}) {
  const R = c.R.sub('shoe'), hex = c.hex, look = style ?? (boot ? 'boot' : has(c, 'sandal', 'flip') ? 'sandal' : has(c, 'loafer', 'oxford', 'derby', 'clog', 'dress', 'heel', 'flat', 'pump') ? 'loafer' : has(c, 'slipper') ? 'slipper' : 'sneaker');
  const g = group(), sole = look === 'loafer' ? '#2b211b' : boot ? '#2a2522' : lum(hex) > 0.8 ? '#cfc7b8' : '#f1efe9';
  const outline = [[-13.6, 0], [-12.6, 3.3], [-7, 3.9], [0, 3.6], [6, 4.9], [11, 4.2], [14.2, 1.2], [13.6, -2.2], [9, -4.6], [2, -4.2], [-4, -3.3], [-10, -3.7], [-13, -2.4]].map(([x, z]) => [x * 1.02, z * 1.06 * flip]);
  const h = look === 'sneaker' ? 2.6 : 1.5;
  const under = extrude(outline, h - 0.8, mat(look === 'sneaker' ? 'matte' : 'rubber', sole), { bevel: 0.4, smooth: true, pos: [0, h / 2, 0], rot: [Math.PI / 2, 0, 0] }); g.add(under);
  const kind = look === 'sneaker' ? (R.chance(0.5) ? 'fabric' : 'leather') : look === 'slipper' ? 'fleece' : 'leather';
  if (look === 'sandal') {
    for (const [x, w, y] of [[5.5, 9.6, 5], [-1, 8.4, 6.4]]) { const strap = tube([[x, h - 0.4, -w / 2], [x + 0.4, y - 0.6, -w / 2 + 1.2], [x + 0.6, y, 0], [x + 0.4, y - 0.6, w / 2 - 1.2], [x, h - 0.4, w / 2]], 0.9, mat('leather', hex)); g.add(strap); c.part(strap, { sock: [x, h - 0.1, w / 2 - 0.4], dir: [0, 1, 0], r: 0.6 }); }
    g.add(tube([[-6, h, -3.6], [-11, 6, -3.2], [-13, 6.6, 0], [-11, 6, 3.2], [-6, h, 3.6]], 0.6, mat('leather', hex))); return g;
  }
  const y0 = h - 0.6, tall = shaft ?? (boot ? 25 : 0);
  const prims = [
    { ell: [8.2, y0 + 1.6, 0.35 * flip], s: [6, look === 'loafer' ? 3 : 3.7, 4.75 + bulge] }, { ell: [1.5, y0 + 2.6, 0], s: [7, 4.4, 4.1 + bulge * 0.6], k: 2.5 },
    { cap: [[-3, y0 + 3.4, 0], [-10, y0 + 3.2, 0]], r: 3.9, k: 2.5 }, { cap: [[-9.6, y0 + 2, 0], [-9.8, y0 + (look === 'loafer' ? 4.6 : 6.4), 0]], r: 3.6, k: 2 },
    ...(look === 'loafer' || look === 'slipper' ? [] : [{ cap: [[-1, y0 + 5.2, 0], [-6, y0 + 7.4, 0]], r: 3.3, k: 2 }]),
    ...(tall ? [{ cap: [[-7.4, y0 + 6, 0], [-8, y0 + tall, 0]], r: 5, r2: 5.7, k: 3 }] : []),
    { box: [0, y0 - 6, 0], s: [30, 6, 20], sub: true, k: 0.3 },
    tall ? { cap: [[-7.6, y0 + 9, 0], [-8, y0 + tall + 9, 0]], r: 4.5, r2: 5.3, sub: true, k: 0.5 } : { ell: [-6.2, y0 + (look === 'loafer' ? 8 : 11.2), 0], s: [6.6, look === 'loafer' ? 5 : 6, 3.1], sub: true, k: 0.8 },
    ...(tall ? [{ box: [-8, y0 + tall + 8.6, 0], s: [9, 8, 9], sub: true, k: 0.3 }] : []),
  ];
  const upper = blob(prims, mat(kind, hex), { k: 2, res: tall ? 70 : 64 }); g.add(upper);
  if (look === 'sneaker') {
    g.add(blob([{ ell: [-1.6, y0 + 7.4, 0], s: [4.6, 0.9, 2.5], rot: [0, 0, -0.62] }], mat('fabric', darker(hex, 0.12)), { res: 26 })); // tongue
    const second = mat('leather', contrast(hex, darker(hex, 0.45), lighter(hex, 0.75)));
    for (const s of [1, -1]) { const pts = []; for (const [x, y] of [[-10, 4.6], [-6, 3.2], [-1, 3.6], [3, 6]]) { const p = hit(upper, [x, y0 + y - 0.6, s * 20], [0, 0, -s]); if (p) pts.push([p.point.x, p.point.y, p.point.z]); } if (pts.length > 2) g.add(tube(pts, 0.42, second)); }
    g.add(blob([{ ell: [-12.4, y0 + 5.6, 0], s: [1.6, 2.6, 2.4] }], second, { res: 20 }));
  }
  if (look === 'sneaker' || boot) {
    const lace = mat('fabric', contrast(hex, '#33302c', '#efece4'));
    const n = boot ? 6 : 5;
    for (let i = 0; i < n; i++) { const x = 4.4 - i * 1.55, w = 1.9, pts = [-w, -w * 0.4, w * 0.4, w].map((z) => hit(upper, [x + z * 0.15 * (i % 2 ? 1 : -1), 40, z], [0, -1, 0])).filter(Boolean).map((p) => [p.point.x, p.point.y + 0.3, p.point.z]); if (pts.length > 2 && x > (boot ? -3 : -2.8)) g.add(tube(pts, 0.28, lace)); }
    if (!boot) for (const s of [1, -1]) g.add(tube([[-1.8, y0 + 8, 0], [0, y0 + 8.6, s * 2.6], [2, y0 + 6.4, s * 3.4], [-0.6, y0 + 7.6, s * 0.6]], 0.22, lace));
  }
  if (boot) g.add(box(0.5, tall * 0.62, 1.1, mat('metal', '#b8b4ac'), [-7.6, y0 + tall * 0.6, 5.55 * flip], 0.2));
  if (look === 'loafer') g.add(blob([{ ell: [1.6, y0 + 6, 0], s: [1.1, 0.8, 3.4] }], mat('leather', darker(hex, 0.2)), { res: 22 }));
  g.userData.upper = upper; c.sole ??= { sole: under, shoe: g, h }; return g;
}
const pair = (c, opts) => { const a = put(shoe(c, opts), [0, 0, 6.4], [0, -0.12, 0]), b = put(shoe(c, { ...opts, flip: -1 }), [-2, 0, -6.4], [0, 0.1, 0]); c.part(b, { gone: true }); return group(a, b); };

// ---------- clothes ----------
export function paintTop(g, hex, { sleeve = 1, len = 68, w = 52, neck = 'round', open = false, R, pocket = false, hood = false }) {
  const s = w / 2, d = darker(hex, 0.28), sl = sleeve; // sleeve: 0.35 short to 1 long
  const reach = 22 + 40 * sl;
  if (hood) fill(g, [[-13, 7], [-14, -6, 0, -8], [14, -6, 13, 7]], darker(hex, 0.1));
  if (sl > 0.1) for (const m of [1, -1]) { fill(g, [[m * s * 0.72, 5], [m * (s + reach * 0.42), 15 + reach * 0.55], [m * (s + reach * 0.42 - 11 - 3 * (1 - sl)), 21 + reach * 0.62], [m * s * 0.86, 29]], hex); line(g, [[m * s * 0.8, 6], [m * s * 0.76, 18, m * s * 0.9, 30]], d, 0.35); line(g, [[m * (s + reach * 0.42 - 0.8), 13 + reach * 0.53], [m * (s + reach * 0.42 - 11.6), 19 + reach * 0.6]], d, 0.35); }
  const at = sl > 0.1 ? [0.8, 0.86, 14] : [0.68, 0.64, 16]; fill(g, [[-9, 1], [-s * at[0], 5.5], [-s * at[1], at[2]], [-s * 0.92, 26], [-s * 0.95, len], [0, len + 1.6, s * 0.95, len], [s * 0.92, 26], [s * at[1], at[2]], [s * at[0], 5.5], [9, 1], [0, 3, -9, 1]], hex);
  g.save(); g.globalCompositeOperation = 'source-atop';
  if (neck === 'v') { fill(g, [[-8.5, 0], [0, 17], [8.5, 0], [0, 4, -8.5, 0]], darker(hex, 0.62)); line(g, [[-9, 1], [0, 18.5], [9, 1]], d, 1.3); }
  else if (neck === 'collar') { fill(g, [[-7, 0], [0, 9], [7, 0]], darker(hex, 0.6)); }
  else { g.fillStyle = darker(hex, 0.6); g.beginPath(); g.ellipse(0, 2, 8, 6, 0, 0, 7); g.fill(); g.strokeStyle = d; g.lineWidth = 0.4; g.beginPath(); g.ellipse(0, 2, 10.4, 8.6, 0, 0, 7); g.stroke(); }
  g.fillStyle = '#f3f1ec'; g.fillRect(-1.9, 2.4, 3.8, 2.6); g.fillStyle = '#777'; for (let i = 0; i < 3; i++) g.fillRect(-1.2, 3 + i * 0.6, 2.4 - i * 0.5, 0.2);
  line(g, [[-s, len - 2.2], [0, len - 0.6, s, len - 2.2]], d, 0.3, [1, 0.5]); heather(g, 130, len, R); g.restore();
  if (neck === 'collar') for (const m of [1, -1]) fill(g, [[m * 8, 0], [m * 0.4, 8.5], [m * 6.4, 13], [m * 11, 3]], lighter(hex, 0.08)), line(g, [[m * 8, 0], [m * 0.4, 8.5], [m * 6.4, 13], [m * 11, 3]], d, 0.3);
  if (open || neck === 'collar') { line(g, [[1.8, 9], [1.8, len]], d, 0.35); line(g, [[-1.8, 9], [-1.8, len]], d, 0.2); for (let y = 13; y < len - 4; y += 9) { g.fillStyle = contrast(hex, darker(hex, 0.5), '#e9e4d8'); g.beginPath(); g.arc(0, y, 0.75, 0, 7); g.fill(); } }
  if (pocket) { line(g, [[8, 20], [8, 32], [13, 34], [18, 32], [18, 20], [8, 20]], d, 0.35); }
}
/** Painted zip with teeth, from y0 to y1. */
export function zip(g, x, y0, y1, hex) { g.fillStyle = darker(hex, 0.35); g.fillRect(x - 1.1, y0, 2.2, y1 - y0); g.fillStyle = '#c9c7c0'; for (let y = y0; y < y1; y += 0.6) g.fillRect(x - 0.55 + (Math.round(y / 0.6) % 2) * 0.35, y, 0.75, 0.34); }

export const garment = (c, w, h, draw, opts = {}) => {
  const m = cloth(w, h, draw, { seed: c.R.int(1, 999), wrinkle: 0.75, thick: 1.5, ...opts });
  return c.hang ? hung(c, m, h, opts.hanger ?? 'top') : group(m);
};
function hung(c, m, h, kind) { // on a hanger against the wall
  m.rotation.x = Math.PI / 2; m.position.set(0, h / 2, 0); const wood = mat('wood', '#c19a6b');
  const g = group(m, tube([[0, h - 1, -1], [0, h + 5, -1], [2.4, h + 8, -1], [0, h + 10.4, -1], [-2.4, h + 8, -1]], 0.22, mat('chrome', '#d0d0d0')));
  if (kind === 'top') g.add(tube([[-19, h - 5.4, -0.9], [-8, h - 0.6, -0.6], [0, h + 1, -0.6], [8, h - 0.6, -0.6], [19, h - 5.4, -0.9]], 0.8, wood)); else g.add(rod([-18, h - 0.4, 0.6], [18, h - 0.4, 0.6], 0.9, wood));
  g.userData.hung = true; return g;
}

export const wear = {
  shoe: (c) => pair(c, {}), boot: (c) => pair(c, { boot: true }),
  top: (c) => {
    const sweater = has(c, 'sweat', 'cardigan', 'knit', 'hood', 'pullover', 'fleece', 'wool'), shirt = has(c, 'shirt', 'blouse', 'polo', 'notch', 'piped', 'flannel pajama') && !has(c, 't-shirt', 'tee', 'sweatshirt'), tank = has(c, 'tank', 'cami', 'vest', 'sleeveless'), sleeve = tank ? 0.05 : c.p.sleeve ?? (sweater || shirt || has(c, 'long sleeve') ? 1 : c.R.pick([0.35, 0.35, 1]));
    return garment(c, 130, 72, (g) => paintTop(g, c.hex, { sleeve, neck: shirt ? 'collar' : has(c, 'v-neck') ? 'v' : 'round', R: c.R.sub('dye'), pocket: shirt, open: has(c, 'cardigan'), hood: has(c, 'hood') }), { kind: sweater ? 'knit' : 'fabric', thick: sweater ? 2.3 : 1.2 });
  },
  pants: (c) => garment(c, 58, 104, (g) => {
    const hex = c.hex, d = darker(hex, 0.3), len = has(c, 'brief', 'boxer') ? 40 : has(c, 'short', 'trunk', 'jammer') ? 48 : 102;
    fill(g, [[-20, 0], [-25, 26], [-26, len], [-8, len + 1], [0, 33], [8, len + 1], [26, len], [25, 26], [20, 0]], hex);
    g.save(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = darker(hex, 0.1); g.fillRect(-30, 0, 60, 4); line(g, [[-30, 4], [30, 4]], d, 0.35); line(g, [[0, 4], [0, 33]], d, 0.4); line(g, [[2.8, 4], [3, 16], [0, 20]], d, 0.3, [0.8, 0.5]);
    for (const m of [1, -1]) { line(g, [[m * 9, 4], [m * 12, 13, m * 23, 13]], d, 0.45); line(g, [[m * 30, len - 2.4], [m * 5, len - 1.8]], d, 0.3, [0.9, 0.5]); g.fillStyle = darker(hex, 0.16); g.fillRect(m * 12 - 0.7, -0.4, 1.4, 5.4); }
    g.fillStyle = '#b9a272'; g.beginPath(); g.arc(0, 2, 1, 0, 7); g.fill(); heather(g, 60, 104, c.R.sub('dye'), 0.07); g.restore();
  }, { hanger: 'bar', thick: 1.3 }),
  dress: (c) => garment(c, 84, 108, (g) => {
    const hex = c.hex, d = darker(hex, 0.28), long = has(c, 'maxi', 'gown') ? 106 : 96;
    for (const m of [1, -1]) if (!has(c, 'strap', 'sleeveless', 'slip')) fill(g, [[m * 17, 4], [m * 31, 17], [m * 23, 25], [m * 17, 20]], darker(hex, 0.05));
    fill(g, [[-8, 0], [-18, 4], [-17, 22], [-15, 40], [-38, long], [0, long + 4, 38, long], [15, 40], [17, 22], [18, 4], [8, 0], [0, 15, -8, 0]], hex);
    g.save(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = darker(hex, 0.22); g.fillRect(-20, 38.6, 40, 2.6); for (let i = -5; i <= 5; i++) line(g, [[i * 2.6, 42], [i * 4, 66, i * 6.6, long + 3]], darker(hex, 0.16), 0.5); line(g, [[-40, long - 2], [0, long + 2, 40, long - 2]], d, 0.3); line(g, [[-9, 0.5], [0, 16.5, 9, 0.5]], d, 0.6); heather(g, 80, 108, c.R.sub('dye'), 0.03); g.restore();
  }, { kind: c.R.chance(0.5) ? 'satin' : 'fabric', folds: 7 }),
  coat: (c) => garment(c, 134, 88, (g) => {
    const hex = c.hex, d = darker(hex, 0.35), formal = has(c, 'suit', 'tuxedo', 'blazer', 'trench', 'wool coat', 'robe') && !has(c, 'rain'), puffer = !formal && (has(c, 'puffer', 'down', 'quilt') || c.R.chance(0.4));
    paintTop(g, hex, { sleeve: has(c, 'vest') ? 0.05 : 1, len: 84, w: 60, neck: 'none', R: c.R.sub('dye'), hood: true });
    fill(g, [[-12, 0], [-13, -3, 0, -4], [13, -3, 12, 0], [7, 10], [0, 13], [-7, 10]], darker(hex, 0.55));
    for (const m of [1, -1]) { fill(g, [[m * 13, 0], [m * 0.8, 14], [m * 9, 24], [m * 17, 5]], darker(hex, 0.12)); line(g, [[m * 13, 0], [m * 0.8, 14], [m * 9, 24], [m * 17, 5]], d, 0.4); line(g, [[m * 13, 50], [m * 24, 60]], d, 1); }
    g.save(); g.globalCompositeOperation = 'source-atop'; if (puffer) for (let y = 14; y < 84; y += 9) line(g, [[-70, y + 2], [0, y - 1, 70, y + 2]], d, 0.7); g.restore();
    if (formal) { line(g, [[0, 13], [0.6, 83]], d, 0.5); if (!has(c, 'robe')) for (const y of [36, 50]) { g.fillStyle = darker(hex, 0.55); g.beginPath(); g.arc(3, y, 1.3, 0, 7); g.fill(); } else fill(g, [[-30, 44], [30, 44], [30, 49], [-30, 49]], darker(hex, 0.18)); } else zip(g, 0, 14, 83, hex);
  }, { thick: 3.4, wrinkle: 1 }),
  hat: (c) => {
    if (has(c, 'beanie', 'knit', 'wool')) { const m = blob([{ ell: [0, 7, 0], s: [10.5, 12, 10] }, { box: [0, -10, 0], s: [30, 10, 30], sub: true, k: 0.5 }], mat('knit', c.hex), { res: 50 }); return group(m, lathe([[10.4, 0.2], [11.3, 1.4], [11.3, 5], [10.2, 6.2]], mat('knit', darker(c.hex, 0.12)), [0, 0, 0]), ball(2.6, mat('fleece', lighter(c.hex, 0.4)), [0, 19.6, 0])); }
    const wide = has(c, 'sun', 'straw', 'fedora', 'brim'), m = mat('fabric', c.hex);
    if (wide) return group(lathe([[8.6, 0.8], [8.6, 5], [8, 10.5], [5, 12], [0.1, 11.4]], m), lathe([[8.6, 1.2], [13, 0.6], [18.5, 1.8], [18.7, 1.5], [13, 0.2], [8.6, 0.7]], m), lathe([[8.8, 1.2], [8.9, 4.2]], mat('satin', darker(c.hex, 0.6)), null, { sharp: true }));
    const dome = blob([{ ell: [0, 2, 0], s: [9.2, 10.5, 9.8] }, { box: [0, -10, 0], s: [30, 10, 30], sub: true, k: 0.4 }], m, { res: 50 });
    const brim = blob([{ ell: [0, 1.2, 10], s: [8.4, 0.75, 8.6], rot: [0.1, 0, 0] }, { ell: [0, 1.5, 0], s: [8.6, 5, 9], sub: true, k: 0.3 }], mat('fabric', darker(c.hex, 0.08)), { res: 44 });
    const seams = [0, 1.05, 2.1].map((a) => tube(Array.from({ length: 9 }, (_, i) => { const t = (i / 8) * Math.PI; return [Math.cos(t) * 9.25 * Math.cos(a), 2 + Math.sin(t) * 10.5, Math.cos(t) * 9.8 * Math.sin(a)]; }), 0.09, mat('fabric', darker(c.hex, 0.35))));
    return group(dome, brim, seams, ball(0.8, m, [0, 12.6, 0], [1, 0.6, 1]));
  },
  glove: (c) => {
    const paint = (g, m) => { const hex = c.hex; g.strokeStyle = g.fillStyle = hex; for (const [x, y, a] of [[-4, 1.6, -0.12], [-1.4, 0, -0.03], [1.3, 0.6, 0.05], [3.8, 2.8, 0.15]]) { g.lineWidth = 2.6; g.beginPath(); g.moveTo(m * (x + a * 2), y + 1.4); g.lineTo(m * x * 0.94, 12); g.stroke(); } g.lineWidth = 3; g.beginPath(); g.moveTo(m * -8.4, 10.4); g.lineTo(m * -3.4, 17); g.stroke(); fill(g, [[-5.2, 9.6], [5.2, 9.6], [5.4, 17], [4.6, 21], [-4.6, 21], [-5.4, 17]], hex); fill(g, [[-4.6, 20], [4.6, 20], [5.2, 27], [-5.2, 27]], darker(hex, 0.2)); for (let x = -4.6; x < 5; x += 0.8) line(g, [[x, 20.6], [x * 1.08, 26.8]], darker(hex, 0.36), 0.2); for (const x of [-2.6, 0, 2.6]) line(g, [[x, 11.5], [x, 16]], darker(hex, 0.3), 0.25); };
    const k = { thick: 1.6, wrinkle: 0.25, kind: has(c, 'leather', 'work') ? 'leather' : has(c, 'nitrile', 'latex', 'rubber') ? 'satin' : 'knit', grid: 90 };
    const b = put(cloth(20, 28, (g) => paint(g, -1), { ...k, seed: 5 }), [10, 0, 0], [0, -0.22, 0]); c.part(b, { gone: true });
    return group(put(cloth(20, 28, (g) => paint(g, 1), { ...k, seed: 4 }), [-9, 0, 1], [0, 0.16, 0]), b);
  },
  jewelry: (c) => {
    const base = lum(c.hex) > 0.2 ? c.hex : '#c9a24a', m = mat('gold', base), gem = mat('gloss', c.R.pick(['#2b5f9c', '#9c2b45', '#dfe8ee', '#2f7a57']), { metalness: 0.2 }); gem.envMapIntensity = 1.6;
    const pad = box(9, 1.6, 7, mat('fabric', '#2c2a33'), [0, 0.8, 0], 0.5);
    if (has(c, 'ring') && !has(c, 'earring')) return group(pad, ring(1.15, 0.17, m, [0, 2.5, 0], [0, 0.5, 0]), mesh(new THREE.OctahedronGeometry(0.5, 1), gem, [0, 3.9, 0]));
    if (has(c, 'earring', 'stud', 'hoop')) { const one = (x) => group(ring(0.9, 0.13, m, [x, 1.75, 0.6], [1.35, 0, 0]), ball(0.42, gem, [x, 1.9, -0.6])); const b = one(1.7); c.part(b, { gone: true }); return group(pad, one(-1.7), b); }
    if (has(c, 'bracelet', 'bangle')) { const pts = Array.from({ length: 26 }, (_, i) => ball(0.42, i % 6 ? m : gem, [3.1 * Math.cos(i * 0.2417), 0.42, 2.6 * Math.sin(i * 0.2417)])); return group(pts); }
    const chain = group(), P = new THREE.CatmullRomCurve3([[-3.4, -4.4], [-4.6, 0], [-3, 3], [0, 4.4], [3, 3], [4.6, 0], [3.4, -4.4]].map(([x, z]) => V(x, 0.2, z)));
    P.getSpacedPoints(84).forEach((p, i) => chain.add(ring(0.17, 0.05, m, [p.x, p.y, p.z], [i % 2 ? 1.57 : 0.5, 0, i % 2 ? 0 : 0.4])));
    const pend = group(cyl(0.95, 0.95, 0.24, m, [0, 0.3, 5.6]), ball(0.5, gem, [0, 0.45, 5.6], [1, 0.5, 1]), ring(0.24, 0.06, m, [0, 0.3, 4.55], [1.57, 0, 0])); c.part(pend, { sock: null });
    return group(chain, pend);
  },
  watch: (c) => {
    const band = mat(has(c, 'steel', 'metal') ? 'metal' : 'leather', c.hex), steel = mat('chrome', '#c4c6ca'), g = group();
    const strap = (s) => blob([{ cap: [[0, 1.1, s * 2.2], [0, 0.9, s * 6]], r: 1 }, { cap: [[0, 0.9, s * 6], [0, 0.25, s * 11]], r: 0.95 }].map((p) => p), band, { res: 30 });
    for (const s of [1, -1]) { const e = strap(s); e.scale.set(1.05, 0.32, 1); e.position.y = 0.2; if (s > 0) c.part(e, { sock: [0, 0.9, 2.3], dir: [0, 1, 0], r: 0.4 }); g.add(e); }
    for (let i = 0; i < 4; i++) g.add(cyl(0.12, 0.12, 0.05, mat('matte', '#222'), [0, 0.42, 7 + i * 1.1]));
    g.add(lathe([[0.1, 0], [2, 0], [2.15, 0.4], [2.15, 0.95], [1.9, 1.2]], steel, [0, 0.1, 0]), cyl(0.28, 0.28, 0.5, steel, [2.35, 0.7, 0], [0, 0, 1.57]));
    const f = print(3.7, 3.7, 70, (q, w) => { q.fillStyle = has(c, 'black') ? '#16181c' : '#f6f4ee'; q.beginPath(); q.arc(w / 2, w / 2, w / 2, 0, 7); q.fill(); q.translate(w / 2, w / 2); const ink = has(c, 'black') ? '#eee' : '#1c1c22'; for (let i = 0; i < 12; i++) { q.save(); q.rotate((i * Math.PI) / 6); q.fillStyle = ink; q.fillRect(-w * 0.012, -w * 0.45, w * 0.024, w * 0.09); q.restore(); } for (const [a, l, t] of [[1, 0.24, 0.03], [3.5, 0.36, 0.02]]) { q.save(); q.rotate(a); q.fillStyle = ink; q.fillRect((-t * w) / 2, -l * w, t * w, l * w); q.restore(); } }, { pos: [0, 1.2, 0], rot: [-1.57, 0, 0], kind: 'gloss', alpha: true });
    g.add(f, cyl(1.85, 1.95, 0.12, mat('glass', '#ffffff', { opacity: 0.12 }), [0, 1.32, 0])); return g;
  },
  bag: (c) => {
    const kind = has(c, 'tote', 'canvas') ? 'fabric' : 'leather', m = mat(kind, c.hex), trim = mat(kind, darker(c.hex, 0.25)), gold = mat('gold', '#cdb06a');
    const body = blob([{ box: [0, 12, 0], s: [16, 12, 5], r: 3.5 }, { box: [0, 22, 0], s: [14, 3, 3], r: 2.4, k: 4 }, { box: [0, 27.4, 0], s: [13.6, 3, 1.7], r: 1, sub: true, k: 0.4 }], m, { k: 3, res: 56 });
    const handle = (z) => tube([[-8, 20, z], [-7.6, 30, z * 0.9], [-4, 37, z * 0.7], [4, 37, z * 0.7], [7.6, 30, z * 0.9], [8, 20, z]], 0.65, trim), front = handle(3.9);
    c.part(front, { sock: [8, 19.5, 4.9], dir: [0, 0, 1], r: 0.7 });
    const zipper = print(25, 1.8, 26, (g, w, h) => { g.scale(h / 2.2, h / 2.2); g.rotate(-Math.PI / 2); zip(g, -1.1, 0, w, c.hex); }, { pos: [0, 24.6, 0], rot: [-1.57, 0, 0] });
    return group(body, front, handle(-3.9), zipper, box(9, 6.5, 0.6, trim, [0, 12, 5], 0.3), cyl(0.7, 0.7, 0.4, gold, [0, 10, 5.5], [1.57, 0, 0]), [-8, 8].map((x) => cyl(0.8, 0.8, 0.5, gold, [x, 19.6, 4.9], [1.57, 0, 0])));
  },
  suitcase: (c) => {
    const m = mat('plastic', c.hex), grey = mat('matte', '#2b2d30'), g = group(box(42, 58, 24, m, [0, 34, 0], 4.5));
    for (let x = -15; x <= 15; x += 6) g.add(box(2.4, 50, 1.2, m, [x, 34, 12], 0.6)); g.add(box(42.4, 56, 0.8, grey, [0, 34, 0], 0.4));
    const wheel = (x, z) => group(cyl(2.4, 2.4, 1.8, grey, [x, 2.4, z], [0, 0, 1.57]), box(3, 3, 4, grey, [x, 5, z], 0.6)), w1 = wheel(16, 9); c.part(w1, { sock: [16, 5, 11.8], dir: [0, 0, 1], r: 1.8 });
    g.add(w1, wheel(-16, 9), wheel(-16, -9), wheel(16, -9)); for (const x of [-9, 9]) g.add(rod([x, 62, -7], [x, 92, -7], 0.7, mat('chrome', '#b9bcc0'))); g.add(box(22, 3, 3.4, grey, [0, 93, -7], 1.2), box(12, 1.8, 2.4, grey, [0, 64.6, 2], 0.8)); return g;
  },
  bed_linen: (c) => {
    const kind = has(c, 'flannel', 'fleece', 'blanket', 'throw') ? 'fleece' : 'fabric', g = group(), fold = (w, d, h, y, hex) => { const o = group(); for (let i = 0; i < 4; i++) { const s = blob([{ box: [0, 0, 0], s: [w / 2 + c.R.u(-0.5, 0.5), h / 8 + 0.12, d / 2 + c.R.u(-0.4, 0.4)], r: h / 8 }], mat(kind, i % 2 ? darker(hex, 0.05) : hex), { res: 44 }); s.position.y = y + (i + 0.5) * (h / 4); o.add(s); } return o; };
    g.add(fold(40, 32, 9, 0, c.hex), put(fold(34, 27, 4.4, 9, lighter(c.hex, 0.12)), [0, 0, 0], [0, 0.05, 0]));
    g.add(box(9, 14, 28.2, mat('paper', '#f5f2ea'), [0, 6.8, 2.6], 0.3), print(9, 13, 40, (q, w, h) => { q.fillStyle = '#f5f2ea'; q.fillRect(0, 0, w, h); q.fillStyle = '#33322e'; words(q, c.label, w * 0.08, h * 0.12, w * 0.84, h * 0.12, { lines: 4 }); q.fillStyle = c.hex; q.fillRect(w * 0.08, h * 0.72, w * 0.84, h * 0.1); q.fillStyle = '#555'; words(q, 'QUEEN', w * 0.08, h * 0.85, w * 0.8, h * 0.08); }, { pos: [0, 6.8, 16.75] })); return g;
  },
  pillow: (c) => cushion(c.R, c.hex, 60, 42, 24, has(c, 'velvet', 'plush') ? 'fleece' : 'fabric'),
  towel: (c) => garment(c, 60, 92, (g) => { const h = 90; fill(g, [[-28, 0], [0, 1, 28, 0], [29, h], [0, h - 1, -29, h]], c.hex); g.fillStyle = darker(c.hex, 0.16); for (const y of [7, 80]) { g.fillRect(-30, y, 60, 3.4); } g.fillStyle = lighter(c.hex, 0.35); g.fillRect(-30, 11.2, 60, 0.7); g.fillStyle = '#f2efe8'; g.fillRect(20, 1, 4, 3); }, { kind: 'fleece', thick: 1.1, hanger: 'bar', wrinkle: 1.2 }),
  mat: (c) => { // exercise mat, half unrolled
    const m = mat('rubber', c.hex), cap = (z, s) => print(12.6, 12.6, 30, (g, w) => { g.fillStyle = c.hex; g.beginPath(); g.arc(w / 2, w / 2, w * 0.49, 0, 7); g.fill(); g.strokeStyle = darker(c.hex, 0.5); g.lineWidth = w * 0.014; g.beginPath(); for (let a = 0; a < 44; a += 0.1) { const r = (w * 0.48 * a) / 44; g.lineTo(w / 2 + r * Math.cos(a), w / 2 + r * Math.sin(a)); } g.stroke(); }, { pos: [-24, 6.4, z], rot: [0, s > 0 ? 0 : Math.PI, 0], alpha: true });
    return group(box(74, 0.7, 58, m, [13, 0.4, 0], 0.3), cyl(6.3, 6.3, 58, m, [-24, 6.4, 0], [1.5708, 0, 0]), cap(29.05, 1), cap(-29.05, -1));
  },
};
