// What stands in the picture for each kind of scene, and how the phone is held.
import { THREE, V, lathe, rng, group, put, clamp, mix, box, mat, words, deform, fbm, canvas, print, lum, hexRgb, rgbHex, blend } from './util.js';
import { Stage } from './stage.js';
import { build, placeFor, FLAT, HANGS } from './build.js';
import { applyDefect, orderPage, showPaper, many, tape, tapeCase, powerStrip, other, size, stick, spot } from './defects.js';
import { carton, packArt } from './home.js';
import { LIFE } from './life.js';
import { special } from './cases.js';
import { listedInches, quantity } from './title.js';

export function phone(R, family, room, more = {}) {
  const flat = FLAT.has(family), big = ['floor', 'driveway', 'deck'].includes(room) && !flat;
  return { az: R.u(-38, 38), el: flat ? R.u(46, 74) : family === 'table' ? R.u(26, 38) : big ? R.u(16, 34) : R.u(20, 42), roll: R.n() * 4, fov: R.u(54, 66), fill: R.u(0.92, 1.14), portrait: R.chance(0.35), shift: [R.u(-0.1, 0.1), R.u(-0.08, 0.08)], ...more };
}
const extent = (o) => Math.max(...size(o).toArray());
/** Household things at the edge of small scenes, behind the product. */
function clutter(st, p, R) {
  const S = R.sub('clutter'); if (st.back > -40 || S.chance(0.35)) return; const b = new THREE.Box3().setFromObject(p, true), big = extent(p); if (big > 70 || big < 8) return;
  const n = S.int(1, 2); for (let i = 0; i < n; i++) { const side = i ? -1 : 1, [family, hex, title] = S.pick([['planter', '#c9bda8', ''], ['book', '#5e6f7c', 'Garden Notes'], ['jar', '#cbb391', 'candle glass'], ['decor', '#9a8f80', 'candle'], ['stationery', '#6c7f72', 'Notes']]), o = build({ family, hex, title }, S.sub(i)); o.position.set(side * (Math.max(-b.min.x, b.max.x) + S.u(12, 26)), st.surface === 'duvet' ? 0.5 : 0, b.min.z - S.u(12, 26)); o.rotation.y = S.u(0, 6); if (st.surface !== 'duvet' || family === 'book' || family === 'stationery') st.behind(o); }
}

function stageFor(spec, R, { hang = false, room = null, far = null } = {}) {
  const st = new Stage(R, { room: room ?? (hang ? 'floor' : placeFor(spec.family, R)), quality: spec.quality, far: hang ? 4 : far }); st.spec = spec; return st;
}
function fine(spec, R) {
  const hang = HANGS.has(spec.family) && R.chance(0.3), st = stageFor(spec, R, { hang }), p = build(spec, R, { hang }); if (hang) p.position.set(0, 70, -1); else p.rotation.y = R.u(-0.4, 0.4);
  st.add(p); st.aim(phone(R, spec.family, st.room, hang ? { el: R.u(-4, 10), az: R.u(-22, 22), portrait: true } : {})); if (!hang) clutter(st, p, R); return st;
}

const ALTER = ['#c0392b', '#d98a2b', '#e6cf4a', '#4f8f4a', '#2f7f8f', '#2f4f9a', '#7a4a9a', '#d77fa1', '#8a5a3a', '#e9e4d8', '#2a2c31', '#8f959c'];
const apart = (a, b) => Math.hypot(...hexRgb(a).map((v, i) => v - hexRgb(b)[i]));
export const actualHex = (spec, R) => spec.params.actual_hex ?? R.sub('alter').pick(ALTER.filter((h) => apart(h, spec.hex) > 130));

