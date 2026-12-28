// The results page. Without results.json it shows the questions and their marks, and nothing else. With it, everything below is computed from
// that file (docs/report-format.md), and read again every few minutes while the run goes on.
import { QUESTIONS } from './questions.js';
import { CHARTS, FOUR, THE, cap, has, ink, minus, num, pc, points, side, signed, span, two } from './charts.js';

const ECHARTS = ['https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js', 'sha384-C2iskrW/uPW46KzOjrvJIQo4YkV8lkD+QS0CrDN18IIPIpT/g2USu8bTP3nvmIAD'];
const MINUTES = 5;
const $ = (s, root = document) => root.querySelector(s), $$ = (s, root = document) => [...root.querySelectorAll(s)];
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const VERDICT = { holds_up: ['good', '✓ holds up'], falls_short: ['bad', '✕ falls short'], undecided: ['open', '– undecided'], waiting: ['open', '… not measured yet'] };
const chip = (v) => `<span class="chip ${VERDICT[v.verdict][0]}">${v.verdict === 'waiting' && v.parts.length ? '… waiting for the GBM' : VERDICT[v.verdict][1]}</span>`;

// --- the eight questions -------------------------------------------------------------------------------------------------------------------
const scale = ({ zones, ticks }, marks = '', lines = []) => `<div class="scale" aria-hidden="true">
  ${lines.length ? `<div class="ticks lines">${lines.map((x, i) => `<b style="left:${x * 100}%"></b><span class="${i ? 'l' : 'r'}" style="left:${x * 100}%">${pc(x)}</span>`).join('')}</div>` : ''}${marks}<div class="zones">${zones.map(([kind, label, width]) => `<i class="${kind}" style="width:${width}%">${label}</i>`).join('')}</div>
  <div class="ticks">${ticks.map(([at, label, side = '']) => `<span class="${side}" style="left:${at}%">${label}</span>`).join('')}</div></div>`;

const three = (x) => x.toFixed(3).replace(/^-(?=0\.000$)/, '').replace('-', '−');
const rankText = (x) => signed(+x.toFixed(3), three),  // leads of a hundredth matter here, so two places would hide them
  pairText = (x) => signed(x, points);
