// Kitchen, furniture, storage, packs and consumables.
import { THREE, V, mat, box, cyl, ball, lathe, tube, rod, extrude, ring, print, wrapLabel, blob, cloth, group, put, words, darker, lighter, contrast, lum } from './util.js';
import { has, fill } from './wear.js';
import { surfaceMat } from './stage.js';
import { quantity } from './title.js';

/** Open tray with thick walls. */
export function tray(w, h, d, t, m) {
  return group(box(w, t, d, m, [0, t / 2, 0], t / 2.2), box(w, h, t, m, [0, h / 2, d / 2 - t / 2], t / 2.2), box(w, h, t, m, [0, h / 2, -d / 2 + t / 2], t / 2.2), box(t, h, d, m, [w / 2 - t / 2, h / 2, 0], t / 2.2), box(t, h, d, m, [-w / 2 + t / 2, h / 2, 0], t / 2.2));
}
/** Shop pack artwork: colour field, name, a band and small print. */
export function packArt(c, { base = c.hex, small = '', round = 0 } = {}) { // `round`: share of a wrapped label to leave free at both sides, where it turns away
  return (g, w0, h) => {
    let w = w0;
    const ink = contrast(base), second = lum(base) > 0.5 ? darker(base, 0.35) : lighter(base, 0.55);
    g.fillStyle = base; g.fillRect(0, 0, w, h); g.fillStyle = second; g.fillRect(0, h * 0.64, w, h * 0.045); g.globalAlpha = 0.25; g.beginPath(); g.arc(w * 0.8, h * 0.95, Math.min(w, h) * 0.35, 0, 7); g.fill(); g.globalAlpha = 1;
    if (round) { g.translate(w * round, 0); w *= 1 - 2 * round; }
    g.fillStyle = ink; words(g, c.label, w * 0.08, h * 0.09, w * 0.84, Math.min(h * 0.17, w * 0.17), { lines: 4 });
    g.fillStyle = ink; words(g, small || quantity(c.label) || c.colour, w * 0.08, h * 0.74, w * 0.8, Math.min(h, w) * 0.07, { weight: 'normal', lines: 2 });
    for (let i = 0; i < 3; i++) g.fillRect(w * 0.08, h * (0.86 + i * 0.03), w * (0.5 - i * 0.09), Math.max(1, h * 0.008));
  };
}
export const cord = (from, m = mat('rubber', '#1d1d1f'), len = 1) => group(tube([from, [from[0] - 4 * len, 0.7, from[2] - 5], [from[0] - 12 * len, 0.35, from[2] - 2], [from[0] - 17 * len, 0.35, from[2] + 5], [from[0] - 25 * len, 0.35, from[2] + 1]], 0.34, m), box(3.2, 2.2, 2.6, m, [from[0] - 26.4 * len, 1.1, from[2] + 0.4], 0.5));
const panelText = (g, w, h, t, color, size = 0.6) => { g.fillStyle = color; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `bold ${h * size}px "JetBrains Mono"`; g.fillText(t, w / 2, h / 2); };
export const display = (w, h, text, pos, { rot = null, color = '#6fe0ff', on = true } = {}) => print(w, h, Math.max(24, 60 / h), (g, W, H) => { g.fillStyle = '#0b0d10'; g.fillRect(0, 0, W, H); if (on) panelText(g, W, H, text, color); }, { pos, rot, kind: 'gloss', glow: on ? 0.8 : 0 });

