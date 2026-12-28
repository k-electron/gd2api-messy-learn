// The guide: diagrams turn interactive when they come near, the walk through a chain, and the real request.
import { walk } from './chain.js';
import { counts } from './counts.js';

document.documentElement.classList.add('js');

// A diagram starts as a picture. The interactive page, d/<name>.html, lies in a frame above it once it says that it is ready.
const dark = matchMedia('(prefers-color-scheme: dark)'), stages = new Map();
const address = (stage) => new URL(`d/${stage.dataset.diagram}.html?inline=1&theme=${dark.matches ? 'dark' : 'light'}`, location).href;
const near = new IntersectionObserver((seen) => seen.forEach(({ target: stage, isIntersecting }) => {
  if (!isIntersecting) return;
  near.unobserve(stage);
  const frame = Object.assign(document.createElement('iframe'), { src: address(stage), title: `Interactive diagram. ${stage.querySelector('img').alt}`, allow: 'fullscreen' });
  stages.set(stage, frame);
  stage.append(frame);
}), { rootMargin: '600px 0px' });
document.querySelectorAll('.stage').forEach((s) => near.observe(s));
dark.addEventListener('change', () => stages.forEach((frame, stage) => frame.contentWindow.location.replace(address(stage))));

// Where a browser has no full screen for frames, such as on an iPhone, the frame covers the page instead.
const enlarge = (stage, big) => {
  stage.classList.toggle('big', big);
  for (let node = stage; node !== document.body; node = node.parentNode) for (const other of node.parentNode.children) if (other !== node) other.inert = big;
};
addEventListener('message', (e) => {
  const stage = [...stages.keys()].find((s) => stages.get(s).contentWindow === e.source), what = e.data?.diagram;
  if (!stage) return;
  if (what === 'ready') stage.classList.add('live');
  if (what === 'big' || what === 'small') enlarge(stage, what === 'big');
});
addEventListener('keydown', (e) => { if (e.key === 'Escape') stages.get(document.querySelector('.stage.big'))?.contentWindow.postMessage('close', '*'); });

counts('data/');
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
