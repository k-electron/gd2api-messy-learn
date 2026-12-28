// Turns one scene description into one picture.
import { compose } from './scenes.js';
import { FAMILIES } from './build.js';
import { renderer } from './stage.js';

window.families = Object.keys(FAMILIES);
window.photograph = async (spec) => {
  await document.fonts.ready;
  const t0 = performance.now(), stage = compose(spec), t1 = performance.now(), pic = stage.shoot({ ...stage.shot, ...(spec.draft ? { samples: 1 } : {}) });
  stage.dispose();
  return { jpeg: pic.toDataURL('image/jpeg', 0.95).split(',')[1], w: pic.width, h: pic.height, build: t1 - t0, shoot: performance.now() - t1 };
};
window.gpu = () => { const g = renderer().getContext(), e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : 'unknown'; };
window.ready = true;