/** No length in the listing, so no number in the picture: the thing came far too small, next to a drinks can. */
function tiny(spec, R) {
  const st = stageFor(spec, R, { room: 'table' }), p = build(spec, R), big = extent(p); p.scale.setScalar(big > 40 ? 11 / big : Math.max(3.4 / big, 0.36)); p.rotation.y = R.u(-0.3, 0.3); const e = size(p), side = R.sign(), can = group(lathe([[0.1, 0.4], [2.6, 0.1], [3.3, 1.2], [3.3, 10.8], [2.7, 12], [2.75, 12.2], [2.55, 12.1], [2.5, 11.8], [0.1, 11.8]], mat('metal', R.pick(['#b23a34', '#3d6ea8', '#4f8f5f', '#c9ccd0']))), put(box(1.6, 0.12, 2.6, mat('metal', '#c4c6ca'), [0, 11.95, 0.4], 0.05)));
  st.add(p, put(can, [side * (e.x / 2 + 5.2), 0, -0.5])); const amount = quantity(spec.title); return [st, [['Size', amount || 'full size'], ...(spec.colour ? [['Color', spec.colour, spec.hex]] : [])]];
}
const papers = {
  wrong_item: (spec, R) => {
    const P = spec.params, got = { family: P.got_family ?? other[spec.family] ?? R.sub('got').pick(['planter', 'toy', 'book', 'lamp', 'headphones', 'shoe'].filter((f) => f !== spec.family)), hex: P.got_hex ?? actualHex(spec, R), title: P.got_title ?? '', colour: '', params: {} };
    const st = stageFor(got, R, { room: ['floor', 'table'][R.int(0, 1)] }), p = build(got, R), big = extent(p); p.rotation.y = R.u(-0.3, 0.3); st.add(p); if (big < 60) st.behind(put(carton(clamp(big * 1.2, 16, 56), clamp(big * 0.55, 9, 30), clamp(big * 0.8, 12, 40), { open: true }), [big * 0.25, 0, -(size(p).z / 2 + clamp(big * 0.8, 12, 40) * 0.95)], [0, 0.15, 0])); return [st, [...(spec.colour ? [['Color', spec.colour, spec.hex]] : []), ['Qty', '1']]];
  },
  colour_off: (spec, R) => { const real = { ...spec, hex: actualHex(spec, R), colour: '', title: '' }, st = stageFor(spec, R), p = build({ ...real, title: spec.title }, R); p.rotation.y = R.u(-0.3, 0.3); st.add(p); return [st, [['Color', (spec.colour || 'as shown').toUpperCase(), spec.hex], ['Qty', '1']]]; },
  size_off: (spec, R) => {
    if (!spec.params.measured && !spec.params.listed && !listedInches(spec.title)) return tiny(spec, R);
    const st = stageFor(spec, R, { room: ['bed'].includes(placeFor(spec.family, R)) ? 'bed' : null }), p = build(spec, R), d = size(p), tall = d.y > 1.5 * Math.max(d.x, d.z), deep = !tall && d.z > d.x * 1.15, len = tall ? d.y : deep ? d.z : d.x, inch = len / 2.54, said = spec.params.listed ?? listedInches(spec.title), scale = spec.params.measured ? spec.params.measured / inch : said ? Math.round(said * 0.68) / inch : 1; p.scale.setScalar(scale); const L = Math.max(1, Math.round(inch * scale)), listed = said ?? Math.max(L + 1, Math.round(L * 1.5)), e = size(p), wide = clamp(extent(p) * (tall ? 0.12 : 0.09), 1.2, 11), t = tape(L + Math.max(2, Math.ceil(L * 0.22)), { wide, step: L > 60 ? 6 : L > 26 ? 4 : L > 11 ? 2 : 1, shown: L }), T = (L + Math.max(2, Math.ceil(L * 0.22))) * 2.54;
    if (tall) { t.rotation.set(0, 0, HALF); t.children[0].rotation.set(0, 0, 0); t.position.set(-e.x / 2 - wide * 0.9, T / 2, e.z * 0.3); } else if (deep) { t.rotation.y = -HALF; t.position.set(-e.x / 2 - wide * 0.8, 0.35, -e.z / 2 + T / 2); } else t.position.set(-e.x / 2 + T / 2, 0.35, e.z / 2 + wide * 0.8); st.add(p, t); st.level = true; const ft = (n) => `${n} in`; return [st, [['Size', ft(listed)], ...(spec.colour ? [['Color', spec.colour, spec.hex]] : [])]];
  },
};
const HALF = Math.PI / 2;

/** The part that is missing leaves no trace on the product, so the order page shows what the set should hold. */
const needsPage = (p) => { const s = p.userData.parts; return s.length > 0 && !s.some((q) => q.sock); };

