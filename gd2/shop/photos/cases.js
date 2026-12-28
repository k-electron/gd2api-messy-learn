// Defects that look different on certain products: a loose sole, a lost button, pages that fall out, a set that is one short.
import { THREE, V, mat, box, cyl, ball, tube, rod, print, blob, group, put, words, darker, lighter, blend, contrast, lum, mesh, deform, clamp, mix } from './util.js';
import { build } from './build.js';
import { packArt } from './home.js';
import { quantity, setCount, outfit, boxed } from './title.js';
import { size, spot, stick, strands, drawTear } from './defects.js';

const HALF = Math.PI / 2, WORN = ['top', 'coat', 'dress', 'pants'], FILLED = ['coat', 'pillow', 'bed_linen', 'plush'], PAIRED = { headphones: 'No device found', speaker: 'No device found', keyboard: 'No device found', controller: 'No device found', camera: 'Not connected', watch: 'Not connected', gadget: 'Not connected', cable: 'Not charging', phone_case: 'Not charging' }, DRY = ['bottle', 'tube', 'stationery', 'jar', 'paint_craft'];
const drop = (o, x, z, turn = 0) => { o.rotation.y = turn; o.position.set(x, 0, z); return o; };
const top = (p) => { const b = new THREE.Box3().setFromObject(p, true); return b.getCenter(V()).setY(b.max.y); };