/** Where a value stands on the scale of its card, 0 to 100. The marks between the zones lie where questions.js puts them. */
const SCALE = {
  around: (zero, reach) => (x) => 50 + ((x - zero) / reach) * 50,
  gap: (x) => (x / 0.15) * 100,
  share: (x) => x * 100,
};
function marksOf(q, v) {
  const [p] = v.parts, all = v.parts.flatMap((x) => x.value.filter((y) => y != null).map(Math.abs));
  const place = { 4: SCALE.share, 5: SCALE.gap, 6: SCALE.share, 7: (x) => (x / 0.6) * 100 }[q.id] ?? SCALE.around(0, Math.max(...all) * 1.15 || 1);
  const at = (x) => Math.min(99, Math.max(1, place(x)));
  const mark = (value, kind = '') => (has(value) ? `<div class="at ${kind}"><b class="value" style="left:${at(value[0])}%"></b>${value[1] == null ? '' : `<b class="span" style="left:${at(value[1])}%;width:${Math.max(0.6, at(value[2]) - at(value[1]))}%"></b>`}</div>` : '');
  return q.id === '6' ? mark(p.value) + mark(v.parts[1]?.value, 'hollow') : mark(p.value);
}
/** The smallest number of customers or pairs that a question rests on, in words. */
function few(parts) {
  const [p] = [...parts].sort((a, b) => (a.customers ?? a.n) - (b.customers ?? b.n)), n = p.customers ?? p.n, what = p.measure === 'right' ? 'pair' : 'customer';
  return `${num(n)} ${what}${n === 1 ? '' : 's'}`;
}
/** What the numbers of a question say, in a sentence. */
function finding(q, v, r) {
  const [p, more] = v.parts, x = p?.value, of = r.scores.everyday.of;
  if (!has(x)) return 'There is nothing to measure yet.';
  const change = (what, f = rankText) => `${what} ${f(x[0])}${span(x, f)}`;
  const say = {
    M1: () => `Google scores ${two(of.google.rank[0])} and the GBM ${two(of.gbm.rank[0])}. ${change('The difference is')}.`,
    M2: () => `${change('With Google, the ranking score changes by')}.${v.with_doubt_about_the_weights ? ' The weights of the formula rest on past orders and add a little doubt of their own.' : ''}`,
    3: () => `${change('With conversations and photos, Google’s ranking score changes by')}.${p.n < r.scores.everyday.n ? ` This was asked for ${num(p.n)} of the ${num(r.scores.everyday.n)} everyday orders.` : ''}`,
    4: () => `Google gets ${pc(x[0])} of ${num(p.n)} hard pairs right${span(x, pc)}.${has(more?.value) ? ` Against the GBM, that is ${pairText(more.value[0])}${span(more.value, pairText)}.` : ' The GBM has no ratings yet, so there is no verdict.'}`,
    5: () => `Google is off by ${points(x[0])}${span(x, points)}.${side(more?.value) ? ` It rates orders too ${more.value[0] > 0 ? 'risky' : 'safe'} by ${points(Math.abs(more.value[0]))}.` : ''}`,
    6: () => `Of ${num(p.n)} ${p.n === 1 ? 'pair' : 'pairs'}, Google gets ${pc(x[0])} right with the photos${span(x, pc)}${has(more?.value) ? ` and ${pc(more.value[0])} without${span(more.value, pc)}` : ''}.`,
    7: () => `Google rates such an order ${x[0] >= 0 ? 'riskier' : 'safer'} by ${two(Math.abs(x[0]))} (interval ${x[1] == null ? 'not known yet' : `${two(x[1])} to ${two(x[2])}`}).`,
    8: () => `${change('With the columns from the conversations, the GBM’s ranking score changes by')}.`,
  }[q.id]();
  const guess = v.mark_met === 1 && v.verdict === 'undecided' && !v.too_few ? ` The mark is met, but it isn’t clear yet that ${q.id === '8' ? 'the GBM' : 'Google'} does better than guessing here.` : '';
  return say + guess + (v.too_few || (v.verdict === 'waiting' && p.n < 30) ? ` That rests on ${few(v.parts)}, too few for a verdict.` : '') + (!['M1', '4', '6'].includes(q.id) && v.note ? ` ${v.note}` : '');
}
/** What stands beside the main figure of questions 1, 4 and 6 and decides nothing. */
function lead(v, r) {
  const t = v.against_tables, c = v.could_find, out = [];
  if (has(t?.value)) out.push(`Against the GBM on tables only, without the columns from the conversations, the difference is ${rankText(t.value[0])}${span(t.value, rankText)}. This has no say in the verdict. We show it because those columns didn’t clearly help the GBM on past orders.${t.note ? ` ${esc(t.note)}` : ''}`);
  if (v.verdict === 'undecided' && !v.too_few && c) {
    const often = Math.abs(c.power - 0.8) < 1e-9 ? 'four times out of five' : `${pc(c.power)} of the time`, alike = `${c.agreement > 0.99 ? three(c.agreement) : two(c.agreement)}, where 1 would mean the same line`;
    out.push(c.difference == null ? `How small a lead this test could have noticed, we can’t say. That depends on how alike Google and the GBM line up the orders. Here it is ${alike}, and that is less than our calculation from before the run covers.`
      : `How small a lead could this test have noticed? With all everyday orders, a true difference of ${c.difference.toFixed(3)} shows up ${often}, and a smaller one less often. That depends on how alike Google and the GBM line up the orders, which is ${alike}.${c.outside === 'above' ? ' Our calculation from before the run doesn’t go up that far, so the real figure is a little smaller.' : ''}${r.scores.everyday.n < 0.99 * c.orders ? ` Only ${num(r.scores.everyday.n)} of ${num(c.orders)} orders count so far, so for now it takes a larger lead.` : ''}`);
  }
  return out;
}
const both = (x) => `${pc(x.right.google[0])}${has(x.right.gbm) ? `, and the GBM ${pc(x.right.gbm[0])}` : ''}`;
function partners(v) {
  const row = (k) => (v.by_partner ?? []).find((x) => x.key === k && !x.few && has(x.right.google)), [fine, over, other] = ['harmless', 'ended', 'other_person'].map(row), out = [];
  if (fine) out.push(`In ${num(fine.pairs)} of these pairs, the other customer spoke of something that this product is fine with. There, looking for certain words gets no further than half. Google gets ${both(fine)}.`);
  if (other) out.push(`Where it was somebody else’s problem (${num(other.pairs)} pairs), Google gets ${both(other)}.`);
  if (over) {
    const [yes, no] = [true, false].map((a) => (over.by_answer ?? []).find((x) => x.answered === a && !x.few && has(x.right.google)));
    out.push(`Where the problem was over (${num(over.pairs)} pairs), Google gets ${both(over)}.${yes && no ? ` In ${num(yes.pairs)} of them an agent had already answered that it’s no obstacle, and Google gets ${pc(yes.right.google[0])} of those, against ${pc(no.right.google[0])} of the others.` : ''}`);
  }
  return out;
}
const PICTURES = {
  understood: 'That is clearly above the 70% that one can reach here by outward signs. So Google understood the pictures.',
  above_chance: 'That is better than chance and better than without the photos, but not clearly above the 70% that one can reach here by outward signs. So it doesn’t show that Google understood the pictures.',
  not_the_photos: 'With the photos, Google is clearly above half, but not clearly better than without them. So the photos need not be the reason.',
  not_shown: 'These pairs don’t show that Google understood the pictures.',
};
const lines = (v) => ['signs', 'learned'].map((k) => (v.yardsticks ?? []).find((y) => y.key === k)?.share).filter((x) => x != null);
function pictures(v) {
  const b = v.both_showed, a = v.all_hard, m = b?.moved, fit = v.matching_photos, [signs, learned] = lines(v), out = [];
  if (PICTURES[v.pictures]) out.push(PICTURES[v.pictures]);
  if (learned) out.push(`The two dashed lines are for comparison and don’t count for the verdict. Somebody who knew of two outward signs, a short message with the photo and an earlier conversation about the same category, would be right in ${pc(signs)} of these pairs without understanding a picture. Somebody who had learned from the hidden answers how to weigh these signs and simple picture statistics, such as color and brightness, would get ${pc(learned)}. Google never sees those answers.`);
  if (fit?.left_out && !fit.few && has(fit.right)) out.push(`In ${num(fit.left_out)} of the pairs, a customer’s words describe another view than the photo shows, which is our mistake. On the ${num(fit.pairs)} pairs without it, Google gets ${pc(fit.right[0])} right with the photos${span(fit.right, pc)}${has(fit.right_no_photos) ? ` and ${pc(fit.right_no_photos[0])} without${span(fit.right_no_photos, pc)}` : ''}. The verdict still rests on all ${num(b.pairs)}.`);
  if (m && !b.few) out.push(`The photos moved Google from the wrong customer to the right one in ${num(m.wrong_to_right)} ${m.wrong_to_right === 1 ? 'pair' : 'pairs'}, and the other way in ${num(m.right_to_wrong)}. Without them, only the other customer seems to have said something on the subject, which can pull the share below half.`);
  if (a?.pairs && !a.few && has(a.right) && has(a.right_no_photos)) out.push(`Counting also the hard pairs in which only one customer had sent such a photo, there are ${num(a.pairs)}, and Google gets ${pc(a.right[0])} with the photos and ${pc(a.right_no_photos[0])} without.${has(a.noticing) ? ` Just picking whoever had sent one would be right in ${pc(a.noticing[0])} of these.` : ''}`);
  return out;
}
const beside = (q, v, r) => (q.id === 'M1' ? lead(v, r) : q.id === '4' ? partners(v) : q.id === '6' ? pictures(v) : []);
/** How little reading can add to the main result: as measured on this run's orders, or on the first version of the shop while there are too few. */
function noted(q, r) {
  const c = r?.verdicts.find((v) => v.id === q.id)?.ceiling;
  if (!has(c?.adds) || (r.scores.everyday.customers ?? r.scores.everyday.n) < 30) return q.note;
  const small = c.adds[0] < 0.03;
  return `${small ? 'Reading can’t add much here. ' : ''}${num(c.told)} of these orders (${pc(c.share[0], 1)}) clash with something the customer had told, and knowing them all perfectly would raise the score by ${c.adds[0].toFixed(3)} at most${span(c.adds, (x) => x.toFixed(3))}.${small ? ` ${q.after}` : ''}`;
}
function questions(r) {
  $('#qs').innerHTML = QUESTIONS.map((q, i) => {
    const v = r?.verdicts.find((x) => x.id === q.id), measured = v?.parts.length, more = measured ? beside(q, v, r) : [];
    return `<article class="card q ${v ? v.verdict : ''}" id="q${i + 1}"><div class="no"><span>Question ${i + 1}${q.main ? ', main result' : ''}</span>${v ? `<span>${r.mock ? '<span class="chip warn">MOCK</span> ' : ''}${chip(v)}</span>` : ''}</div>
      <h3>${q.title}</h3>${measured ? `<p class="now">${finding(q, v, r)}</p>` : ''}${more.map((x) => `<p>${x}</p>`).join('')}<p>${q.text}</p>${q.note ? `<p class="small">${noted(q, r)}</p>` : ''}${scale(q, measured ? marksOf(q, v) : '', measured && q.id === '6' ? lines(v) : [])}${measured && q.id === '6' ? '<p class="small key"><i class="dot"></i> with the photos <i class="dot hollow"></i> without</p>' : ''}</article>`;
  }).join('');
}

