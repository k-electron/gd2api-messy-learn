// The guide: diagrams turn interactive when they come near, the walk through a chain, and the real request.
import { walk } from './chain.js';

document.documentElement.classList.add('js');

// A diagram starts as a picture. The interactive page, d/<name>.html, lies in a frame above it once it says that it is ready.
const stages = new Map();
const open = (stage) => {
  if (stages.has(stage)) return;
  const frame = Object.assign(document.createElement('iframe'), { src: `d/${stage.dataset.diagram}.html?inline=1`, title: `${stage.querySelector('img').alt.split('.')[0]} (interactive)`, allow: 'fullscreen' });
  stages.set(stage, frame);
  stage.append(frame);
};
const near = new IntersectionObserver((seen) => seen.forEach((e) => { if (e.isIntersecting) { near.unobserve(e.target); open(e.target); } }), { rootMargin: '500px' });
document.querySelectorAll('.stage').forEach((s) => near.observe(s));
addEventListener('message', (e) => {
  const found = [...stages].find(([, frame]) => frame.contentWindow === e.source);
  if (!found || !e.data?.diagram) return;
  const [stage] = found;
  if (e.data.diagram === 'ready') stage.classList.add('live');
  stage.classList.toggle('big', e.data.diagram === 'big');  // an iPhone has no full screen for frames: cover the page instead
});

// Archify's pages link back with how.html#<diagram>.
const jump = () => { const s = document.querySelector(`[data-diagram="${CSS.escape(location.hash.slice(1))}"]`); if (s && !document.getElementById(location.hash.slice(1))) { s.closest('details')?.setAttribute('open', ''); s.scrollIntoView(); } };
addEventListener('hashchange', jump); jump();

walk(document.querySelector('.walk')).catch(() => {});

const real = document.querySelector('.real');
real.addEventListener('toggle', async () => {
  if (!real.open || real.dataset.done) return;
  real.dataset.done = 1;
  const place = real.querySelector('p'), one = await fetch(real.dataset.request).then((r) => r.json()).catch(() => null);
  if (!one) { place.textContent = 'The example could not be loaded.'; return; }
  place.className = '';
  place.innerHTML = `${one.sample ? '<span class="chip warn">from a small trial shop</span> ' : ''}An order of somebody who is in no test, as the program would send it, about ${one.tokens.toLocaleString('en-US')} tokens long. A photo is named in the place where it is sent. The customer has told the shop something that clashes with the item. Can you find it?`;
  const box = Object.assign(document.createElement('pre'), { className: 'request', tabIndex: 0, textContent: one.text });
  place.after(box);
}, false);