function textPage(R, n) {
  return (g, w, h) => {
    g.fillStyle = '#f4eee0'; g.fillRect(0, 0, w, h); g.fillStyle = '#4a4640'; for (let i = 0; i < 24; i++) if (i % 8 !== 7) g.fillRect(w * 0.12 + (i % 8 ? 0 : w * 0.05), h * (0.09 + i * 0.033), w * (i % 8 === 6 ? R.u(0.2, 0.5) : 0.74), h * 0.009);
    g.fillStyle = '#1b1a18'; words(g, String(n), w / 2, h * 0.9, w * 0.4, h * 0.055, { align: 'center' });
  };
}
/** An open book: page 112 on the left, 145 on the right, ragged stubs between them. */
function openBook(spec, R) {
  const cover = mat('paper', spec.hex, { roughness: 0.5 }), paper = mat('paper', '#efe8d8'), g = group(box(32, 0.3, 22.8, cover, [0, 0.15, 0], 0.1)), from = R.int(40, 180) * 2, gone = R.int(12, 24) * 2;
  for (const s of [-1, 1]) g.add(box(14.6, 1.7, 22, paper, [s * 8.1, 1.15, 0], 0.4), print(14.2, 21.4, 34, textPage(R, s < 0 ? from : from + gone + 1), { pos: [s * 8.1, 2.03, 0], rot: [-HALF, 0, 0] }));
  for (let i = 0; i < 9; i++) { // torn stubs stand up in the fold
    const n = 34, pos = [], idx = [], tilt = (i - 4) * 0.13, x = (i - 4) * 0.17; for (let k = 0; k <= n; k++) { const z = mix(-10.9, 10.9, k / n), h = 1.7 + R.u(0, 1.5) + (R.chance(0.12) ? 1.2 : 0); pos.push(x, 0.5, z, x + Math.sin(tilt) * h, 0.5 + Math.cos(tilt) * h, z + R.u(-0.2, 0.2)); if (k < n) idx.push(2 * k, 2 * k + 1, 2 * k + 2, 2 * k + 1, 2 * k + 3, 2 * k + 2); }
    const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); q.setIndex(idx); q.computeVertexNormals(); g.add(mesh(q, mat('paper', i % 2 ? '#fffaf0' : '#e2d8c2', { side: THREE.DoubleSide })));
  }
  return g;
}
/** A closed book whose pages slide out, some of them lying beside it. */
function looseBook(spec, R) {
  const g = build(spec, R), n = R.int(60, 200), leaf = (k) => print(14, 21, 30, textPage(R, n + k), { rot: [-HALF, 0, 0] });
  for (let i = 0; i < 5; i++) g.add(put(group(leaf(i)), [3 + i * 0.9 + R.u(0, 2), 0.7 + i * 0.35, R.u(1, 4)], [0, R.u(-0.2, 0.12), 0]));
  for (let i = 0; i < 5; i++) g.add(put(group(leaf(9 + i)), [17 + R.u(-3, 6), 0.08 + i * 0.07, R.u(-9, 12)], [0, R.u(-0.9, 0.9), 0]));
  return g;
}
/** The upper lifts off its sole at the toe, glue strings in the gap. */
function soleOff(p, R) {
  const { sole, shoe, h } = p.userData.sole, ang = 0.27, pivot = V(-12, h, 0), glue = mat('gloss', '#c9a45f', { roughness: 0.4 }), up = group();
  for (const o of [...shoe.children]) if (o !== sole) up.add(o); up.position.copy(pivot); for (const o of up.children) o.position.sub(pivot); up.rotation.z = ang; shoe.add(up);
  const raw = sole.clone(); raw.material = mat('matte', '#b89a6a'); raw.scale.set(0.93, 0.93, 0.05); raw.position.y = h + 0.02; shoe.add(raw);
  const under = sole.clone(); under.material = mat('matte', '#57432f'); under.scale.set(0.9, 0.86, 0.08); under.position.set(0.4, -0.02, 0).sub(V(-12, 0, 0)).setY(0.05); up.add(under);
  for (let i = 0; i < 9; i++) { const x = R.u(3, 12.5), z = R.u(-3.4, 3.4) * (x > 10 ? 0.6 : 1), y = h + (x + 12) * Math.tan(ang) * 0.96; shoe.add(tube([[x, h, z], [x + R.u(-0.4, 0.4), mix(h, y, 0.5), z + R.u(-0.3, 0.3)], [x - 0.6, y, z]], R.u(0.07, 0.16), glue, { radial: 5, seg: 8 })); }
}
const button = (hex) => group(cyl(0.95, 0.95, 0.24, mat('gloss', hex), [0, 0.12, 0]), [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([x, z]) => cyl(0.14, 0.14, 0.03, mat('matte', '#14110f'), [x * 0.27, 0.25, z * 0.27])));
/** A row of buttons with a gap; the lost one lies next to it on its last threads. */
function looseButton(st, p, R, lost) {
  const hex = st.spec.hex, c = top(p), b = new THREE.Box3().setFromObject(p, true), tint = contrast(hex, '#2b2320', '#f3efe4'), thread = mat('fabric', contrast(hex, '#1e1a18', '#fbf8f0')), hem = st.spec.family === 'pants', z0 = hem ? b.min.z + 7 : c.z, y = c.y - 0.25;
  const strip = print(4.2, hem ? 9 : 32, 40, (g, w, h) => { g.fillStyle = darker(hex, 0.1); g.fillRect(0, 0, w, h); g.strokeStyle = darker(hex, 0.4); g.lineWidth = 4; g.setLineDash([16, 9]); g.strokeRect(9, -9, w - 18, h + 18); }, { rot: [-HALF, 0, 0], pos: [0, 0, 0] }); strip.receiveShadow = true;
  const row = group(put(group(strip), [0, 0.1, 0])); if (!hem) for (const z of [-11, 11]) row.add(put(button(tint), [0, 0.2, z]));
  for (let i = 0; i < 16; i++) { const a = R.u(0, 6.28), l = R.u(0.5, 1.5); row.add(tube([[0, 0.12, 0], [Math.cos(a) * l * 0.5, 0.75, Math.sin(a) * l * 0.5], [Math.cos(a) * l, 0.35 + R.u(0, 0.4), Math.sin(a) * l]], 0.055, thread, { radial: 5, seg: 8 })); }
  if (!lost) { row.add(put(button(tint), [3.9, 0.35, 1.8], [0.12, 0.7, -0.1])); for (let i = 0; i < 3; i++) row.add(tube([[0, 0.15, 0], [1.4, 0.9 + i * 0.15, 0.2 + i * 0.4], [2.9, 0.7, 1.7 - i * 0.2], [3.85, 0.65, 1.8]], 0.06, thread, { radial: 5 })); }
  row.position.set(c.x, y, z0); row.rotation.y = p.rotation.y; st.add(row); return { point: V(c.x + 1, y, z0), size: 22 };
}
function stuffing(st, p, R) {
  const spec = st.spec, h = spot(st, p, R, { size: 0.5 }), w = h.reach * 2, white = mat('fleece', '#f8f6f0'), b = new THREE.Box3().setFromObject(p, true), k = Math.min(h.reach * 0.32, 4);
  st.behind(stick(p, h, w, w * 0.5, drawTear(R, spec.hex, true))); st.behind(strands(p, { ...h, reach: h.reach * 0.6 }, R, spec.hex));
  const tuft = (s) => blob(Array.from({ length: 5 }, () => ({ ell: [R.n() * s * 0.5, R.u(0.2, 0.7) * s, R.n() * s * 0.5], s: [s * R.u(0.4, 0.7), s * R.u(0.35, 0.6), s * R.u(0.4, 0.7)] })), white, { k: s * 0.2, res: 26 });
  const n = V(...h.normal.toArray()), side = Math.abs(n.y) > 0.8 ? V(1, 0, 0) : V(0, 1, 0).cross(n).normalize(), hold = (s, x, out) => { const o = tuft(s); o.position.copy(h.point).addScaledVector(side, x).addScaledVector(n, out); o.quaternion.setFromUnitVectors(V(0, 1, 0), n); st.behind(o); };
  for (let i = -2; i <= 2; i++) hold(k * R.u(0.7, 1.15), i * h.reach * 0.3, -k * 0.2);
  for (let i = 0; i < 7; i++) { const s = k * R.u(0.4, 0.9), o = tuft(s), a = R.u(0, 6.28), d = h.reach * R.u(1.1, 1.9); st.behind(Math.abs(n.y) > 0.6 ? put(o, [h.point.x + Math.cos(a) * d, h.point.y - 0.1, h.point.z + Math.sin(a) * d * 0.8]) : put(o, [h.point.x + Math.cos(a) * d, 0, b.max.z + R.u(1, 5) * s])); }
  return { point: h.point, size: h.reach * 5 };
}
/** A sheet where three strokes start and give out: nothing comes from the pen, pump or tube any more. */
function dryTest(spec, R) {
  const ink = lum(spec.hex) > 0.6 ? '#4a4d55' : darker(spec.hex, 0.2);
  return print(26, 19, 34, (g, w, h) => {
    g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, w, h); g.strokeStyle = '#cfdbe6'; g.lineWidth = 2; for (let y = 60; y < h; y += 46) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } g.strokeStyle = ink; g.lineCap = 'round';
    for (let k = 0; k < 4; k++) { let x = w * 0.08, y = h * (0.2 + k * 0.2); for (let i = 0; i < 90; i++) { const nx = w * 0.08 + (i / 90) * w * 0.84, ny = h * (0.2 + k * 0.2) + Math.sin(i * 0.7) * 26, wet = clamp(1.1 - i / (30 - k * 7)); g.globalAlpha = Math.max(wet, 0.16); g.lineWidth = 2 + wet * 8; if (wet > 0.35 || R.chance(0.35)) { g.beginPath(); g.moveTo(x, y); g.lineTo(nx, ny); g.stroke(); } x = nx; y = ny; } } g.globalAlpha = 1;
  }, { rot: [-HALF, 0, 0], pos: [0, 0.12, 0] });
}
/** A phone on a small stand that says what the dead thing does not do. */
function phoneSays(text) {
  const face = print(7.2, 14.6, 60, (g, w, h) => {
    g.fillStyle = '#f6f7f9'; g.fillRect(0, 0, w, h); g.fillStyle = '#22262c'; words(g, '10:24', w * 0.1, h * 0.03, w * 0.4, h * 0.04); g.strokeStyle = '#c8322b'; g.lineWidth = w * 0.045; g.beginPath(); g.arc(w / 2, h * 0.3, w * 0.22, 0, 7); g.moveTo(w * 0.36, h * 0.23); g.lineTo(w * 0.64, h * 0.37); g.stroke();
    g.fillStyle = '#3a3f46'; words(g, text, w / 2, h * 0.5, w * 0.7, h * 0.05, { align: 'center', lines: 2, weight: 'normal' }); g.fillStyle = '#2f6fd0'; g.fillRect(w * 0.15, h * 0.8, w * 0.7, h * 0.09); g.fillStyle = '#fff'; words(g, 'OK', w / 2, h * 0.825, w * 0.6, h * 0.045, { align: 'center' });
  }, { pos: [0, 7.8, 0.43], kind: 'gloss', glow: 0.9 });
  return group(put(group(box(7.8, 15.6, 0.8, mat('gloss', '#1c1e22'), [0, 7.8, 0], 0.4), face), [0, 0.8, 0], [-0.42, 0, 0]), box(6, 1, 6, mat('plastic', '#d8d6d0'), [0, 0.5, -1.4], 0.4), box(4, 7, 0.8, mat('plastic', '#d8d6d0'), [0, 4, -3], 0.3));
}
const burntMatch = (R) => group(rod([-2.4, 0.2, 0], [1.1, 0.2, 0], 0.16, mat('wood', '#dcc093')), rod([1.1, 0.2, 0], [2.4, 0.35, R.u(-0.3, 0.3)], 0.15, mat('matte', '#1c1917')), ball(0.28, mat('matte', '#0f0d0c'), [2.4, 0.38, 0]));