// --- the top -------------------------------------------------------------------------------------------------------------------------------
function top(r) {
  const p = r.progress, verdict = (id) => r.verdicts.find((v) => v.id === id), one = verdict('M1'), two_ = verdict('M2'), day = r.scores.everyday, of = day.of, worth = day.effective?.true_odds, soon = one.too_few || one.verdict === 'waiting';
  const banner = $('#banner'), done = p.scored / p.test_orders;
  document.body.classList.toggle('mock', r.mock);
  banner.hidden = !r.mock && !r.provisional;
  banner.className = r.mock ? 'banner is-mock' : 'banner';
  const past = p.past && !p.past.finished ? ` GBM + Google has learned from ${num(p.past.answered)} of ${num(p.past.past_orders)} past orders.` : '';
  banner.innerHTML = `${r.mock ? '<b>MOCK</b> The answers are made up, and the ratings of the trained models are shuffled. This is a test of the page, and no figure on it is a finding. ' : ''}${r.provisional ? `<b>PROVISIONAL</b> ${num(p.scored)} of ${num(p.test_orders)} test orders are answered so far, and only those count here.${past}
    <span class="bar" role="img" aria-label="${pc(done)} of the test orders"><i style="width:${done * 100}%"></i></span>` : ''}<small>Computed ${new Date(r.made * 1000).toLocaleString('en-US', { dateStyle: 'medium', timeStyle: 'short' })}.${r.provisional ? ' This page updates itself.' : ''}</small>`;
  const title = { holds_up: one.against_tables?.note ? 'Google sorts the orders better than our GBM, but not clearly better than the GBM on tables only' : 'Google sorts the orders better than a model trained on this shop', falls_short: 'Google doesn’t beat a model trained on this shop', undecided: 'Google and the trained GBM are too close to call', waiting: 'The answers are coming in' }[one.verdict];
  $('#title').textContent = r.mock ? 'Made-up answers, to test this page' : soon ? 'The answers are coming in' : r.provisional ? `So far: ${title}` : title;
  const helps = { holds_up: 'Together they do better: the GBM gains when Google’s rating is added.', falls_short: 'Adding Google’s rating doesn’t help the GBM, or too little to matter.', undecided: 'Whether the GBM gains from Google is undecided.', waiting: '' }[two_.verdict];
  const scores = has(of.google?.rank) && has(of.gbm?.rank) ? `On ${num(day.n)} everyday orders${day.customers ? ` of ${num(day.customers)} customers` : ''}, Google scores ${two(of.google.rank[0])} and the GBM ${two(of.gbm.rank[0])}. A score of 1 would be the perfect order from safe to risky, and 0 is a guess. ${worth && worth < day.n ? `Orders of one customer are alike, so all of them together tell as much as ${num(worth)} unrelated orders would. ` : ''}` : '';
  $('#lead').innerHTML = `<p class="lede">${scores}${!scores ? 'There is nothing to compare yet, because the first answers or the ratings of the trained models are still missing.' : soon ? 'That is too little for a verdict.' : helps}</p>${soon ? '' : `<p>We wrote this shop ourselves, so we also decided how much its conversations are worth. <a href="how.html#limits">What that means</a></p>`}`;
  $('#q-title').textContent = 'Eight questions, eight verdicts';
}

