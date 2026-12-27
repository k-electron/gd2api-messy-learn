// What stands in the picture for each kind of scene, and how the phone is held.
import { THREE, V, rng, group, put, clamp, mix } from './util.js';
import { Stage } from './stage.js';
import { build, placeFor, FLAT, HANGS, FAMILIES } from './build.js';

const deg = (r) => (r * 180) / Math.PI;
export function phone(R, family, room, more = {}) {
  const flat = FLAT.has(family), big = ['floor', 'driveway', 'deck'].includes(room) && !flat;
  return { az: R.u(-38, 38), el: flat ? R.u(46, 74) : big ? R.u(16, 34) : R.u(20, 42), roll: R.n() * 4, fov: R.u(54, 66), fill: R.u(0.9, 1.12), portrait: R.chance(0.35), shift: [R.u(-0.1, 0.1), R.u(-0.08, 0.08)], ...more };
}

function fine(spec, R) {
  const { family } = spec, hang = HANGS.has(family) && R.chance(0.3), room = hang ? 'floor' : placeFor(family, R);
  const st = new Stage(R, { room, quality: spec.quality, far: hang ? 4 : null });
  const p = build(spec, R, { hang }); if (hang) p.position.set(0, 70, -1); else p.rotation.y = R.u(-0.4, 0.4);
  st.add(p); st.aim(phone(R, family, room, hang ? { el: R.u(-4, 10), az: R.u(-22, 22), portrait: true } : {}));
  return st;
}

export function compose(spec) {
  const R = rng(`${spec.seed}/${spec.photo_id}`);
  return fine(spec, R);
}