/** Things as they lie in a new pack: a white carton, a kraft carton, a bag, a wrapped block. */
const packed = (kind, x, z) => kind === 0 ? [box(8, 5, 7.4, mat('paper', '#f1efe9'), [x, 3.4, z], 0.2), box(1.6, 0.06, 7.4, mat('paper', '#cfcabd'), [x, 5.93, z], 0.02)] : kind === 1 ? [box(8.2, 4.4, 7.6, mat('cardboard', '#b8935f'), [x, 3.1, z], 0.2), box(8.2, 0.06, 1.5, mat('satin', '#d9c49a'), [x, 5.33, z], 0.02)] : kind === 2 ? [blob([{ ell: [x, 3.2, z], s: [4.1, 2.6, 3.8] }, { box: [x, 5.2, z - 2.4], s: [3.4, 0.5, 0.8], r: 0.3, k: 1.2 }], mat('foil', '#c9ccd0'), { res: 34 })] : [box(7.6, 4.6, 7, mat('satin', '#8f959c'), [x, 3.2, z], 1.2), box(7.9, 0.5, 1.2, mat('paper', '#e9e5da'), [x, 5.3, z], 0.1)];
/** An opened pack: a moulded tray with six places, `gone` of them empty. */
function openPack(spec, gone, R) {
  const base = lum(spec.hex) > 0.12 ? spec.hex : '#8a7f70', w = 34, d = 23, g = group(box(w, 0.6, d, mat('paper', base), [0, 0.3, 0], 0.2)), wall = mat('paper', base), insert = mat('matte', '#e9e5da');
  for (const s of [-1, 1]) g.add(box(w, 6, 0.6, wall, [0, 3, s * d / 2], 0.2), box(0.6, 6, d, wall, [s * w / 2, 3, 0], 0.2)); for (const z of [-d / 2 + 1, 0, d / 2 - 1]) g.add(box(w - 1, 4.4, 1.6, insert, [0, 2.6, z], 0.3)); for (const x of [-w / 2 + 1, -w / 6, w / 6, w / 2 - 1]) g.add(box(1.6, 4.4, d - 1, insert, [x, 2.6, 0], 0.3));
  for (let i = 0; i < 6; i++) { const x = ((i % 3) - 1) * (w / 3 - 0.2), z = i < 3 ? -5.6 : 5.6, empty = gone.includes(i); g.add(box(9, 0.3, 8.6, mat('matte', empty ? '#3a352e' : '#d8d2c4'), [x, 0.75, z], 0.1)); if (!empty) g.add(...packed((i * 5 + R.int(0, 3)) % 4, x, z)); }
  const face = print(w - 2, d - 2, 26, packArt({ hex: base, label: spec.title || spec.family.replace(/_/g, ' '), colour: '' }, {}), { pos: [0, d / 2, 0.35] }); g.add(put(group(box(w, d, 0.6, wall, [0, d / 2, 0], 0.2), face), [0, 5.6, -d / 2 - 0.4], [-0.24, 0, 0])); return g;
}
/** An opened pack with one of its things lying before it, snapped in two. */
function brokenPiece(spec, R) {
  const m = mat('satin', '#8f959c'), raw = mat('matte', '#d9cdb8'), half = (s) => group(blob([{ box: [s * 2.4, 2.4, 0], s: [2.3, 2.3, 3.6], r: 0.9 }, { ell: [0, 3.6, 1.4], s: [0.9, 1.4, 1.2], sub: s > 0, k: 0.2 }, { ell: [0, 1.6, -1.2], s: [0.8, 1.2, 1.3], sub: s < 0, k: 0.2 }], m, { res: 44 }), box(0.12, 3.4, 5.6, raw, [s * 0.14, 2.4, 0], 0.05));
  const crumbs = Array.from({ length: 7 }, () => put(blob([{ box: [0, 0, 0], s: [R.u(0.2, 0.6), 0.2, R.u(0.2, 0.5)], r: 0.1 }], m, { res: 10 }), [R.u(-4, 5), 0.2, 19 + R.u(-3, 5)], [0, R.u(0, 3), 0])); return group(openPack(spec, [R.int(3, 5)], R), put(half(-1), [-2.6, 0, 18], [0, 0.35, 0]), put(half(1), [2.2, 0, 19], [0, -0.3, 0]), crumbs);
}
/** What came and what should have come, when things of a set are missing; null when a part of the product itself is. */
function shortSet(spec, R, parts) {
  const n = setCount(spec.title), wear = outfit(spec.family, spec.title), f = spec.family; if (f === 'shoe' || f === 'boot') return null;
  if (wear) { const all = wear.map(([family, title]) => ({ family, title })); return { all, got: all.slice(0, -1), says: ['Set', `${all.length} pieces`] }; }
  if (n && f !== 'tool' && n > 1 && n <= (WORN.includes(f) ? 10 : 6)) return { all: n, got: n - 1, says: ['Set', `${n} pieces`] };
  if (parts || f === 'book' || (WORN.includes(f) && !n)) return null;
  const a = R.int(0, 5); return { all: [openPack(spec, [], R)], got: [openPack(spec, [a, (a + R.int(1, 5)) % 6], R)], says: quantity(spec.title) ? ['Contents', quantity(spec.title)] : ['Set', 'complete'], tray: true };
}