// --- charts --------------------------------------------------------------------------------------------------------------------------------
let report, library;
const chosen = {}, drawn = new Map();
const load = () => (library ??= new Promise((ok, no) => { document.head.append(Object.assign(document.createElement('script'), { src: ECHARTS[0], integrity: ECHARTS[1], crossOrigin: 'anonymous', onload: ok, onerror: () => { library = null; no(new Error('ECharts')); } })); }));
const legend = (chart) => (['where', 'risk'].includes(chart.id) ? `<ul class="marks">${FOUR.map((k) => `<li class="who ${k === 'gbm_google' ? 'both' : k}">${cap(THE[k]).replace('The regression', 'Regression').replace('The ', '')}</li>`).join('')}</ul>` : '');

function card(chart) {
  const el = Object.assign(document.createElement('section'), { id: chart.id, className: 'chart card' });
  el.innerHTML = `<h2>${chart.title}</h2><p class="now"></p><div class="controls"></div>${legend(chart)}<div class="plot" role="img"></div><p class="how"></p><details><summary>The numbers</summary><div class="scroll"></div></details>`;
  $('.controls', el).addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) { chosen[chart.id][b.dataset.k] = b.dataset.v; fill(chart, el); } });
  $('details', el).addEventListener('toggle', () => numbers(chart, el));
  return el;
}
function numbers(chart, el) {
  if (!$('details', el).open) return;
  const [head, rows] = chart.table(report, chosen[chart.id]);
  $('.scroll', el).innerHTML = `<table><thead><tr>${head.map((h) => `<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map((row) => `<tr>${row.map((x, i) => (i ? `<td>${esc(x)}</td>` : `<th scope="row">${esc(x)}</th>`)).join('')}</tr>`).join('')}</tbody></table>`;
}
function fill(chart, el) {
  const r = report, controls = chart.controls?.(r) ?? [], s = (chosen[chart.id] ??= {});
  for (const [k, options] of controls) if (!options.some(([v]) => v === s[k])) s[k] = options.some(([v]) => v === chart.first?.[k]) ? chart.first[k] : options[0]?.[0];
  $('.controls', el).innerHTML = controls.filter(([, o]) => o.length > 1).map(([k, options]) => `<div class="picks" role="group">${options.map(([v, label]) => `<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${v === s[k]}">${label}</button>`).join('')}</div>`).join('');
  const now = chart.now(r, s), plot = $('.plot', el);
  $('.now', el).innerHTML = now ? `${r.mock ? '<span class="chip warn">MOCK</span> ' : r.provisional ? '<span class="chip open">so far</span> ' : ''}${esc(now)}` : '';
  $('.how', el).textContent = chart.how(r, s);
  plot.setAttribute('aria-label', `${chart.title} ${now ?? ''} The numbers are in the table below.`);
  numbers(chart, el);
  load().then(() => {
    const { height, ...option } = chart.option(r, s, ink());
    plot.style.height = `${height}px`;
    const c = drawn.get(chart.id) ?? echarts.init(plot, null, { renderer: chart.id === 'orders' ? 'canvas' : 'svg' });
    drawn.set(chart.id, c);
    c.resize();
    c.setOption(option, true);
  }).catch((e) => { if (e.message !== 'ECharts') throw e; plot.style.height = 'auto'; plot.innerHTML = '<p class="soft">The chart library could not be loaded. The numbers are in the table below.</p>'; });
}
const near = new IntersectionObserver((seen) => seen.forEach((e) => { if (e.isIntersecting) { near.unobserve(e.target); const c = CHARTS.find((x) => x.id === e.target.id); e.target.dataset.on = 1; fill(c, e.target); } }), { rootMargin: '500px' });
function charts(r) {
  const box = $('#results');
  for (const chart of CHARTS) {
    let el = document.getElementById(chart.id);
    const wanted = !chart.show || chart.show(r);
    if (!wanted) { el?.remove(); drawn.get(chart.id)?.dispose(); drawn.delete(chart.id); continue; }
    if (el) { if (el.dataset.on) fill(chart, el); continue; }
    el = card(chart);
    const next = CHARTS.slice(CHARTS.indexOf(chart) + 1).map((c) => document.getElementById(c.id)).find(Boolean) ?? $('#kinds');
    box.insertBefore(el, next?.parentNode === box ? next : null);
    near.observe(el);
  }
}
addEventListener('resize', () => drawn.forEach((c) => c.resize()));
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { if (report) charts(report); });

// --- facts, examples and what it took ----------------------------------------------------------------------------------------------------
const part = (id, html) => { let el = document.getElementById(id); if (!html) { el?.remove(); return null; } if (!el) { el = Object.assign(document.createElement('section'), { id }); $('#results').append(el); } el.innerHTML = html; return el; };

function kinds(r, meaning) {
  const rows = r.kinds.filter((k) => k.n).sort((a, b) => (b.found?.[0] ?? -1) - (a.found?.[0] ?? -1)), all = r.clash?.everyday, twins = r.clash?.twins, enough = rows.filter((k) => !k.few && has(k.found));
  const bar = (v) => (has(v) ? `<span class="fill"><i style="width:${v[0] * 100}%"></i></span>${pc(v[0])}` : '–');
  part('kinds', rows.length ? `<h2>Does Google notice the clash?</h2>
    ${has(all?.found) ? `<p class="now">Asked straight out whether the customer has told the shop of a problem with the item, Google notices ${pc(all.found[0])} of those among the everyday orders and raises a false alarm in ${pc(all.false_alarms?.[0] ?? 0, 1)} of the others.${has(twins?.found) ? ` Among the pairs, it notices ${pc(twins.found[0])}.` : ''}</p>` : ''}
    <p>This is the third question in each request. ${all?.unclear ? `Left out ${all.unclear === 1 ? 'is one everyday order' : `are ${num(all.unclear)} everyday orders`} where sensible readers would disagree about whether it is a clash. ` : ''}${all?.unsaid ? `${all.unclear ? 'Also left' : 'Left'} out ${all.unsaid === 1 ? 'is one' : `are ${num(all.unsaid)}`} where a problem is over but the customer never told the shop so. ` : ''}${enough.length > 1 ? `Of the facts with 30 customers or more, “${esc(meaning[enough[0].title] ?? enough[0].title)}” is noticed most often and “${esc(meaning[enough.at(-1).title] ?? enough.at(-1).title)}” least.` : ''}</p>
    <details><summary>${rows.length === 1 ? 'One kind of fact' : `All ${rows.length} kinds of facts`}</summary><div class="scroll"><table class="kinds"><thead><tr><th>Fact</th><th>Orders</th><th>Noticed</th><th>Right pairs, Google</th><th>Right pairs, GBM</th><th>False alarms</th></tr></thead><tbody>${rows.map((k) => `<tr><th scope="row">${esc(meaning[k.title] ?? k.title)}${k.few ? ' <span class="chip">few</span>' : ''}</th><td>${num(k.n)}</td><td>${bar(k.found)}</td><td>${k.pairs ? bar(k.right.google) : '–'}</td><td>${k.pairs ? bar(k.right.gbm) : '–'}</td><td>${has(k.false_alarms) ? pc(k.false_alarms[0]) : '–'}</td></tr>`).join('')}</tbody></table></div></details>` : '');
}

const rating = (e) => { const all = [...FOUR.map((k) => [k, e.said[k]]), ['truth', e.said.true_odds]].filter(([, v]) => v != null);
  return `<div class="ratings">${all.map(([k, v]) => `<div class="${k}"><span class="${k === 'truth' ? 'true' : `who ${k === 'gbm_google' ? 'both' : k}`}">${k === 'truth' ? 'True odds' : cap(THE[k]).replace('The regression', 'Regression').replace('The ', '')}</span><span class="fill"><i style="width:${v * 100}%"></i></span><b>${pc(v)}</b></div>`).join('')}</div>`; };
function example(e, meaning) {
  const say = (list) => list.map((k) => `“${esc(meaning[k] ?? k)}”`).join(' and ');
  const about = e.clash.length ? `It clashes with ${say(e.clash)}${e.told_how ? ', which the customer had told the shop' : ', which the customer never told the shop'}.` : e.ended.length ? `The customer once told the shop of ${say(e.ended)}, but that is over.` : e.near_miss.length ? `The customer spoke of ${say(e.near_miss)}, but this product is fine with it.` : 'It clashes with nothing.';
  const x = e.excerpt, who = { customer: 'Customer', agent: 'Agent' };
  const line = (m) => { const cls = m.told_here ? 'has-said' : '', body = `${esc(m.text)}${m.photos.length ? ` <span class="chip">${m.photos.length === 1 ? 'photo' : `${m.photos.length} photos`}</span>` : ''}`;
    return x.channel === 'email' ? `<div class="msg ${cls}"><span class="head">${who[m.from]}</span>${body}</div>` : x.channel === 'chat' ? `<div class="bubble ${m.from} ${cls}"><span class="sr">${who[m.from]}: </span>${body}</div>` : `<div class="turn ${m.from} ${cls}"><b>${who[m.from]}</b><span>${body}</span></div>`; };
  return `<article class="example"><div><h3>${esc(e.title)}${e.size ? `, size ${esc(e.size)}` : ''}</h3><p class="small soft">$${e.price.toFixed(2)}, ordered ${new Date(`${e.as_of}T12:00`).toLocaleDateString('en-US', { dateStyle: 'medium' })}. ${esc(groupName(e.group))}, ${e.of === 1 ? 'the only such order' : `one of ${num(e.of)} such orders`}.</p>
    <p>${about} <span class="chip ${e.returned ? 'bad' : 'good'}">${e.returned ? '↩ came back' : '✓ kept'}</span></p>${rating(e)}${e.twin ? `<p class="small">The other customer of the pair ordered the same thing, and Google rated that order ${pc(e.twin.said.google)}.</p>` : ''}</div>
    ${x ? `<div class="talk ${x.channel}"><header><b>${{ email: 'Email', chat: 'Chat', phone: 'Phone call' }[x.channel]}</b> ${new Date(`${x.date}T12:00`).toLocaleDateString('en-US', { dateStyle: 'medium' })}, ${x.about ? 'where it was told' : 'the latest conversation'}</header>${x.channel === 'email' ? x.messages.map(line).join('') : `<div class="body">${x.messages.map(line).join('')}</div>`}</div>` : ''}</article>`;
}
let shown = 0;
const groupName = (g) => cap(g.replace(/^All test orders: the customer /, '').replace(/^Twins: /, 'one of a pair, ').replace(/^Everyday: /, ''));
function examples(r, meaning) {
  const list = !r.provisional || r.mock ? r.examples?.examples ?? [] : [];  // the truth about single orders stays closed until the run is over
  const el = part('examples', list.length ? `<h2>Single orders</h2><p>One order can’t tell who is better, but it shows what the ratings are about. A fixed rule picked these: from each group, the order that Google rated in the middle.</p>
    <label class="choose">Show <select>${list.map((e, i) => `<option value="${i}">${esc(groupName(e.group))}</option>`).join('')}</select></label><div class="card one"></div>` : '');
  if (!el) return;
  const draw = (i) => { shown = i; $('select', el).value = i; $('.one', el).innerHTML = example(list[i], meaning); };
  $('select', el).addEventListener('change', (e) => draw(+e.target.value));
  draw(Math.min(shown, list.length - 1));
}
function use(r) {
  if (!r.use?.length) { part('use', ''); return; }
  const keys = Object.keys(r.use[0]), show = (v) => (v == null ? '–' : typeof v === 'number' ? num(Math.round(v * 10) / 10) : typeof v === 'object' ? Object.entries(v).map(([k, x]) => `${k} ${show(x)}`).join(', ') : v);
  part('use', `<h2>What it took</h2><details><summary>Requests, tokens and time</summary><div class="scroll"><table><thead><tr>${keys.map((k) => `<th>${cap(k.replaceAll('_', ' '))}</th>`).join('')}</tr></thead><tbody>${r.use.map((u) => `<tr>${keys.map((k) => `<td>${esc(show(u[k]))}</td>`).join('')}</tr>`).join('')}</tbody></table></div></details>`);
}

/** The run has started, but there is no report to show yet. */
function started() {
  $('#lead').innerHTML = `<p class="lede"><span class="chip open">… No figures yet</span></p>
    <p>Four contestants rate the same new orders of an invented shop by how likely they are to be returned. The run has started, and Google’s answers come in over several days. The first figures will appear here by themselves, marked as provisional until the last answer is in.</p>`;
}

// --- all of it, and again while the run goes on -------------------------------------------------------------------------------------------
const get = (url) => fetch(url, { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : null)).catch(() => null);
let meaning;
async function refresh() {
  const r = await get('results.json');
  if (r?.verdicts && r.made !== report?.made) {
    meaning ??= (await get('data/kinds.json')) ?? {};
    report = r;
    top(r); questions(r); charts(r); kinds(r, meaning); examples(r, meaning); use(r);
    $('#coming').hidden = true;
  } else if (!report && ['running', 'done'].includes((await get('status.json'))?.step)) started();
  return !r || r.provisional;
}
questions(null);
let last = 0;
const tick = async () => { last = Date.now(); if (await refresh()) setTimeout(tick, MINUTES * 60000); };
tick();
document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - last > MINUTES * 60000 && (!report || report.provisional)) { last = Date.now(); refresh(); } });
