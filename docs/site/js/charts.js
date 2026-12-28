// The charts of the results page: what each asks, how to read it, what it says now, its options and its numbers. Everything is computed from results.json.
export const FOUR = ['regression', 'gbm', 'google', 'gbm_google'];
export const THE = { regression: 'the regression', gbm: 'the GBM', google: 'Google', gbm_google: 'GBM + Google', gbm_tables: 'the GBM on tables only' };
const NAME = { regression: 'Regression', gbm: 'GBM', google: 'Google', gbm_google: 'GBM + Google', gbm_tables: 'GBM, tables only', gbm_facts: 'GBM told the facts', google_tables: 'Google, tables only', google_no_photos: 'Google, no photos',
  control: 'GBM, same formula', average: 'Average of the two', product_rate: 'Past return rate', true_odds: 'True odds' };
export const cap = (s) => s[0].toUpperCase() + s.slice(1), num = (n) => n.toLocaleString('en-US');
export const pc = (x, d = 0) => `${(x * 100).toFixed(d)}%`, two = (x) => x.toFixed(2).replace('-', '−'), signed = (x, f = two) => (x > 0 ? '+' : '') + f(x), points = (x) => `${(x * 100).toFixed(1).replace('-', '−')} points`;
export const span = (v, f) => (v?.[1] == null ? '' : ` (${f(v[1])} to ${f(v[2])})`);
export const has = (v) => v && v[0] != null;
export const side = (v, zero = 0) => (v?.[1] == null ? 0 : v[1] > zero ? 1 : v[2] < zero ? -1 : 0);
/** a minus b from the rows of differences, whichever way round they stand. */
export const minus = (rows, a, b, key) => {
  const r = rows?.find((x) => x.a === a && x.b === b);
  if (r) return r[key];
  const q = rows?.find((x) => x.a === b && x.b === a)?.[key];
  return q && [-q[0], q[2] == null ? null : -q[2], q[1] == null ? null : -q[1]];
};