const panIn = (c) => mat(has(c, 'copper') ? 'hammered' : has(c, 'steel', 'stainless') ? 'metal' : 'matte', has(c, 'copper', 'steel', 'stainless') ? '#c9c6c0' : '#2a2a2c', { roughness: 0.36 });
export const kitchen = {
  pan: (c, R0 = 13) => {
    const out = mat(has(c, 'copper', 'steel', 'stainless', 'aluminum') ? 'metal' : has(c, 'cast iron') ? 'matte' : 'enamel', c.hex), k = R0 / 13;
    const body = lathe([[0.1, 0.25], [9.6 * k, 0.25], [11.2 * k, 1], [13 * k, 5.2], [13.35 * k, 5.4], [13.2 * k, 5.6], [12.6 * k, 5.2], [10.8 * k, 1.5], [9.4 * k, 0.9], [0.1, 0.9]], out);
    const inside = lathe([[0.1, 0.98], [9.35 * k, 0.98], [10.75 * k, 1.6], [12.5 * k, 5.1]], panIn(c));
    const handle = group(box(6, 1.1, 2.4, mat('metal', '#bfc0c2'), [15 * k, 4.6, 0], 0.4, [0, 0, 0.12]), blob([{ cap: [[17.5 * k, 5, 0], [31 * k, 7.6, 0]], r: 1.25, r2: 1.5 }], mat('matte', '#232325'), { res: 40 }));
    c.part(handle, { sock: [12.9 * k, 3.7, 0], dir: [1, 0, 0], r: 0.9 });
    const rivets = [0.9, -0.9].map((z) => ball(0.42, mat('chrome', '#ccc'), [12.1 * k, 4, z])), g = group(body, inside, handle, rivets); g.rotation.y = -0.7; return group(g);
  },
  pot: (c) => {
    const m = mat(has(c, 'steel', 'stainless', 'alumin') ? 'metal' : 'enamel', c.hex), body = lathe([[0.1, 0.2], [10.6, 0.2], [11.6, 1.2], [11.9, 6], [11.9, 13], [12.2, 13.3], [11.4, 13.4], [11.3, 2], [10, 1], [0.1, 0.9]], m);
    const lid = lathe([[12, 13.4], [12.1, 13.9], [9, 15.4], [4, 16.6], [0.1, 16.9]], m), knob = group(cyl(0.7, 0.9, 1.4, mat('chrome', '#ccc'), [0, 17.4, 0]), lathe([[0.1, 18], [1.9, 18.2], [2.2, 19], [1.6, 19.6], [0.1, 19.7]], mat('chrome', '#c9c9c9')));
    c.part(knob, { sock: [0, 16.95, 0], dir: [0, 1, 0], r: 0.7 });
    return group(body, lid, knob, [1, -1].map((s) => tube([[s * 11.6, 9.6, -3.4], [s * 14.4, 10, -3], [s * 15, 10.1, 0], [s * 14.4, 10, 3], [s * 11.6, 9.6, 3.4]], 0.75, m)));
  },
  baking_tin: (c) => {
    const m = mat('metal', c.hex, { roughness: 0.4 });
    if (has(c, 'muffin', 'cupcake')) {
      const xs = [-12, 0, 12], zs = [-6.3, 6.3], g = group(extrude([[-19, -13], [19, -13], [19, 13], [-19, 13]], 0.3, m, { bevel: 0.2, rot: [1.5708, 0, 0], pos: [0, 4, 0], holes: xs.flatMap((x) => zs.map((y) => Array.from({ length: 24 }, (_, i) => [x + 4.6 * Math.cos(i * 0.2618), y + 4.6 * Math.sin(i * 0.2618)]))) }));
      for (const x of xs) for (const z of zs) g.add(lathe([[4.7, 4.1], [3.7, 0.4], [3.3, 0.15], [0.1, 0.15]], m, [x, 0, z])); return g;
    }
    return group(tray(36, 5.5, 25, 0.45, m), [1, -1].map((s) => box(4.5, 0.4, 13, m, [s * 19.4, 5.2, 0], 0.18)));
  },
  kettle: (c) => {
    const m = mat(has(c, 'glass') ? 'glass' : has(c, 'steel', 'stainless') ? 'metal' : 'enamel', c.hex), black = mat('matte', '#242426');
    const lid = group(lathe([[6.1, 20.6], [5, 21.8], [0.1, 22.3]], black), ball(1.1, black, [0, 22.9, 0]));
    const handle = tube([[-6.4, 18.8, 0], [-11, 20, 0], [-13.4, 16, 0], [-12.6, 9, 0], [-8.3, 6, 0]], 1.05, black); c.part(handle, { sock: [-8.3, 7, 0], dir: [-1, 0, 0], r: 1 });
    const g = group(cyl(8.6, 9, 2.2, black, [0, 1.1, 0]), lathe([[0.1, 2.3], [8.5, 2.4], [9, 4], [8.6, 10], [7, 17], [6.2, 20.6]], m), lid, handle, blob([{ cap: [[5.4, 13, 0], [10.8, 19, 0]], r: 2.6, r2: 1.3 }, { ell: [11.6, 20.2, 0], s: [1.6, 1.1, 0.9], sub: true, k: 0.2 }], m, { res: 36 }));
    if (!has(c, 'stove', 'teapot', 'whistling')) g.add(cord([-8, 1, -4]));
    return group(put(g, null, [0, 0.35, 0]));
  },
  coffee_machine: (c) => {
    const m = mat(has(c, 'steel', 'stainless') ? 'metal' : 'plastic', c.hex), black = mat('matte', '#1f1f21');
    const jug = group(lathe([[0.1, 0.3], [6, 0.4], [7, 3], [6.8, 8], [5, 11.6], [5.2, 12.4]], mat('glass', '#cfd8dc', { opacity: 0.35 }), [0, 3.6, 4.5]), lathe([[0.1, 0.5], [5.8, 0.6], [6.7, 3], [6.6, 6]], mat('gloss', '#2c1a10'), [0, 3.6, 4.5]), cyl(5.4, 5.4, 1.4, black, [0, 16.4, 4.5]), tube([[5.4, 15.4, 5], [10.4, 14.8, 7.4], [10, 9, 7.4], [6.4, 7, 5.4]], 0.7, black)); c.part(jug, { gone: true });
    return group(box(24, 3.4, 26, m, [0, 1.7, 0], 1.2), box(24, 34, 9, m, [0, 17, -8.5], 1.6), box(24, 13, 25, m, [0, 28.5, 0], 1.8), cyl(4.2, 3, 3.6, black, [0, 20.4, 4.5]), jug, display(7, 3, '6:42', [-3.5, 29.5, 12.56], { on: !c.dead }), [5, 8.4].map((x) => cyl(0.95, 0.95, 0.7, mat('chrome', '#bbb'), [x, 29.5, 12.6], [1.5708, 0, 0])), cyl(5.6, 5.6, 0.4, black, [0, 3.5, 4.5]), cord([-12, 2, -9]));
  },
  blender: (c) => {
    const m = mat('plastic', c.hex), black = mat('matte', '#1f1f21'), clear = mat('glass', '#d9e6ea', { opacity: 0.5 }), lid = group(cyl(7.7, 7.3, 1.8, black, [0, 40.6, 0]), cyl(2.6, 3, 2, black, [0, 42.2, 0]));
    const knob = group(cyl(2.3, 2.5, 1.4, mat('chrome', '#bbb'), [0, 7, 9.1], [1.5708, 0, 0]), box(0.4, 1.8, 0.4, black, [0, 7.4, 9.9], 0.1)); c.part(knob, { sock: [0, 7, 8.5], dir: [0, 0, 1], r: 1 });
    const jar = lathe([[4.2, 14.5], [5.2, 16], [7.2, 38], [7.5, 39.8]], mat('glass', '#d9e6ea', { opacity: 0.3 })), blades = group([0, 1.57, 3.14, 4.71].map((a) => box(3.2, 0.2, 0.9, mat('chrome', '#ddd'), [1.6 * Math.cos(a), 17, 1.6 * Math.sin(a)], 0.05, [0.2, -a, 0.35])));
    return group(blob([{ cap: [[0, 0.5, 0], [0, 10, 0]], r: 9.4, r2: 6 }, { box: [0, -8, 0], s: [20, 8, 20], sub: true, k: 0.3 }], m, { res: 44 }), cyl(5.6, 6.2, 2.4, black, [0, 14.4, 0]), jar, blades, box(0.9, 16, 2.6, clear, [10.6, 28, 0], 0.4), box(4, 1.4, 2, clear, [8.7, 36, 0], 0.4), box(4.6, 1.4, 2, clear, [8.2, 20.4, 0], 0.4), lid, knob, [5, -5].map((x) => box(1.6, 1, 0.8, black, [x, 5.4, 8.2], 0.3)), cord([-6, 1.4, -7]));
  },
  appliance_box: (c) => {
    const m = mat(has(c, 'steel', 'stainless') ? 'metal' : 'plastic', c.hex), black = mat('gloss', '#1c1c1f'), grey = mat('matte', '#2b2b2e'), bright = mat('chrome', '#bbb');
    if (has(c, 'toaster') && !has(c, 'oven')) { const lever = box(3.4, 1.6, 2.6, grey, [15.2, 12, 0], 0.6); c.part(lever, { sock: [14.2, 12, 0], dir: [1, 0, 0], r: 0.8 }); return group(box(28, 18, 16, m, [0, 10, 0], 4), [3.2, -3.2].map((z) => box(22, 0.6, 2.8, black, [0, 19, z], 0.2)), lever, cyl(1.7, 1.7, 1.2, bright, [9, 5.4, 8.2], [1.5708, 0, 0]), [-10, 10].map((x) => box(4, 1.4, 12, grey, [x, 0.7, 0], 0.5)), cord([-13, 1.4, -5])); }
    if (has(c, 'microwave', 'oven')) { const knob = cyl(1.9, 2, 1.8, bright, [18.5, 7, 17.3], [1.5708, 0, 0]); c.part(knob, { sock: [18.5, 7, 16.7], dir: [0, 0, 1], r: 0.9 }); return group(box(46, 27, 33, m, [0, 14.5, 0], 1.4), box(31, 21, 0.6, black, [-5.5, 14.5, 16.6], 0.4), rod([8.8, 5.5, 18.2], [8.8, 23.5, 18.2], 0.75, mat('chrome', '#c8c8c8')), display(8, 3.4, '12:00', [17.2, 23, 16.56], { on: !c.dead }), [18, 14.6].flatMap((y) => [13.6, 17.2, 20.8].map((x) => box(2.6, 2.4, 0.4, grey, [x, y, 16.6], 0.2))), knob, cord([-22, 1.4, -12])); }
    const handle = group(box(3.4, 3.4, 5, grey, [0, 12, 17.6], 1.2), box(9, 6, 1.4, grey, [0, 12, 14.6], 0.6)); c.part(handle, { sock: [0, 12, 14.4], dir: [0, 0, 1], r: 1.4 });
    return group(blob([{ box: [0, 16, 0], s: [13.5, 16, 14], r: 6 }], m, { res: 46 }), box(20, 14, 0.8, mat('plastic', darker(c.hex, 0.2)), [0, 10.6, 13.9], 0.4), handle, display(10, 4.4, '375', [0, 25, 14.02], { on: !c.dead }), [-7.4, 7.4].map((x) => ring(1.1, 0.16, bright, [x, 25, 13.9])), cord([-13, 1.6, -7]));
  },
};