function crushed(spec, R) {
  const st = stageFor(spec, R, { room: R.pick(['floor', 'driveway', 'table']) }), e = size(build(spec, R)), m = clamp(extent(build(spec, R)), 18, 70) / Math.max(e.x, e.y, e.z), w = clamp(e.x * m * 1.1, 18, 74), h = clamp(e.y * m * 1.1, 13, 52), d = clamp(e.z * m * 1.1, 13, 50);
  const plain = R.chance(0.5), c = carton(w, h, d, { hex: plain ? null : blend(spec.hex, '#d8c8a8', 0.2), tape: plain, label: { w: w * 0.46, h: Math.min(h * 0.44, w * 0.3), x: -w * 0.22, y: h * 0.3, ppc: 420 / w, draw: (g, W, H) => { g.fillStyle = '#fbfaf5'; g.fillRect(0, 0, W, H); g.fillStyle = '#17181a'; words(g, spec.title || spec.family.replace(/_/g, ' '), W * 0.05, H * 0.08, W * 0.9, H * 0.24, { lines: 2 }); for (let i = 0; i < 34; i++) if ((i * 7) % 5 < 3) g.fillRect(W * (0.05 + i * 0.017), H * 0.62, W * 0.01, H * 0.26); } } }), s = Math.max(w, h, d), seed = R.int(1, 99);
  deform(c, (v) => { const r = Math.hypot((v.x - w / 2) / (0.62 * w), (v.y - h) / (0.95 * h), (v.z - d / 2) / (0.95 * d)), k = clamp(1 - r); if (k > 0) { const f = k * k * (3 - 2 * k), rid = Math.abs(Math.sin((v.x * 0.9 + v.y * 1.3 - v.z * 0.7) * (16 / s) + 5 * fbm(v.x * 5 / s + 9, (v.y + v.z) * 5 / s + 9, seed, 2))); v.x -= f * w * (0.24 + 0.09 * rid); v.y -= f * h * (0.46 + 0.16 * rid); v.z -= f * d * (0.3 - 0.12 * rid); } const top = clamp(1 - Math.hypot((v.x + w * 0.25) / (w * 0.4), v.z / (d * 0.5))) * clamp(v.y / h * 3 - 2); v.y -= top * h * 0.13; });
  c.rotation.y = R.u(-0.55, -0.15); st.add(c); st.aim(phone(R, 'box_pack', 'table', { az: R.u(-6, 26), el: R.u(26, 42), fill: 1.05 }));
  const corner = V(w * 0.2, h * 0.7, d / 2).applyMatrix4(c.matrixWorld), hh = spot(st, c, R, { size: 0.4, want: corner, prints: false }); if (hh) st.behind(stick(c, hh, s * 0.34, s * 0.13, canvas(512, 200, (g) => { g.fillStyle = '#15100b'; g.beginPath(); g.moveTo(10, 90); for (let i = 1; i < 14; i++) g.lineTo(i * 37, 92 - R.u(10, 60) * Math.sin((i / 14) * 3.14)); g.lineTo(500, 100); for (let i = 13; i > 0; i--) g.lineTo(i * 37, 108 + R.u(10, 60) * Math.sin((i / 14) * 3.14)); g.fill(); g.strokeStyle = '#a98d62'; g.lineWidth = 4; g.stroke(); }), { kind: 'cardboard' })); return st;
}

const besidePaper = (st, view, R, el) => { const side = R.sign(); st.aim({ ...view, portrait: false, fill: 0.66, fov: 60, roll: R.n() * 2.5, shift: [side * R.u(0.36, 0.44), R.u(-0.08, 0.08)] }); showPaper(st, el, side); return st; };
/** Turns the camera to the mark: close enough to see it, far enough to see what it is on. */
function closeUp(st, p, view, R) {
  const c = new THREE.Box3().setFromObject(p, true).getCenter(V()), n = st.near, big = extent(p), at = n ? c.lerp(n.point, 0.75) : st.lastMark ? c.lerp(st.lastMark, 0.7) : c;
  st.aim({ ...view, target: at, size: n ? n.size * 1.5 : st.markSize ? clamp(st.markSize * 2 * R.u(1.9, 2.7), 0, big * 1.15) : big, fill: 1 }); return st;
}

