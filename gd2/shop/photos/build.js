// Builds a product and knows where such a thing is usually photographed.
import { THREE, V, group, put, rng, lum } from './util.js';
import { wear } from './wear.js';
import { kitchen, furniture, packs } from './home.js';
import { kindOf } from './kinds.js';
import { boxed } from './title.js';
import { electronics, play, play2, pets, yard, care } from './misc.js';

export const FAMILIES = { ...wear, ...kitchen, ...furniture, ...packs, ...electronics, ...play, ...play2, ...pets, ...yard, ...care };

const PLACES = {
  floor: 'chair table shelf sofa rug vacuum crib cat_tree cage dog_bed suitcase car_seat mobility_aid mat bag_of_food cat_litter diaper dumbbell instrument storage_box screen backpack',
  driveway: 'grill tent stroller bike_part hose golf',
  counter: 'pan pot baking_tin kettle coffee_machine blender appliance_box jar can box_pack pouch bottle baby_bottle',
  bed: 'top pants dress coat hat glove towel bed_linen pillow bag jewelry backpack plush',
  floor2: 'shoe boot dog_toy leash planter ball racket fishing_rod toy building_set power_tool tool lamp',
  table: 'phone_case cable headphones speaker camera controller keyboard gadget book stationery paint_craft board_game tube watch decor aquarium swim other bottle hat tool',
};
const ALT = { tool: ['table', 'driveway'], power_tool: ['table', 'driveway'], shoe: ['floor', 'bed', 'carton'], boot: ['floor', 'driveway'], planter: ['deck', 'table', 'floor'], lamp: ['table'], ball: ['driveway', 'floor'], racket: ['floor', 'driveway'], fishing_rod: ['floor', 'deck'], hose: ['driveway', 'deck'], grill: ['driveway', 'deck'], tent: ['deck', 'driveway'], top: ['bed', 'bed', 'floor'], pants: ['bed', 'floor'], towel: ['bed', 'counter'], bottle: ['counter', 'table'], decor: ['table', 'counter'], watch: ['table', 'bed'], jewelry: ['table', 'bed'], backpack: ['floor', 'bed'], screen: ['table'], headphones: ['table', 'bed'], plush: ['bed', 'floor'], toy: ['floor', 'table'] };
export function placeFor(family, R) {
  if (ALT[family]) return R.pick(ALT[family]);
  for (const [room, list] of Object.entries(PLACES)) if (list.split(' ').includes(family)) return room.replace('2', '');
  return 'table';
}
export const FLAT = new Set('top pants dress coat glove towel jewelry watch cable leash racket rug book tube tool phone_case swim fishing_rod keyboard controller board_game stationery paint_craft hose dog_toy mat pan baking_tin'.split(' '));
export const SOFT = new Set('top pants dress coat hat glove bed_linen pillow towel rug dog_bed plush backpack bag stroller car_seat tent sofa'.split(' '));
export const HANGS = new Set(['top', 'dress', 'coat', 'pants', 'towel']);

/** The product as a group on y = 0, plus what the builder said about its loose parts. */
export function build({ family, hex, title = '', colour = '', params = {} }, R, opts = {}) {
  const make = boxed(family, title) ? packs.box_pack : kindOf(family, `${title} ${params.hint ?? ''}`) ?? FAMILIES[family] ?? FAMILIES.other, parts = [];
  const words = title.trim() || family.replace(/_/g, ' ');
  const c = { R: R.sub('build'), hex, title: `${title} ${params.hint ?? ''}`, label: words, colour, p: params, part: (obj, o = {}) => parts.push({ obj, ...o }), ...opts };
  const g = group(make(c)); g.updateWorldMatrix(true, true);
  const b = new THREE.Box3().setFromObject(g, true); g.position.y -= b.min.y; if (!opts.hang) { g.position.x -= (b.min.x + b.max.x) / 2; g.position.z -= (b.min.z + b.max.z) / 2; }
  const out = group(g); out.updateWorldMatrix(true, true); out.userData = { parts, family, wire: c.wire, sole: c.sole, inner: g };
  return out;
}