const leg = (x, z, h, m, t = 2.2, splay = 0) => rod([x + splay * Math.sign(x), 0, z + splay * Math.sign(z)], [x, h, z], t, m, t * 1.35);
export const furniture = {
  chair: (c) => {
    const office = has(c, 'office', 'gaming', 'desk'), plush = has(c, 'uphol', 'accent', 'velvet'), m = mat(office || plush ? 'fabric' : 'wood', c.hex), wood = mat('wood', plush ? '#9b7650' : c.hex), black = mat('matte', '#222325');
    if (office) {
      const arm = (s) => group(box(5, 3, 24, black, [s * 27, 64, 2], 1.4), rod([s * 24, 46, 0], [s * 27, 63, 0], 1.5, black)), loose = arm(1); c.part(loose, { sock: [25, 47, 0], dir: [1, 0, 0], r: 1.6 });
      const base = [0, 1, 2, 3, 4].map((i) => { const a = i * 1.2566 + 0.3; return group(rod([0, 10, 0], [27 * Math.cos(a), 6.5, 27 * Math.sin(a)], 2, black), ball(3, mat('gloss', '#1b1b1d'), [27 * Math.cos(a), 3, 27 * Math.sin(a)])); });
      return group(base, rod([0, 9, 0], [0, 42, 0], 2.4, mat('chrome', '#aaa')), blob([{ box: [0, 46, 2], s: [25, 5, 25], r: 4.6 }], m, { res: 44 }), blob([{ box: [0, 82, -22], s: [23, 30, 4.4], r: 4.3 }], m, { res: 44 }), loose, arm(-1));
    }
    const front = leg(-18, 17, 44, wood); c.part(front, { sock: [-18, 44, 17], dir: [0, 0, 1], r: 1.2, tilt: true });
    return group(box(42, 3.6, 40, m, [0, 46, 0], 1.4), front, leg(18, 17, 44, wood), [18, -18].map((x) => rod([x, 0, -18], [x * 0.96, 90, -22], 1.9, wood)), [58, 70, 82].map((y) => box(35, 6, 1.6, m, [0, y, -20.6 - (y - 58) * 0.05], 0.7)), rod([18, 20, 17], [18, 20, -18], 1, wood));
  },
  table: (c) => { const glass = has(c, 'glass'), m = mat(glass ? 'glass' : 'wood', c.hex), wood = mat('wood', glass ? '#6b5240' : darker(c.hex, 0.12)), l = leg(-43, 24, 44, wood, 2, 2); c.part(l, { sock: [-43, 42, 25], dir: [0, 0, 1], r: 1.5, tilt: true }); return group(box(100, 3.2, 60, m, [0, 45.6, 0], 0.9), box(82, 6, 1.8, wood, [0, 41, 23], 0.4), box(82, 6, 1.8, wood, [0, 41, -23], 0.4), l, leg(43, 24, 44, wood, 2, 2), leg(-43, -24, 44, wood, 2, 2), leg(43, -24, 44, wood, 2, 2)); },
  shelf: (c) => { const m = mat('wood', c.hex), g = group(box(2, 120, 28, m, [-34, 60, 0], 0.3), box(2, 120, 28, m, [34, 60, 0], 0.3), box(66, 120, 0.6, mat('wood', darker(c.hex, 0.15)), [0, 60, -13.6], 0.2)); [2, 31, 60, 89, 119].forEach((y, i) => { const s = box(66, 2, 27, m, [0, y, 0], 0.3); if (i === 2) c.part(s, { sock: [-32.9, y, 6], dir: [1, 0, 0], r: 1 }); g.add(s); }); return g; },
  sofa: (c) => { const m = mat(has(c, 'leather') ? 'leather' : 'fabric', c.hex), wood = mat('wood', '#5d4330'), b = (s, p, r) => blob([{ box: p, s, r }], m, { res: 40 }), l = leg(-86, 36, 14, wood, 2.4); c.part(l, { sock: [-86, 15, 41], dir: [0, 0, 1], r: 1.8, tilt: true }); return group(b([95, 12, 42], [0, 26, 0], 4), b([12, 24, 43], [-88, 39, 0], 6), b([12, 24, 43], [88, 39, 0], 6), b([88, 30, 10], [0, 58, -33], 7), [-38, 38].map((x) => b([37, 8, 34], [x, 44, 5], 6)), [-38, 38].map((x) => put(b([36, 20, 8], [0, 0, 0], 7), [x, 68, -19], [-0.18, 0, 0])), l, leg(86, 36, 14, wood, 2.4), leg(-86, -36, 14, wood, 2.4), leg(86, -36, 14, wood, 2.4)); },
  lamp: (c) => { const shade = lathe([[13.6, 32], [9.2, 50]], mat('fabric', '#f3e6cc', { emissive: new THREE.Color('#ffc777'), emissiveIntensity: c.dead ? 0 : 0.9 }), null, { sharp: true }); c.part(shade, { sock: null }); return group(lathe([[0.1, 0.2], [7.6, 0.4], [8, 1.6], [4, 3], [5.4, 9], [7, 15], [4.4, 21], [1.6, 24], [1.2, 26]], mat('ceramic', c.hex)), rod([0, 25, 0], [0, 38, 0], 0.7, mat('metal', '#a08a5c')), ball(3, mat('gloss', '#f7f4ea', { emissive: new THREE.Color('#ffe2ae'), emissiveIntensity: c.dead ? 0 : 3 }), [0, 41, 0]), shade, cord([-6, 1, -4])); },
  decor: (c) => {
    if (has(c, 'frame', 'print', 'art', 'poster', 'mirror')) {
      const m = mat('wood', c.hex), pic = print(30, 40, 14, (g, w, h) => { const s = g.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#e9d8b8'); s.addColorStop(0.55, '#cf9f86'); s.addColorStop(0.56, '#4c6b78'); s.addColorStop(1, '#2f4752'); g.fillStyle = '#f5f2ea'; g.fillRect(0, 0, w, h); g.fillStyle = s; g.fillRect(w * 0.12, h * 0.1, w * 0.76, h * 0.8); g.fillStyle = '#f7ecd6'; g.beginPath(); g.arc(w * 0.62, h * 0.36, w * 0.1, 0, 7); g.fill(); }, { pos: [0, 22, 0.4], kind: 'gloss' }), b = (w, h, x, y) => box(w, h, 2.4, m, [x, y, 0.4], 0.5);
      return group(put(group(b(36, 3, 0, 1.6), b(36, 3, 0, 42.4), b(3, 44, -16.5, 22), b(3, 44, 16.5, 22), box(32, 42, 0.8, mat('cardboard', '#8d7350'), [0, 22, -0.4]), pic), null, [-0.2, 0, 0]), rod([0, 24, -5], [0, 0, -15], 0.6, m));
    }
    if (has(c, 'candle')) return group(lathe([[0.1, 0.2], [4.6, 0.2], [4.8, 1], [4.8, 9.6], [4.4, 9.7], [4.3, 8], [0.1, 7.9]], mat('ceramic', c.hex)), cyl(4.3, 4.3, 0.3, mat('matte', '#f4ecd8'), [0, 8, 0]), rod([0, 8, 0], [0.2, 9.4, 0], 0.12, mat('matte', '#2b2622')), wrapLabel(4.8, 5, 2.2, 40, packArt(c, { round: 0.2, base: '#f5f1e8' }), [0, 5, 0]));
    return group(lathe([[0.1, 0.2], [5.4, 0.3], [8, 5], [9.4, 12], [7.4, 19], [3.8, 24], [3.6, 28], [5, 30.4], [4.5, 30.6], [3.1, 28], [3.2, 24], [6, 19], [0.1, 10]], mat('ceramic', c.hex)), [[6, 8.25], [9, 9], [12, 9.36]].map(([y, r]) => ring(r, 0.12, mat('ceramic', lighter(c.hex, 0.5)), [0, y, 0], [1.5708, 0, 0])));
  },
  rug: (c) => group(cloth(150, 100, (g) => { const a = c.hex, b = lum(a) > 0.5 ? darker(a, 0.4) : lighter(a, 0.55); g.fillStyle = '#e9e1d0'; for (let y = 1; y < 100; y += 1.5) { g.fillRect(-75, y, 4, 0.7); g.fillRect(71, y, 4, 0.7); } g.fillStyle = a; g.fillRect(-71, 0, 142, 100); g.strokeStyle = b; g.lineWidth = 2.6; g.strokeRect(-64, 7, 128, 86); g.lineWidth = 1; g.strokeRect(-60, 11, 120, 78); for (let i = -2; i <= 2; i++) for (let j = 0; j < 3; j++) fill(g, [[i * 22.5, 21 + j * 20], [i * 22.5 + 9, 30 + j * 20], [i * 22.5, 39 + j * 20], [i * 22.5 - 9, 30 + j * 20]], (i + j) % 2 ? b : lighter(b, 0.25)); }, { kind: 'fleece', thick: 0.8, wrinkle: 0.35, seed: c.R.int(1, 99) })),
  storage_box: (c) => { const m = mat(has(c, 'fabric', 'basket') ? 'fabric' : 'plastic', c.hex), pale = mat('plastic', lighter(c.hex, 0.25)), lid = group(box(41, 1.8, 29, pale, [0, 24, 0], 0.7), box(34, 1, 22, pale, [0, 25.2, 0], 0.4)); c.part(lid, { gone: true }); return group(tray(38, 23, 26, 0.8, m), lid, [1, -1].map((s) => box(2.6, 4, 9, mat('plastic', darker(c.hex, 0.25)), [s * 20, 20.6, 0], 0.8)), box(38.6, 1.2, 26.6, m, [0, 8, 0], 0.4), print(11, 6, 30, packArt(c, { base: '#f4f2ec' }), { pos: [-9, 15, 13.1] })); },
  crib: (c) => {
    const m = mat('wood', c.hex), g = group();
    for (const z of [34, -34]) { for (let x = -54; x <= 54; x += 9) { const b = rod([x, 25, z], [x, 84, z], 0.8, m); if (z > 0 && x === 9) c.part(b, { sock: [9, 83, 35], dir: [0, 0, 1], r: 1 }); g.add(b); } g.add(box(124, 4, 3, m, [0, 86, z], 1), box(124, 4, 3, m, [0, 24, z], 1)); }
    for (const x of [-62, 62]) { for (const z of [34, -34]) g.add(box(4, 96, 4, m, [x, 48, z], 1)); g.add(box(3, 5, 66, m, [x, 92, 0], 1), box(3, 4, 66, m, [x, 24, 0], 1)); for (let z = -24; z <= 24; z += 9.6) g.add(rod([x, 25, z], [x, 90, z], 0.8, m)); }
    g.add(box(118, 10, 62, mat('fabric', '#eef0ee'), [0, 36, 0], 3)); return g;
  },
};

// ---------- packs ----------
export function carton(w, h, d, { open = false, label = null, hex = null, tape = true } = {}) {
  const m = hex ? mat('paper', hex, { roughness: 0.6 }) : surfaceMat('card'); m.side = THREE.DoubleSide; const g = group(), shiny = mat('gloss', '#c9a873', { roughness: 0.35 });
  if (!open) { g.add(box(w, h, d, m, [0, h / 2, 0], 0.35, null, 14)); if (tape) g.add(box(w * 1.004, 0.05, 5, shiny, [0, h + 0.03, 0], 0.02), box(0.06, h * 0.25, 5, shiny, [w / 2 + 0.03, h * 0.876, 0], 0.02)); }
  else { g.add(tray(w, h, d, 0.5, m)); g.add(box(w, 0.4, d * 0.5, m, [0, h - 1.5, d / 2 + d * 0.22], 0.15, [0.55, 0, 0]), box(w, 0.4, d * 0.5, m, [0, h + 1.5, -d / 2 - d * 0.22], 0.15, [0.6, 0, 0]), box(w * 0.4, 0.4, d, m, [w / 2 + w * 0.17, h - 0.8, 0], 0.15, [0, 0, -0.4]), box(w * 0.4, 0.4, d, m, [-w / 2 - w * 0.17, h - 0.8, 0], 0.15, [0, 0, 0.4])); }
  if (label) g.add(print(label.w, label.h, label.ppc ?? 30, label.draw, { pos: [label.x ?? 0, label.y ?? h / 2, d / 2 + 0.1] })); return g;
}
const cap = (r, h, y, color = '#f1efe9') => cyl(r, r, h, mat('plastic', color), [0, y, 0]);
const pale = (c) => (lum(c.hex) > 0.75 ? '#3f5f73' : '#f5f2ea');
/** Artwork draped on a curved pack: a flat grid pushed against the body along -z. */
export function drape(body, w, h, draw, from, ppc) {
  const p = print(w, h, ppc, draw), n = 18, g = new THREE.PlaneGeometry(w, h, n, n), pos = g.attributes.position, ray = new THREE.Raycaster(); body.updateWorldMatrix(true, true); let last = 0;
  for (let i = 0; i < pos.count; i++) { ray.set(V(from[0] + pos.getX(i), from[1] + pos.getY(i), from[2]), V(0, 0, -1)); const q = ray.intersectObject(body, true)[0]; last = q ? q.point.z + 0.12 : last; pos.setXYZ(i, from[0] + pos.getX(i), from[1] + pos.getY(i), last); }
  g.computeVertexNormals(); p.geometry = g; return p;
}
export const packs = {
  bottle: (c) => {
    if (has(c, 'thermos', 'tumbler', 'water bottle', 'flask')) { const lid = group(cap(3.3, 3, 24.4, '#26272a'), ring(1.7, 0.4, mat('plastic', '#26272a'), [0, 27, 0])); c.part(lid, { gone: true }); return group(lathe([[0.1, 0.2], [3.6, 0.3], [3.8, 1], [3.8, 19], [3, 22], [3, 24]], mat('metal', c.hex, { roughness: 0.45, metalness: 0.5 })), lid); }
    const white = mat('plastic', '#f0eeea'), pump = has(c, 'spray', 'oil', 'sauce', 'syrup', 'juice', 'wine', 'vinegar') ? cap(1.5, 3, 20.5, '#2d2d30') : group(cyl(1.7, 1.8, 1.8, white, [0, 19.6, 0]), rod([0, 20, 0], [0, 23, 0], 0.5, white), box(5.4, 1.1, 1.9, white, [1.5, 23.3, 0], 0.5)); c.part(pump, { gone: true });
    return group(lathe([[0.1, 0.2], [3.7, 0.2], [4, 0.8], [4, 14.5], [3.5, 16.6], [1.6, 18.2], [1.5, 19.2]], mat('gloss', c.hex, { roughness: 0.3 })), pump, wrapLabel(4, 10, 2.9, 44, packArt(c, { round: 0.2, base: pale(c) }), [0, 7.6, 0]));
  },
  jar: (c) => { const glass = has(c, 'jam', 'honey', 'sauce', 'spice', 'pickle', 'butter', 'glass'), lid = cap(4.3, 1.9, glass ? 9.6 : 6.9, glass ? '#b99a4a' : '#efece6'), h = glass ? 8.8 : 6; c.part(lid, { gone: true }); return group(lathe([[0.1, 0.2], [4.3, 0.2], [4.6, 0.8], [4.6, h - 0.8], [4.1, h]], mat('gloss', c.hex, { roughness: 0.22 })), lid, wrapLabel(4.6, h * 0.62, 2.8, 50, packArt(c, { round: 0.2, base: pale(c) }), [0, h * 0.47, 0])); },
  tube: (c) => { const body = blob([{ cap: [[-5, 1.9, 0], [4.8, 1.9, 0]], r: 1.9 }, { box: [-9, 1.9, 0], s: [1, 0.35, 2.6], k: 4 }], mat('satin', c.hex), { k: 4, res: 60 }), top = put(cyl(1.7, 1.8, 2.8, mat('plastic', '#f3f1ec')), [7.6, 1.9, 0], [0, 0, 1.5708]); c.part(top, { gone: true }); return group(body, top, print(9.4, 2.3, 60, (g, w, h) => { g.fillStyle = contrast(c.hex); words(g, c.label, w * 0.03, h * 0.12, w * 0.9, h * 0.4, { lines: 2 }); }, { pos: [-0.6, 3.86, 0], rot: [-1.5708, 0, 0], alpha: true })); },
  box_pack: (c) => group(box(17, 23, 6.5, mat('paper', c.hex, { roughness: 0.5 }), [0, 11.5, 0], 0.18, null, 14), print(16.9, 22.9, 34, packArt(c, {}), { pos: [0, 11.5, 3.29] }), print(6.4, 22.9, 26, (g, w, h) => { g.fillStyle = darker(c.hex, 0.08); g.fillRect(0, 0, w, h); g.fillStyle = '#f7f6f2'; g.fillRect(w * 0.12, h * 0.4, w * 0.76, h * 0.45); g.fillStyle = '#333'; for (let i = 0; i < 9; i++) g.fillRect(w * 0.17, h * (0.44 + i * 0.043), w * (0.6 - (i % 3) * 0.1), h * 0.012); }, { pos: [8.52, 11.5, 0], rot: [0, 1.5708, 0] })),
  pouch: (c) => { const p = blob([{ box: [0, 9, 0], s: [8, 9, 0.9], r: 0.6 }, { ell: [0, 6.2, 0], s: [7, 6.4, 3.4], k: 3 }, { box: [0, -5, 0], s: [20, 5, 20], sub: true, k: 0.3 }], mat('foil', c.hex), { k: 3, res: 60 }); return group(p, drape(p, 12.6, 14, packArt(c, {}), [0, 8.4, 30], 38), box(16, 0.4, 2, mat('foil', darker(c.hex, 0.25)), [0, 16.2, 0], 0.15)); },
  can: (c) => group(lathe([[0.1, 0.1], [3.4, 0.1], [3.7, 0.5], [3.7, 10.6], [3.4, 11], [3.5, 11.2], [3.2, 11.1], [3.15, 10.7], [0.1, 10.7]], mat('metal', '#c3c5c8')), wrapLabel(3.7, 9.4, 6.28, 40, (g, w, h) => { g.fillStyle = c.hex; g.fillRect(0, 0, w, h); g.save(); g.translate(w * 0.37, 0); packArt(c, {})(g, w * 0.26, h); g.restore(); }, [0, 5.5, 0])),
  bag_of_food: (c) => { const p = blob([{ box: [0, 22, 0], s: [17, 21, 4], r: 3 }, { ell: [0, 15, 0], s: [16, 15, 8.4], k: 6 }, { box: [0, 43, 0], s: [16.5, 3, 0.7], r: 0.4, k: 4 }, { box: [0, -5, 0], s: [30, 5, 30], sub: true, k: 0.4 }], mat('foil', c.hex, { roughness: 0.42 }), { k: 4, res: 64 }); return group(p, drape(p, 27, 33, packArt(c, {}), [0, 21, 60], 18)); },
  diaper: (c) => { const g = group(box(30, 22, 17, mat('foil', c.hex, { roughness: 0.35, metalness: 0.05 }), [-7, 11, -5], 3), print(27, 19, 24, packArt(c, {}), { pos: [-7, 11, 3.56] })); for (let i = 0; i < 4; i++) g.add(blob([{ box: [0, 0, 0], s: [6, 0.65, 8.5], r: 0.6 }, { ell: [0, 0.2, 0], s: [4.4, 0.95, 6.6], k: 1 }], mat('fleece', i === 3 ? '#f8f8f5' : '#eeeeea'), { res: 34, pos: [19, 0.7 + i * 1.35, 5], rot: [0, 0.12 * (i - 1), 0] })); return g; },
  other: (c) => packs.box_pack(c),
};