/** What else to do for this defect on this product, or null for the general way: `swap` builds another object, `after` works on it. */
export function special(spec, p, R) {
  const kind = spec.subject, f = spec.family, S = R.sub('case');
  const short = kind === 'missing_part' ? shortSet(spec, S, p.userData.parts.length > 0) : null; if (short) return { short, view: short.tray ? { el: S.u(40, 58), az: S.u(-16, 16) } : {} };
  if (f === 'book' && kind === 'missing_part') return { swap: () => openBook(spec, S), size: 1 };
  if (f === 'book' && kind === 'loose_part') return { swap: () => looseBook(spec, S), size: 1 };
  if (p.userData.sole && ['loose_part', 'peeling'].includes(kind)) return { before: () => soleOff(p, S), view: { el: S.u(12, 24), az: S.u(-24, 24) } };
  if (WORN.includes(f) && kind === 'loose_part') return { near: (st) => looseButton(st, p, S, false) };
  if (WORN.includes(f) && kind === 'missing_part') return { near: (st) => looseButton(st, p, S, true) };
  if (kind === 'leak' && FILLED.includes(f)) return { near: (st) => stuffing(st, p, S), after: true };
  if (kind === 'leak' && f === 'ball') return { before: () => { const d = size(p), r = d.y / 2; deform(p, (v) => { const t = clamp(v.y / d.y), cave = clamp(1 - Math.hypot(v.x + r * 0.15, v.z - r * 0.2) / (r * 0.95)); const w = 1 + 0.2 * Math.sin(t * Math.PI); v.x *= w; v.z *= w; v.y = v.y * 0.62 - (t > 0.5 ? r * 0.75 * cave * cave * (3 - 2 * cave) : 0); }); } };
  if (kind === 'dead' && f === 'grill') return { before: (st) => { const d = size(p); for (let i = 0; i < 8; i++) st.add(drop(put(burntMatch(S), null, null, 2.2), S.u(-0.3, 0.3) * d.x, d.z / 2 + S.u(6, 22), S.u(0, 6))); } };
  if (kind === 'dead' && DRY.includes(f)) return { before: (st) => { const d = size(p), o = group(dryTest(spec, S)); st.add(drop(o, d.x / 2 + 15, d.z * 0.1 + 2, S.u(-0.2, 0.2))); } };
  if (kind === 'loose_part' && (['box_pack', 'other'].includes(f) || boxed(f, spec.title)) && !p.userData.parts.length) return { swap: () => brokenPiece(spec, S), size: 1 };
  const online = f !== 'gadget' || /smart|tracker|doorbell|hub|bluetooth|wireless|projector|robot|wi-fi|dongle|thermostat/i.test(spec.title);
  if (kind === 'dead' && PAIRED[f] && online) return { before: (st) => { const d = size(p), side = S.sign(); st.add(drop(phoneSays(PAIRED[f]), side * (d.x / 2 + 6.5), Math.min(d.z * 0.3, 8), -side * 0.25)); } };
  return null;
}