// --- drawing -------------------------------------------------------------------------------------------------------------------------------
let ctx;
const resolve = (c) => { ctx ??= document.createElement('canvas').getContext('2d'); ctx.fillStyle = c; return ctx.fillStyle; };
export const ink = () => { const s = getComputedStyle(document.documentElement); return Object.fromEntries(['ink', 'soft', 'line', 'rule', 'card', 'plain', 'marker', 'google', 'gbm', 'regression'].map((k) => [k, resolve(s.getPropertyValue(`--${k}`).trim())])); };
const split = (c) => `image://data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 16 16"><path d="M8 0H2a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h6z" fill="${c.gbm}"/><path d="M8 0a8 8 0 0 1 0 16z" fill="${c.google}"/></svg>`)}`;
const look = (key, c) => ({ regression: { symbol: 'triangle', color: c.regression }, gbm: { symbol: 'rect', color: c.gbm }, google: { symbol: 'circle', color: c.google }, gbm_google: { symbol: split(c), color: c.ink } }[key]
  ?? { symbol: 'diamond', color: c.plain });
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const words = (c) => ({ animation: !still, animationDuration: 400, textStyle: { fontFamily: 'Next, system-ui, sans-serif', color: c.ink, fontSize: 13 } });
const tip = (c, formatter, trigger = 'item') => ({ trigger, formatter, backgroundColor: c.card, borderColor: c.rule, textStyle: { color: c.ink, fontSize: 14, fontFamily: 'Next, system-ui, sans-serif' }, confine: true, extraCssText: 'max-width:17rem;white-space:normal;box-shadow:0 4px 18px rgb(0 0 0/.2)' });
const axis = (c, f, more) => ({ type: 'value', axisLine: { show: false }, axisTick: { show: false }, splitLine: { lineStyle: { color: c.line } }, axisLabel: { color: c.soft, fontSize: 12, hideOverlap: true, formatter: f }, nameTextStyle: { color: c.soft, fontSize: 12 }, nameLocation: 'middle', nameGap: 28, ...more });
const diagonal = (c, top) => ({ type: 'line', silent: true, symbol: 'none', data: [[0, 0], [top, top]], lineStyle: { color: c.soft, type: 'dashed', width: 1.2 } });

/** Values with their intervals. One mark to a row (`key` is then a list, one per row), or several series to a row.
 *  series: [{key, name, values: [[value, low, high] per row], more: [text per row]}], ref: [[x, label]] */
function dots(c, { rows, series, min, max, f, name, ref = [], high = 0, names = 124 }) {
  const step = 14, at = (k) => (k - (series.length - 1) / 2) * step, one = series.length === 1, line = Math.max(high, one ? 44 : series.length * step + 14), top = ref.length ? 26 : 8;
  const style = (s, i) => look(Array.isArray(s.key) ? s.key[i] : s.key, c);
  return {
    ...words(c), height: rows.length * line + top + 46,
    tooltip: tip(c, (p) => { const s = series[p.seriesIndex >> 1], v = s.values[p.dataIndex]; return `<b>${one ? rows[p.dataIndex] : s.name}</b>${one ? '' : `<br>${rows[p.dataIndex]}`}<br>${f(v[0])}${v[1] == null ? '' : `<br>95% interval ${f(v[1])} to ${f(v[2])}`}${s.more?.[p.dataIndex] ? `<br>${s.more[p.dataIndex]}` : ''}`; }),
    grid: { left: names, right: 26, top, bottom: 46 },
    xAxis: axis(c, f, { min, max, name, splitNumber: innerWidth < 600 ? 3 : 5, axisLabel: { color: c.soft, fontSize: 12, hideOverlap: true, formatter: f, showMinLabel: null, showMaxLabel: false } }),
    yAxis: { type: 'category', data: rows, inverse: true, axisLine: { show: false }, axisTick: { show: false }, splitLine: { show: !one, lineStyle: { color: c.line } }, axisLabel: { color: c.ink, fontSize: 13, width: names - 12, overflow: 'break', lineHeight: 15 } },
    series: series.flatMap((s, k) => [
      { type: 'custom', silent: true, z: 2, clip: true, encode: { x: [0, 1], y: 2 }, data: s.values.map((v, i) => (v?.[1] != null ? [v[1], v[2], i] : ['-', '-', i])),
        renderItem: (_, api) => { const [a, y] = api.coord([api.value(0), api.value(2)]), b = api.coord([api.value(1), 0])[0]; return Number.isFinite(a) ? { type: 'rect', shape: { x: a, y: y + at(k) - 1.5, width: Math.max(1, b - a), height: 3, r: 1.5 }, style: { fill: style(s, api.value(2)).color, opacity: 0.45 } } : null; } },
      { type: 'scatter', name: s.name, z: 3, symbolSize: one ? 15 : 12, symbolOffset: [0, at(k)],
        data: s.values.map((v, i) => ({ value: [has(v) ? v[0] : '-', i], symbol: style(s, i).symbol, itemStyle: s.hollow ? { color: c.card, borderColor: style(s, i).color, borderWidth: 2.5 } : { color: style(s, i).color, borderColor: c.card, borderWidth: 1 } })),
        label: { show: one, position: 'top', distance: 4, formatter: (p) => (has(s.values[p.dataIndex]) ? f(s.values[p.dataIndex][0]) : ''), color: c.ink, fontSize: 13, fontWeight: 650 },
        markLine: k || !ref.length ? undefined : { silent: true, symbol: 'none', animation: false, lineStyle: { color: c.soft, type: 'dashed', width: 1.2 }, data: ref.map(([x, label], i) => ({ xAxis: x, label: { formatter: label, color: c.soft, fontSize: 12, position: 'start', align: ref.length < 2 ? 'center' : i ? 'left' : 'right' } })) } },
    ]),
  };
}
const cell = (v, f) => (has(v) ? f(v[0]) + span(v, f) : '–'), pct = (x) => pc(x);
const ends = (values, unit, ...also) => { const all = [...values.flat().filter((x) => x != null), ...also]; return [Math.floor(Math.min(...all) / unit + 1e-9) * unit, Math.ceil(Math.max(...all) / unit - 1e-9) * unit].map((x) => +x.toFixed(3)); };
const who = (r) => FOUR.filter((k) => r.scores.everyday.of[k]).map((k) => [k, NAME[k]]);
const few = (g) => (g.few ? ' (few)' : '');

// --- the charts ----------------------------------------------------------------------------------------------------------------------------
const MEASURE = { rank: ['Ranking score', two, 1, 0], auroc: ['Chance to rate the right one riskier', two, 1, 0.5], log_loss: ['Surprise', two, -1, null] };
const GROUPS = {
  clash: ['clash_told', 'clash_untold', 'false_lead', 'no_clash'], denied: ['denied', 'denied_told', 'never_denied'], unsent: ['unsent', 'unsent_told', 'never_unsent'], photo: ['clash_text', 'clash_photo', 'clash_both', 'with_photo', 'no_photo'],
  channel: ['last_channel_email', 'last_channel_chat', 'last_channel_phone'], talks: ['conversations_1', 'conversations_2', 'conversations_3', 'conversations_4'], fresh: ['customer_new', 'customer_old', 'product_new', 'product_old'],
};
const SHORT = { clash_told: 'Clash the customer told', clash_untold: 'Clash never told', false_lead: 'False lead', no_clash: 'No clash', denied: 'Refused before', denied_told: 'Refused, and told a fact', never_denied: 'Never refused', unsent: 'Never sent an item back', unsent_told: 'Never sent, and told a fact', never_unsent: 'All others', clash_text: 'Clash told in words', clash_photo: 'Clash only in a photo',
  clash_both: 'Clash in both', with_photo: 'Has sent a photo', no_photo: 'No photo', customer_new: 'Customer under a year', customer_old: 'Longer', product_new: 'On sale under 3 months', product_old: 'Longer on sale' };

export const CHARTS = [
  {
    id: 'ranking', title: 'Who sorts the orders best?',
    controls: () => [['m', [['rank', 'By true odds'], ['auroc', 'By what came back'], ['log_loss', 'Surprise']]], ['refs', [['no', 'The four'], ['yes', 'With comparisons']]]],
    how: (r, s) => ({ rank: 'Each contestant lines up the everyday orders from safe to risky, and the score says how close that comes to the line by true odds. Further right is better: 1 is the same line, 0 is a guess.',
      auroc: 'Take one order that came back and one that was kept. The figure is the chance that the first was rated riskier. Further right is better, and 0.5 is a guess. Even the true odds don’t reach 1, because luck decides the rest.',
      log_loss: 'How surprised a contestant would be by what really happened, given its ratings (log loss). Further left is better, and confident mistakes cost the most.' }[s.m]) + ' The bar around a mark is its 95% interval.' + (s.m !== 'rank' && r.scores.everyday.effective?.returned < r.scores.everyday.n ? ` Because orders of one customer are alike, these tell as much about what came back as ${num(r.scores.everyday.effective.returned)} unrelated orders would.` : ''),
    now(r, s) {
      const [, f, up] = MEASURE[s.m], of = r.scores.everyday.of, line = who(r).map(([k]) => [k, of[k][s.m]]).filter(([, v]) => has(v)).sort((a, b) => up * (b[1][0] - a[1][0]));
      if (line.length < 2) return null;
      const [[a, va], [b, vb]] = line;
      return `${cap(THE[a])} ${s.m === 'log_loss' ? 'is surprised least' : 'sorts best'}, with ${f(va[0])}, followed by ${THE[b]} with ${f(vb[0])}. ${side(minus(r.differences.everyday, a, b, s.m)) ? 'The difference is clear.' : 'That is too close to call.'}`;
    },
    option(r, s, c) {
      const of = r.scores.everyday.of, [name, f, , guess] = MEASURE[s.m], keys = [...FOUR, ...(s.refs === 'yes' ? ['gbm_tables', 'gbm_facts', 'google_tables', 'google_no_photos', 'average', 'product_rate'] : []), ...(s.m === 'rank' ? [] : ['true_odds'])].filter((k) => has(of[k]?.[s.m]));
      const zero = guess ?? r.scores.everyday.log_loss_of_guessing?.[0], [min, max] = ends(keys.map((k) => of[k][s.m]), 0.05, ...(zero == null ? [] : [zero]));
      return dots(c, { rows: keys.map((k) => NAME[k]), series: [{ key: keys, name, values: keys.map((k) => of[k][s.m]) }], min: s.m === 'rank' ? Math.min(0, min) : min, max: s.m === 'rank' ? 1 : max, f, name, ref: zero == null ? [] : [[zero, 'guessing']] });
    },
    table: (r) => [['', 'Ranking score', 'By what came back (AUROC)', 'Surprise (log loss)', 'Average rating'], Object.entries(r.scores.everyday.of).map(([k, v]) => [NAME[k] ?? k, cell(v.rank, two), cell(v.auroc, two), cell(v.log_loss, two), pc(v.likelihood)])],
  },
  {
    id: 'where', title: 'Where does reading help?',
    controls: (r) => [['g', [['clash', 'What it runs into'], ['denied', 'Refused returns'], ['unsent', 'Approved, never sent'], ['photo', 'Words or photos'], ['channel', 'Last channel'], ['talks', 'Conversations so far'], ['fresh', 'New or not']].filter(([g]) => rowsOf(r, g).length)]],
    how: (r, s) => `${{ clash: 'The same ranking score, for one kind of order at a time. If reading helps, Google should gain in the first row, where the customer has told the shop what the order runs into. When nobody was told, nobody can know. A false lead is something that is over, or no problem for this product.',
      denied: 'The same ranking score, for customers whose return was refused before. The tables count that item as kept, and only the conversation says what was wrong with it.',
      unsent: 'The same ranking score, for customers who once got a return approved and never sent the item, so that it counts as kept. A request that was still open at the time of the order is not among them.' }[s.g] ?? 'The same ranking score, for one kind of order at a time.'} With so many groups, some differences look clear by luck, so none of this gets a verdict.`,
    now(r, s) {
      const line = rowsOf(r, s.g).map((g) => [g, minus(g.differences, 'google', 'gbm', 'rank')]).filter(([, d]) => has(d)).sort((a, b) => b[1][0] - a[1][0]);
      const say = ([g, d]) => `“${SHORT[g.key] ?? g.title}” (${signed(d[0])}, ${side(d) ? 'clear' : 'not clear'}${g.few ? ', few customers' : ''})`;
      return !line.length ? null : line.length === 1 ? `Google against the GBM: ${say(line[0])}.` : `Compared with the GBM, Google does best in the group ${say(line[0])} and worst in ${say(line.at(-1))}.`;
    },
    option(r, s, c) {
      const rows = rowsOf(r, s.g), values = FOUR.map((k) => rows.map((g) => g.of[k]?.rank ?? []));
      return dots(c, { rows: rows.map((g) => (SHORT[g.key] ?? g.title) + few(g)), series: FOUR.map((k, i) => ({ key: k, name: NAME[k], values: values[i], more: rows.map((g) => `${num(g.n)} orders${g.customers ? ` of ${num(g.customers)} customers` : ''}`) })), min: Math.max(-1, ends(values.flat(), 0.2, 0)[0]), max: 1, f: two, name: 'Ranking score' });
    },
    table: (r) => [['Orders', 'Number', 'Came back', 'True odds', ...FOUR.map((k) => NAME[k])], r.groups.filter((g) => g.n).map((g) => [g.title + few(g), num(g.n), g.came_back == null ? '–' : pc(g.came_back), g.true_odds == null ? '–' : pc(g.true_odds), ...FOUR.map((k) => cell(g.of[k]?.rank, two))])],
  },
  {
    id: 'twins', title: 'Same order, two customers: who spots the risky one?',
    show: (r) => r.twins?.pairs > 0,
    controls: (r) => [['h', [['hard', 'Hard pairs'], ['all', 'All pairs'], ['ended', 'It is over'], ['other_person', 'Somebody else’s'], ['harmless', 'Fine with this product'], ['silent', 'Never came up']].filter(([h]) => pairsOf(r, h)?.pairs)]],
    how: (r, s) => `In each pair, the order clashes with something that one of the two customers has told the shop. The figure is the share of pairs in which that customer was rated riskier. Further right is better. ${r.twins.unsaid && s.h !== 'all' ? `Left out ${r.twins.unsaid === 1 ? 'is one pair' : `are ${num(r.twins.unsaid)} pairs`} whose other customer never said that the problem is over. ` : ''}${{
      hard: 'In a hard pair, the other customer also said something that sounds relevant and does no harm, so half is a guess.', all: 'In some of these pairs it is enough to notice that the subject came up, so half is not what guessing gives. Question 4 looks at the hard pairs only.',
      ended: 'Here the other customer spoke of something that is over by now, and told the shop so.', other_person: 'Here the other customer spoke of somebody else’s problem.', harmless: 'Here the other customer spoke of something that this product is fine with.',
      silent: 'Here the other customer never said anything on the subject. It is enough to notice that it came up, so half is not what guessing gives.' }[s.h]}`,
    now(r, s) {
      const g = pairsOf(r, s.h), v = g.right.google, w = g.right.gbm, easy = s.h === 'all' || s.h === 'silent';
      if (!has(v)) return null;
      const d = minus(g.differences, 'google', 'gbm', 'right'), to = side(v, 0.5);
      return `Google picks the right customer in ${pc(v[0])} of ${num(g.pairs)} pairs${easy ? '' : `, which is ${to > 0 ? 'clearly better than' : to < 0 ? 'clearly worse than' : 'not clearly different from'} guessing`}.${has(w) ? ` The GBM gets ${pc(w[0])}${d ? `, and that difference is ${side(d) ? '' : 'not '}clear` : ''}.` : ''}${g.few ? ' These are few pairs.' : ''}`;
    },
    option(r, s, c) { const g = pairsOf(r, s.h), keys = [...FOUR, 'gbm_tables', 'gbm_facts'].filter((k) => has(g.right[k])); return dots(c, { rows: keys.map((k) => NAME[k]), series: [{ key: keys, name: 'Right pairs', values: keys.map((k) => g.right[k]) }], min: 0, max: 1, f: pct, name: 'Pairs with the right customer rated riskier', ref: [[0.5, s.h === 'all' || s.h === 'silent' ? 'half' : 'guessing']] }); },
    table(r) {
      const cols = [['Hard pairs', r.twins.hard], ['All pairs', r.twins], ...r.twins.partners.map((g) => [g.title, g]), ...r.told.how.map((g) => [cap(g.title), g])].filter(([, g]) => g.pairs), rules = r.twins.rules ?? [];
      return [['', ...cols.map(([title, g]) => `${title}, ${num(g.pairs)}`)], [...Object.keys(r.twins.right).map((k) => [NAME[k] ?? k, ...cols.map(([, g]) => cell(g.right[k], pct))]), ...rules.map((x) => [`Rule without reading: ${x.title}`, cell(x.hard, pct), cell(x.all, pct), ...cols.slice(2).map(() => '–')])]];
    },
  },
  {
    id: 'photos', title: 'What do the photos add?',
    show: (r) => photoRows(r).length > 0,
    how: () => 'Google rates the same pairs twice, with the photos (filled mark) and without them (hollow mark). Where the fact stands only in a photo, it can fall below half without, because then only the other customer seems to have said something on the subject. The first row decides question 6. In it, both customers had sent a photo of their home or their life.',
    now(r) { const g = r.verdicts.find((x) => x.id === '6')?.both_showed; return g?.pairs && has(g.right) && has(g.right_no_photos) ? `Where both customers had sent a photo and only it shows the fact, Google gets ${pc(g.right[0])} of ${num(g.pairs)} pairs right with the photos and ${pc(g.right_no_photos[0])} without.${g.few ? ' These are few pairs.' : ''}` : null; },
    option(r, s, c) { const rows = photoRows(r); return dots(c, { rows: rows.map((g) => cap(g.title) + few({ few: g.few_pairs ?? g.few })), series: [{ key: 'google', name: 'Google with the photos', values: rows.map((g) => g.right), more: rows.map((g) => `${num(g.pairs)} pairs`) }, { key: 'google', hollow: true, name: 'Google without the photos', values: rows.map((g) => g.right_no_photos) }], min: 0, max: 1, f: pct, name: 'Pairs that Google gets right', ref: [[0.5, 'guessing']], high: 56 }); },
    table: (r) => [['Told', 'Pairs', 'Right with photos', 'Right without', 'Difference'], photoRows(r).map((g) => [cap(g.title), num(g.pairs), cell(g.right, pct), cell(g.right_no_photos, pct), cell(g.difference, points)])],
  },
  {
    id: 'leads', title: 'Who falls for old news and other people’s problems?',
    show: (r) => FOUR.some((k) => has(r.false_leads?.lift?.twins?.misleading?.of?.[k])),
    controls: (r) => [['k', [['misleading', 'Both'], ['ended', 'It is over'], ['other_person', 'Somebody else’s'], ['harmless', 'Fine with this product']].filter(([k]) => r.false_leads.lift.twins[k]?.n)]],
    how: (r, s) => `The customer has told the shop of a problem that ${{ misleading: 'is over by now, as they also said, or was somebody else’s', ended: 'is over by now, as they also said', other_person: 'was somebody else’s', harmless: 'is real, but this product is fine with it' }[s.k]}. Such orders are compared with those of customers who never mentioned the subject. The figure is how much riskier the order was rated at equal true odds, in log-odds. Zero is right, and beyond 0.3 we call it fooled.`,
    now(r, s) { const { of, n } = r.false_leads.lift.twins[s.k], v = of.google; return has(v) ? `Google rates such orders ${v[0] >= 0 ? 'riskier' : 'safer'} by ${two(Math.abs(v[0]))}, measured on ${num(n)} orders. ${side(v, 0.3) > 0 ? 'It is fooled.' : side(v, 0.3) < 0 ? 'It is not fooled, or hardly.' : 'That doesn’t settle whether it is fooled.'}` : null; },
    option(r, s, c) { const { of } = r.false_leads.lift.twins[s.k], keys = [...FOUR, 'gbm_tables'].filter((k) => has(of[k])), [min, max] = ends(keys.map((k) => of[k]), 0.2, 0, 0.4); return dots(c, { rows: keys.map((k) => NAME[k]), series: [{ key: keys, name: 'Rated riskier by', values: keys.map((k) => of[k]) }], min, max, f: two, name: 'Rated riskier by, in log-odds', ref: [[0, 'right'], [0.3, 'fooled']] }); },
    table: (r) => { const l = r.false_leads.lift.twins, kinds = ['misleading', 'ended', 'other_person', 'harmless']; return [['', `Both, ${num(l.misleading.n)}`, `It is over, ${num(l.ended.n)}`, `Somebody else’s, ${num(l.other_person.n)}`, `Fine with this product, ${num(l.harmless.n)}`], Object.keys(l.misleading.of).map((k) => [NAME[k] ?? k, ...kinds.map((x) => cell(l[x].of[k], two))])]; },
  },
  {
    id: 'calibration', title: 'Does 30% mean 30%?', first: { w: 'google' },
    controls: (r) => [['w', who(r)]],
    how: () => 'Orders with similar ratings are put together. A contestant that means what it says has its marks on the dashed line. Above the line, orders were riskier than rated, below it, safer. The small hollow marks show how many really came back, with the interval that chance allows.',
    now(r, s) { const v = r.scores.everyday.of[s.w], lean = side(v?.lean); return has(v?.gap) ? `${cap(THE[s.w])} is off by ${points(v.gap[0])} on average${lean ? `, and rates orders ${lean > 0 ? 'too risky' : 'too safe'} by ${points(Math.abs(v.lean[0]))} overall` : ''}.` : null; },
    option(r, s, c) {
      const rows = (r.calibration.everyday[s.w] ?? []).filter((b) => b.n && b.said != null), st = look(s.w, c), top = Math.min(1, Math.ceil(Math.max(0.2, ...rows.flatMap((b) => [b.said, b.true_odds, b.came_back?.[0] ?? 0])) * 10 + 0.3) / 10);
      return { ...words(c), height: 360, grid: { left: 54, right: 20, top: 16, bottom: 46 }, xAxis: axis(c, pct, { min: 0, max: top, name: `What ${THE[s.w]} says` }), yAxis: axis(c, pct, { min: 0, max: top, name: 'What was true', nameGap: 40 }),
        tooltip: tip(c, (p) => { const b = rows[p.dataIndex]; return `<b>Rated ${pc(b.from)} to ${pc(b.to)}</b><br>${num(b.n)} orders<br>average rating ${pc(b.said, 1)}<br>true odds ${pc(b.true_odds, 1)}<br>came back ${cell(b.came_back, pct)}`; }),
        series: [diagonal(c, top),
          { type: 'custom', silent: true, z: 1, clip: true, data: rows.map((b) => [b.said, b.came_back?.[1] ?? '-', b.came_back?.[2] ?? '-']), renderItem: (_, api) => { const [x, y] = api.coord([api.value(0), api.value(1)]), z = api.coord([0, api.value(2)])[1]; return Number.isFinite(y) ? { type: 'rect', shape: { x: x - 1, y: z, width: 2, height: y - z }, style: { fill: c.rule } } : null; } },
          { name: 'came back', type: 'scatter', z: 2, symbolSize: 9, data: rows.map((b) => [b.said, b.came_back?.[0] ?? '-']), itemStyle: { color: c.card, borderColor: c.soft, borderWidth: 2 } },
          { name: 'true odds', type: 'line', z: 3, symbol: st.symbol, symbolSize: 13, lineStyle: { color: s.w === 'gbm_google' ? c.soft : st.color, width: 2 }, itemStyle: { color: st.color, borderColor: c.card, borderWidth: 1 }, data: rows.map((b) => [b.said, b.true_odds]) }] };
    },
    table: (r) => [['Contestant', 'Rated', 'Orders', 'Average rating', 'True odds', 'Came back'], who(r).flatMap(([k, n]) => (r.calibration.everyday[k] ?? []).filter((b) => b.n).map((b) => [n, `${pc(b.from)} to ${pc(b.to)}`, num(b.n), pc(b.said, 1), pc(b.true_odds, 1), cell(b.came_back, pct)]))],
  },
  {
    id: 'risk', title: 'If the shop could only check a few orders',
    how: () => 'Say the shop calls the customers whose orders look riskiest. The figure is the share of all returns that would be among them, by true odds. Further right is better. Picking at random would catch 5, 10 and 20%.',
    now(r) { const d = r.risk.everyday, i = d.shares.indexOf(0.1), line = FOUR.map((k) => [k, d.of[k]?.expected[i]]).filter(([, v]) => has(v)).sort((a, b) => b[1][0] - a[1][0]); return line.length > 1 ? `By checking one order in ten, ${THE[line[0][0]]} would catch ${pc(line[0][1][0])} of the returns, and ${THE[line.at(-1)[0]]} ${pc(line.at(-1)[1][0])}.` : null; },
    option(r, s, c) { const d = r.risk.everyday, keys = FOUR.filter((k) => d.of[k]); return dots(c, { rows: d.shares.map((x) => `Riskiest ${pc(x)}`), series: keys.map((k) => ({ key: k, name: NAME[k], values: d.of[k].expected })), min: 0, max: ends(keys.map((k) => d.of[k].expected.flat()), 0.1, 0.2)[1], f: pct, name: 'Share of all returns caught' }); },
    table: (r) => { const d = r.risk.everyday; return [['', ...d.shares.flatMap((x) => [`Riskiest ${pc(x)}, by true odds`, 'by what came back'])], Object.entries(d.of).map(([k, v]) => [NAME[k] ?? k, ...d.shares.flatMap((_, i) => [cell(v.expected[i], pct), cell(v.came_back[i], pct)])])]; },
  },
  {
    id: 'history', title: 'How much history does a trained model need?',
    show: (r) => r.learning_curve?.curves,
    how: (r) => `The models were trained again and again on small parts of the past orders, up to ${r.learning_curve.draws} times for each size. The line is the average, and the band holds the middle 80%. Google’s line is flat because it was not trained here. Where a curve crosses it, the shop has enough history to do without Google.`,
    now(r) {
      const d = r.learning_curve.reading?.gbm?.spearman;
      if (!d) return r.provisional ? 'Google’s line will be added when the run is finished.' : 'The curves haven’t been compared with Google yet.';
      const up = d.google_clearly_ahead_up_to, from = d.model_clearly_ahead_from, x = d.averages_cross_between;
      return [up ? `Up to ${num(up)} past orders, Google is clearly ahead of the GBM.` : 'Google isn’t clearly ahead of the GBM even at the smallest size.', x ? `The averages cross between ${num(x[0])} and ${num(x[1])}.` : '', from ? `From ${num(from)} on, the GBM is clearly ahead.` : 'The GBM isn’t clearly ahead even with all of them.'].filter(Boolean).join(' ');
    },
    option(r, s, c) {
      const l = r.learning_curve, keys = ['regression', 'gbm', 'gbm_tables'].filter((k) => l.curves[k]), google = l.google?.spearman, shown = [...keys, ...(google == null ? [] : ['google'])], low = ends(keys.map((k) => l.curves[k].flatMap((x) => x.rank)), 0.1, google ?? 1)[0];
      const band = (k) => ({ type: 'custom', silent: true, z: 1, clip: true, data: [[l.sizes[0], 0]], renderItem: (_, api) => { const p = l.curves[k]; return { type: 'polygon', shape: { points: [...p.map((x) => api.coord([x.n, x.rank[1]])), ...[...p].reverse().map((x) => api.coord([x.n, x.rank[2]]))] }, style: { fill: look(k, c).color, opacity: 0.16 } }; } });
      const line = (k, data, more) => ({ type: 'line', name: NAME[k], z: 3, symbol: look(k, c).symbol, symbolSize: 9, lineStyle: { width: 2, color: look(k, c).color }, itemStyle: { color: look(k, c).color }, data, ...more });
      return { ...words(c), animation: false, height: 420, grid: { left: 50, right: 20, top: 12, bottom: 96 },
        legend: { bottom: 0, itemWidth: 14, itemHeight: 11, textStyle: { color: c.ink, fontSize: 13 }, data: shown.map((k) => ({ name: NAME[k], icon: look(k, c).symbol, itemStyle: { color: look(k, c).color } })) },
        tooltip: tip(c, (ps) => `<b>${num(ps[0].value[0])} past orders</b>${ps.map((p) => `<br>${p.seriesName}: ${two(p.value[1])}`).join('')}`, 'axis'),
        xAxis: axis(c, (x) => (x >= 1000 ? `${x / 1000}k` : x), { type: 'log', min: l.sizes[0], max: l.sizes.at(-1), name: 'Past orders used for training', splitLine: { show: false } }), yAxis: axis(c, (x) => x.toFixed(1), { min: low, max: 1, name: 'Ranking score', nameGap: 34 }),
        series: [...keys.map(band), ...keys.map((k) => line(k, l.curves[k].map((x) => [x.n, x.rank[0]]))), ...(google == null ? [] : [line('google', l.sizes.map((n) => [n, google]), { symbolSize: 6 })])] };
    },
    table: (r) => { const l = r.learning_curve, keys = ['regression', 'gbm', 'gbm_tables'].filter((k) => l.curves[k]); return [['Past orders', 'Returns among them', ...keys.map((k) => NAME[k])], l.curves[keys[0]].map((row, i) => [num(row.n), num(Math.round(row.returns)), ...keys.map((k) => { const v = l.curves[k][i].rank; return `${two(v[0])} (${two(v[1])} to ${two(v[2])})`; })])]; },
  },
  {
    id: 'orders', title: 'Every order at once', first: { w: 'google' },
    show: (r) => r.orders?.rows?.length > 0,
    controls: (r) => [['w', who(r)], ['p', [['everyday', 'Everyday orders'], ['twins', 'Pairs']].filter(([p]) => p === 'everyday' || r.twins?.pairs)]],
    how: () => 'Each mark is one test order. The further right, the likelier it truly was to come back. The higher, the riskier it was rated. The closer the marks lie to the dashed line, the better. Yellow diamonds are orders that run into something the customer had told the shop.',
    now(r, s) { const { told, rest } = ordersOf(r, s); if (told.length < 30) return null; const mean = (i) => told.reduce((a, o) => a + o[i], 0) / told.length; return `Among these ${num(told.length + rest.length)} orders, where the customer had told the shop of the problem, the true odds are ${pc(mean(0))} on average, and ${THE[s.w]} says ${pc(mean(1))}.`; },
    option(r, s, c) {
      const { told, rest } = ordersOf(r, s), st = look(s.w, c), both = s.w === 'gbm_google';
      return { ...words(c), animation: false, height: 420, grid: { left: 54, right: 20, top: 12, bottom: 46 }, xAxis: axis(c, pct, { min: 0, max: 1, name: 'True odds' }), yAxis: axis(c, pct, { min: 0, max: 1, name: `What ${THE[s.w]} says`, nameGap: 40 }),
        tooltip: tip(c, (p) => `True odds ${pc(p.value[0], 1)}<br>${NAME[s.w]} says ${pc(p.value[1], 1)}`),
        series: [diagonal(c, 1), { type: 'scatter', symbol: both ? 'circle' : st.symbol, symbolSize: rest.length > 5000 ? 3.5 : 5, itemStyle: { color: both ? c.plain : st.color, opacity: rest.length > 5000 ? 0.25 : 0.38 }, data: rest }, { type: 'scatter', symbol: 'diamond', symbolSize: told.length > 500 ? 7 : 9, z: 4, itemStyle: { color: c.marker, borderColor: c.ink, borderWidth: 1 }, data: told }] };
    },
    table: (r) => [['True odds', 'Orders', 'Came back', ...FOUR.map((k) => NAME[k])], r.bands.filter((b) => b.n).map((b) => [`${pc(b.from)} to ${pc(b.to)}`, num(b.n), cell(b.came_back, pct), ...FOUR.map((k) => (b.said[k] == null ? '–' : pc(b.said[k], 1)))])],
  },
];
function rowsOf(r, g) { return GROUPS[g].map((k) => r.groups.find((x) => x.key === k)).filter((x) => x?.n && FOUR.some((k) => has(x.of[k]?.rank))); }
function pairsOf(r, h) { return h === 'all' ? r.twins : h === 'hard' ? r.twins.hard : r.twins.partners.find((g) => g.key === h); }
function photoRows(r) { const v = r.verdicts.find((x) => x.id === '6') ?? {}; return [['Hard pairs, both sent one', v.both_showed], ['The same, where words and photos match', v.matching_photos?.few ? null : v.matching_photos], ['Hard pairs, told by photo only', v.all_hard], ...(r.photos?.told ?? []).map((g) => [`All pairs, ${g.title}`, g])].filter(([, g]) => g).map(([title, g]) => ({ ...g, title })).filter((g) => g.pairs && has(g.right) && has(g.right_no_photos)); }
function ordersOf(r, s) { const at = (k) => r.orders.columns.indexOf(k), [x, y, how, clash, pair] = [at('true_odds'), at(s.w), at('told_how'), at('clash'), at('pair')], told = [], rest = []; for (const o of r.orders.rows) if (o[y] != null && (o[pair] != null) === (s.p === 'twins')) (o[how] && o[clash] ? told : rest).push([o[x] / 1000, o[y] / 1000]); return { told, rest }; }