function defect(spec, R) {
  const kind = spec.subject; if (kind === 'crushed_box') return crushed(spec, R);
  if (papers[kind]) { const [st, facts] = papers[kind](spec, R), flat = FLAT.has(spec.family); return besidePaper(st, phone(R, spec.family, st.room, { az: st.level ? R.u(-8, 8) : R.u(-24, 24), el: st.level ? R.u(38, 56) : flat ? R.u(48, 66) : R.u(20, 36) }), R, orderPage(spec, R, facts)); }
  const st = stageFor(spec, R); let p = build(spec, R, { dead: kind === 'dead' }); const how = special(spec, p, R), early = ['bent', 'loose_part', 'missing_part', 'dead'].includes(kind) || how?.before;
  if (how?.short) { const { got, all, says } = how.short; p = many(spec, R, got); p.rotation.y = R.u(-0.2, 0.2); if (st.surface === 'duvet') p.position.y += 2.4; st.add(p); return besidePaper(st, phone(R, spec.family, st.room, how.view), R, orderPage(spec, R, [says, ['Qty', '1']], all)); }
  if (how?.swap) { p = group(how.swap()); p.rotation.y = R.u(-0.3, 0.3); st.add(p); st.aim(phone(R, 'book', st.room, { shift: [0, 0], el: R.u(42, 62) })); return st; }
  p.rotation.y = R.u(-0.3, 0.3); if (st.surface === 'duvet' && FLAT.has(spec.family)) p.position.y += 1; st.add(p); const view = phone(R, spec.family, st.room, early ? { fill: R.u(0.95, 1.1), shift: [0, 0], ...how?.view } : { shift: [0, 0] });
  if (how?.before) { how.before(st); return st.aim(view); }
  if (how?.near) { st.aim(view); st.near = how.near(st); return closeUp(st, p, view, R); }
  if (kind === 'bent') { const e = size(p); p.rotation.y = e.z > e.x && e.y < e.x * 1.25 ? HALF : 0; view.el = FLAT.has(spec.family) ? R.u(18, 32) : R.u(8, 22); view.az = R.u(-20, 20); }
  if (kind === 'dead') { const s = powerStrip(), e = size(p), k = clamp(extent(p) / 34, 0.55, 2.2); s.scale.setScalar(k); st.add(put(s, [e.x * 0.1, 0, e.z / 2 + 7 * k], [0, R.u(-0.2, 0.2), 0])); return st.aim(view); }
  const lost = kind === 'missing_part' && needsPage(p); if (early) { const s = p.userData.parts.find((q) => q.sock); if (kind !== 'bent' && s?.dir && Math.abs(s.dir[0]) > 0.5) view.az = Math.sign(s.dir[0]) * R.u(24, 48); st.aim(view); applyDefect(st, p, kind, R); }
  if (lost) return besidePaper(st, view, R, orderPage(spec, R, [['Set', 'as pictured'], ['Qty', '1']]));
  st.aim(view); if (early) return st;
  applyDefect(st, p, kind, R); return kind === 'leak' ? st : closeUp(st, p, view, R);
}

function useless(spec, R) {
  const kind = spec.subject || R.sub('useless').pick(['parcel', 'blur', 'floor', 'finger']), p = kind === 'floor' ? null : kind === 'parcel' ? carton(R.u(24, 44), R.u(14, 28), R.u(20, 34), { label: { w: 13, h: 9, x: -3, ppc: 30, draw: (g, w, h) => { g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, w, h); g.fillStyle = '#222'; for (let i = 0; i < 40; i++) if ((i * 7) % 5 < 3) g.fillRect(w * 0.08 + i * w * 0.021, h * 0.55, w * 0.012, h * 0.33); for (let i = 0; i < 4; i++) g.fillRect(w * 0.08, h * (0.1 + i * 0.1), w * (0.6 - (i % 2) * 0.2), h * 0.045); } } }) : build(spec, R);
  const st = stageFor(spec, R, { room: R.pick(['floor', 'table', 'driveway']) }); if (p) { p.rotation.y = R.u(-0.6, 0.6); st.add(p); }
  if (kind === 'floor') { st.aim({ target: V(R.u(-20, 20), 0, R.u(0, 30)), size: R.u(50, 110), el: R.u(50, 80), az: R.u(-30, 30), roll: R.u(-25, 25) }); st.shot = { blur: R.u(4, 14) }; } else st.aim(phone(R, 'box_pack', 'table', kind === 'blur' ? { shift: [R.u(-0.4, 0.4), R.u(-0.3, 0.3)] } : {}));
  if (kind === 'blur') st.shot = { blur: R.u(30, 55), defocus: 0.05, samples: 36 }; if (kind === 'finger') st.shot = { thumb: R.u(0.75, 0.95), blur: 3 }; return st;
}

export function compose(spec) {
  spec.params ??= {}; const R = rng(`${spec.seed}/${spec.sku}/${spec.shows}/${spec.subject}`);
  if (spec.shows === 'defect') return defect(spec, R);
  if (spec.shows === 'circumstance') { const st = LIFE[spec.subject](spec, R); if (st.paper) showPaper(st, ...st.paper); return st; }
  return spec.shows === 'useless' ? useless(spec, R) : fine(spec, R);
}
