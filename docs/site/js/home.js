// The front page: the two customers, the pile of quotes, and how far the experiment is.
import { counts } from './counts.js';

document.documentElement.classList.add('js');
counts('site/data/');
const $ = (s, root = document) => root.querySelector(s);

document.querySelectorAll('.pick').forEach((b) => b.addEventListener('click', () => {
  const right = b.dataset.pick === 'dana', verdict = $('#verdict');
  verdict.hidden = false;
  verdict.innerHTML = right ? '<span class="chip good">✓ You found it</span>' : '<span class="chip bad">✕ Not this one</span>';
  $('.pair').classList.add('open');
  $('#answer').classList.add('open', 'rise');
  document.querySelectorAll('.pick').forEach((x) => { x.hidden = true; });
  $('#answer').scrollIntoView({ block: 'nearest', behavior: 'smooth' });
}));

const KIND = { fact: 'Matters', other: 'Somebody else', old: 'No longer true' };
document.querySelectorAll('#pile q[data-is]').forEach((q) => { q.dataset.kind = KIND[q.dataset.is]; });
const sort = $('#sort');
sort.hidden = false;
sort.addEventListener('click', () => {
  const on = $('#pile').classList.toggle('sorted');
  sort.setAttribute('aria-pressed', on);
  sort.textContent = on ? 'Mix it up again' : 'Show what matters';
});

(async () => {
  const get = (url) => fetch(url, { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : null)).catch(() => null);
  const { step = 'building' } = (await get('site/status.json')) ?? {};
  const items = [...document.querySelectorAll('#steps li')], at = items.findIndex((li) => li.dataset.step === step);
  items.forEach((li, i) => {
    li.classList.toggle('past', i < at || step === 'done');
    li.classList.toggle('now', i === at && step !== 'done');
    if (i === at && step !== 'done') { li.setAttribute('aria-current', 'step'); li.firstChild.after(Object.assign(document.createElement('span'), { className: 'chip tag', textContent: 'now' })); }
  });
  if (step === 'running') { $('#progress').textContent = 'The run is on its way. The results page fills up as the answers arrive, and everything on it is provisional until the last one is in.'; $('#door-results').textContent = 'coming in now'; }
  if (step === 'done') { $('#progress').textContent = 'The run is finished, and the results page has the verdicts.'; $('#door-results').textContent = 'eight questions, four contestants'; }
})();
