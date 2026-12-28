// "Meet the shop": everything here is read from data/*.json, which tools/build_site_data.py writes (shapes: README.md).
const $ = (s, root = document) => root.querySelector(s), $$ = (s, root = document) => [...root.querySelectorAll(s)];
const get = (name) => fetch(`data/${name}`).then((r) => (r.ok ? r.json() : null)).catch(() => null);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const num = (n) => n.toLocaleString('en-US'), pct = (x, d = 0) => `${(x * 100).toFixed(d)}%`, many = (n, one, more = `${one}s`) => `${num(n)} ${n === 1 ? one : more}`;
const cap = (s) => s[0].toUpperCase() + s.slice(1), plain = (s) => (WORDS[s] ?? s.replaceAll('_', ' '));
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const month = (d) => `${MONTHS[d.slice(5, 7) - 1]} ${d.slice(0, 4)}`, day = (d) => `${MONTHS[d.slice(5, 7) - 1]} ${+d.slice(8, 10)}, ${d.slice(0, 4)}`;
const place = (d) => ((+d.slice(0, 4) - 2021) * 12 + (d.slice(5, 7) - 1) + (d.slice(8, 10) || 15) / 31) / 72 * 100;  // 2021 to 2026 as 0 to 100

const WORDS = {
  full_time: 'full-time job', part_time: 'part-time job', at_home: 'at home', with_family: 'with family', owning: 'own home', sharing: 'shares a place', no_children: 'no children', partnered: 'with a partner',
  small_children: 'small children', school_children: 'children at school', grown_children_home: 'grown children at home', empty_nest: 'children have left', limited: 'lasting limitation', minor: 'under 18', trying: 'trying it out',
  lapsed: 'not buying', first: 'first contact', info_asked: 'details asked', photo_asked: 'photo asked', changed_mind: 'changed mind', no_reason_given: 'no reason given', not_as_described: 'not as described', wrong_item: 'wrong item',
  second_language: 'English is a second language', ages: 'Age', place: 'Home', home: 'Building', disability: 'Disability', young: 'Has young children', alone: 'Lives alone', partnership: 'Partner', income: 'Household income', region: 'Region', work: 'Work',
};
// why the shop said no, from the hidden side
const NO = { window: 'the 30 days were over', worn: 'it had been worn or used', hygiene: 'worn underwear and opened personal care can’t go back', opened_food: 'opened food can’t go back', final_sale: 'it was a final sale', customer_damage: 'the customer had damaged it', incomplete: 'parts or packaging were missing' };
const FIELD = { ages: { 18: '18 to 24', 25: '25 to 34', 35: '35 to 44', 45: '45 to 54', 55: '55 to 64', 65: '65 to 74', 75: '75 and older' },
  income: { 0: 'under $25,000', 25: '$25,000 to 50,000', 50: '$50,000 to 75,000', 75: '$75,000 to 100,000', 100: '$100,000 to 150,000', 150: '$150,000 to 200,000', 200: '$200,000 or more' },
  place: { owning: 'owns', renting: 'rents', sharing: 'shares', with_family: 'with family' }, home: { apartment_block: 'medium building', attached: 'row house', detached: 'house', large_building: 'large building', mobile_home: 'mobile home', small_building: 'two to four units' } };
const ICON = {
  email: '<path d="M3 5.5h18v13H3z M3.5 6l8.5 7 8.5-7"/>', chat: '<path d="M4 4.5h16v11.5H10l-4.5 4v-4H4z"/>',
  phone: '<path d="M6.5 3.5l3 .5 1 4-2 1.7a12 12 0 0 0 5.8 5.8l1.7-2 4 1 .5 3c-.3 1.6-1.6 2.7-3.2 2.5C10 19.200 4.800 14 4 6.700 3.800 5.100 4.900 3.800 6.500 3.500z"/>',
};
const icon = (c) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true">${ICON[c]}</svg>`;
const TALK = { email: 'Email', chat: 'Chat', phone: 'Phone call' };
const ENDS = { approved: ['good', '✓ return approved'], refunded: ['good', '✓ refunded'], replaced: ['good', '✓ replaced'], store_credit: ['good', '✓ store credit'], refused: ['bad', '✕ return refused'], escalated: ['warn', '↑ passed on'], closed: ['open', '– answered'] };
const ending = (o) => { const [kind, text] = ENDS[o] ?? ['open', plain(o)]; return `<span class="chip ${kind}">${text}</span>`; };
const press = (buttons, on) => buttons.forEach((b) => b.setAttribute('aria-pressed', b === on));

// --- one customer ------------------------------------------------------------------------------------------------------------------------
let person, talkAt;

const LANES = [['work', 'Work'], ['partnership', 'Partner'], ['home', 'Home'], ['family', 'Children'], ['health', 'Health']];
const FEEL = { loyal: 'good', annoyed: 'bad', wary: 'bad', gone: 'bad' }, HEALTH = { ill: 'bad', injured: 'bad', limited: 'bad' };
const strip = (from, spells, colour = {}) => { let at = from; return `<div class="strip">${spells.map(([s, n]) => { const left = at / 0.72; at += n; const label = cap(plain(s)); return `<i class="${s === 'minor' ? 'none' : colour[s] ?? ''}" style="left:${left}%;width:${n / 0.72}%" title="${label}, ${many(n, 'month')}">${n > 6 ? label : ''}</i>`; }).join('')}</div>`; };
const lane = (title, inner, cls = '') => `<div class="lane ${cls}"><b>${title}</b>${inner}</div>`;

/** What became of the item that a conversation is about. */
const backOf = (p, t) => p.orders.filter((o) => o.id === t.order).flatMap((o) => o.lines).filter((x) => x.back && (!t.line || x.line === t.line)).map((x) => x.back);
const FATE = { refused: ['denied', 'return refused'], not_sent: ['unsent', 'return approved, never sent'] };

function years(p) {
  const lines = p.orders.flatMap((o) => o.lines.map((x) => ({ ...x, at: o.at })));
  const dots = lines.sort((a, b) => !!a.back - !!b.back).map((x) => { const [mark, how] = !x.back ? ['', 'kept'] : FATE[x.back.outcome] ?? ['back', 'returned'];
    return `<span class="${mark}" style="left:${place(x.at)}%" title="${esc(x.title)}, ${day(x.at)}, ${how}"></span>`; }).join('');
  const talks = p.conversations.map((t, i) => `<button type="button" data-talk="${i}" class="${t.messages.some((m) => m.told?.some(([k]) => own(p, k))) ? 'says' : ''}" style="left:${place(t.at)}%" aria-label="${TALK[t.channel]}, ${day(t.at)}" title="${TALK[t.channel]}, ${day(t.at)}">${icon(t.channel)}</button>`).join('');
  const facts = p.facts.map((f) => { const a = f.since ? place(f.since) : 0, b = f.until ? place(f.until) : 100, said = f.told.length;
    return lane(cap(f.meaning), `<div class="strip"><i class="${said ? 'fact' : 'unsaid'}" style="left:${a}%;width:${Math.max(1, b - a)}%">${said ? 'told the shop' : 'never told'}</i></div>`, 'secret'); }).join('');
  return `<div class="years">
    ${lane(`Contacts with the shop`, `<div class="strip dots talks">${talks}</div>`)}
    ${lane('Orders', `<div class="strip dots">${dots}</div>`)}
    ${lane('What they think of the shop', strip(p.shop_states.from, p.shop_states.spells, FEEL), 'secret')}
    ${facts}
    ${LANES.map(([k, title]) => lane(title, strip(0, p.states[k], k === 'health' ? HEALTH : {}), 'secret')).join('')}
    <div class="axis" aria-hidden="true">${[2021, 2022, 2023, 2024, 2025, 2026].map((y) => `<span>${y}</span>`).join('')}</div>
    <ul class="key"><li><i></i>kept</li><li><i class="back"></i>returned</li><li><i class="denied"></i>wanted to return it, refused</li>${lines.some((x) => x.back?.outcome === 'not_sent') ? '<li><i class="unsent"></i>return approved, never sent</li>' : ''}<li class="secret"><i class="fact"></i>a fact came up</li><li class="secret"><i class="unsaid"></i>a fact the shop was never told</li></ul></div>`;
}
const own = (p, kind) => p.facts.some((f) => f.kind === kind);

function orders(p) {
  const rows = [...p.orders].reverse().flatMap((o) => o.lines.map((x) => {
    const chips = [];
    if (x.back) chips.push(x.back.outcome === 'refused' ? `<span class="chip bad">✕ return refused, said “${plain(x.back.reason)}”</span>` : x.back.outcome === 'not_sent' ? `<span class="chip warn">– return approved, never sent, said “${plain(x.back.reason)}”</span>` : `<span class="chip open">↩ returned, “${plain(x.back.reason)}”</span>`);
    x.clash.forEach((k) => chips.push(`<span class="chip fact secret">clashes: ${esc(p.facts.find((f) => f.kind === k)?.meaning ?? plain(k))}</span>`));
    if (o.gift) chips.push('<span class="chip">gift</span>');
    return `<tr><td><time>${day(o.at)}</time></td><td>${esc(x.title)}${x.size ? `, size ${esc(x.size)}` : ''}${x.qty > 1 ? `, ${x.qty} pieces` : ''}<br>${chips.join('')}</td><td class="num">$${x.price.toFixed(2)}</td><td class="num secret">${pct(x.odds)}</td></tr>`;
  }));
  return `<details class="orders"><summary>All ${many(rows.length, 'order line')}</summary><div class="scroll"><table><thead><tr><th>Date</th><th>Item</th><th class="num">Price</th><th class="num secret">True odds of a return</th></tr></thead><tbody>${rows.join('')}</tbody></table></div></details>`;
}

const photos = (p, m) => m.photos.map((id) => (p.pictures?.includes(id) ? `<img class="pic" src="data/photos/${id}.jpg" alt="The photo the customer sent" loading="lazy">` : '<span class="nopic">A photo was sent here. It has not been drawn yet.</span>')).join('');
const HOW = { now: '', photo: ', in the photo only', ended: ', and it is over', near_miss: ', but this is no problem for the item' };
const notes = (p, m) => (m.told ?? []).map(([kind, how]) => { const f = p.facts.find((x) => x.kind === kind);
  return `<span class="said secret ${f ? '' : 'other'}">${f ? `Tells the shop: ${esc(f.meaning)}${HOW[how] ?? ''}` : 'About somebody else, so it doesn’t matter here'}</span>`; }).join('');

function talk(p, i) {
  const t = p.conversations[i];
  let mood = '';
  const change = (m) => { if (m.mood === mood) return ''; const text = mood ? `now ${m.mood}` : m.mood; mood = m.mood; return `<span class="mood secret">${esc(p.name)}: ${text}</span>`; };
  const cls = (m) => (m.told?.some(([k]) => own(p, k)) ? 'has-said' : '');
  const body = t.messages.map((m) => {
    const who = m.from === 'customer' ? p.name : t.agent_name, after = notes(p, m), feel = change(m);
    if (t.channel === 'email') {
      const [, subject, rest] = m.text.match(/^Subject: (.*)\n+([^]*)$/) ?? [null, '', m.text];
      const text = esc(rest).replace(/((?:^|\n)&gt;[^\n]*(?:\n&gt;[^\n]*)*)/g, (q) => `<span class="quoted">${q.trim().replace(/^&gt; ?/gm, '')}</span>`);
      return `<div class="msg ${cls(m)}"><span class="head">${subject ? `<b>${esc(subject)}</b>` : ''}From ${esc(who)}, ${day(m.at)}</span>${text}${photos(p, m)}${after}${feel}</div>`;
    }
    if (t.channel === 'chat') return `<div class="bubble ${m.from} ${cls(m)}"><span class="sr">${esc(who)}: </span>${esc(m.text)}${photos(p, m)}${after}<time>${m.at.slice(11, 16)}</time></div>${feel}`;
    return `<div class="turn ${m.from} ${cls(m)}"><b>${esc(who)}</b><span>${esc(m.text)}${photos(p, m)}${after}</span>${feel}</div>`;
  }).join('');
  const no = t.outcome === 'refused' && NO[backOf(p, t).find((b) => b.denied)?.denied];
  const refused = t.outcome === 'refused' ? `<p class="small">${no ? `The shop said no because ${no}. ` : ''}In the tables this item counts as kept, with “refused” beside it. Why ${esc(p.name)} wanted to be rid of it stands only here.</p>` : '';
  const lapsed = backOf(p, t).find((b) => b.outcome === 'not_sent' && b.via === t.channel);
  const unsent = lapsed ? `<p class="small">The shop said yes, but the item never came. ${lapsed.closed_at ? `On ${day(lapsed.closed_at)} the request closed` : 'The request closed after 30 days'}, and the item counts as kept.</p>` : '';
  const head = `<header><b>${TALK[t.channel]} with ${esc(t.agent_name)}</b>, ${day(t.at)}. ${t.about ? `About: ${esc(t.about)}` : ''}</header>`;
  return `<div class="talk ${t.channel}">${head}${t.channel === 'email' ? body : `<div class="body">${body}</div>`}</div>${refused}${unsent}`;
}

function openTalk(i, move) {
  talkAt = i;
  $('#talk').innerHTML = talk(person, i);
  $$('[data-talk]').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.talk === i));
  const card = $(`.talks-pick [data-talk="${i}"]`), box = $('.talks-pick');
  box.scrollLeft = card.offsetLeft - box.offsetLeft - (box.clientWidth - card.clientWidth) / 2;
  if (move) $('#talks').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
}

function show(p) {
  person = p;
  const said = p.facts.filter((f) => f.told.length).length;
  const no = p.conversations.findIndex((t) => t.outcome === 'refused'), refusedAt = no >= 0 ? no : p.conversations.findIndex((t) => backOf(p, t).some((b) => b.outcome === 'not_sent' && b.via === t.channel)), saidAt = p.conversations.findIndex((t) => t.messages.some((m) => m.told?.some(([k]) => own(p, k))));
  $('#person').innerHTML = `<h3>${esc(p.name)}<span class="secret">, ${p.age}</span></h3>
    <p class="record">Customer ${p.record.id}, account since ${month(p.record.account_opened)}, ships to the ${p.record.region}, ${p.record.marketing ? 'gets' : 'doesn’t get'} the newsletter</p>
    <p class="secret">${esc(p.backstory)}</p>
    <p class="only-shop">Beyond this line, the orders and the conversations, the shop knows nothing about ${esc(p.name)}.</p>
    <h4>Six years at a glance</h4>${years(p)}
    <div class="secret"><details><summary>What happened in ${esc(p.name)}’s life</summary><ul class="life-list">${p.life.map((e) => `<li><time>${month(e.when)}</time> ${esc(e.text)}</li>`).join('') || '<li>Nothing that changed much.</li>'}</ul></details></div>
    ${orders(p)}
    <div class="secret"><h4>The facts that matter</h4><p>${p.facts.length ? `${cap(esc(p.name))} has ${many(p.facts.length, 'lasting fact')} that can spoil a purchase${said === p.facts.length ? ', and has mentioned ' + (said === 1 ? 'it' : 'all of them') : said ? `, and the shop has heard of ${said}` : ', and the shop has heard of none'}.` : 'There is none.'}</p>
      <ul class="facts">${p.facts.map((f) => { const first = f.told[0], at = first && p.conversations.findIndex((t) => t.id === first.conversation);
        return `<li><span>${esc(f.meaning)} <small>${f.since ? `since ${month(f.since)}` : ''}${f.until ? ` until ${month(f.until)}` : ''}</small></span>${first ? `<button type="button" class="chip fact" data-talk="${at}">told in ${month(p.conversations[at].at)}</button>` : '<span class="chip">– never told</span>'}</li>`; }).join('')}</ul></div>
    <h4 id="talks">The conversations</h4>
    <div class="talks-pick">${p.conversations.map((t, i) => `<button type="button" data-talk="${i}"><span class="when">${icon(t.channel)} ${month(t.at)}</span><b>${esc(t.about ?? plain(t.topic))}</b>${ending(t.outcome)}</button>`).join('')}</div>
    <div id="talk"></div>`;
  $$('[data-talk]').forEach((b) => b.addEventListener('click', () => openTalk(+b.dataset.talk, !b.closest('.talks-pick'))));
  openTalk(Math.max(refusedAt, saidAt < 0 ? 0 : refusedAt >= 0 ? refusedAt : saidAt, 0));
}

$$('[data-view]').forEach((b) => b.addEventListener('click', () => { press($$('[data-view]'), b); $('#customers').classList.toggle('shop-view', b.dataset.view === 'shop'); }));

// --- the shop as a whole -------------------------------------------------------------------------------------------------------------------
function people(index) {
  const t = index.totals;
  $('#totals').innerHTML = [[t.customers, 'customers'], [t.lines, 'order lines'], [t.returned, 'came back'], [t.conversations, 'conversations'], [t.messages, 'messages'], [t.photos, 'photos sent']].map(([n, what]) => `<div><dt>${what}</dt><dd>${num(n)}</dd></div>`).join('');
  if (index.sample) { $('#sample').hidden = false; $('#sample').innerHTML = `<b>This is a trial shop.</b> The real one is still being built. The same program made these ${num(t.customers)} people to try everything out, so the numbers on this page will change, and nobody here will be in the test.`; }
  const box = $('#people');
  box.innerHTML = index.customers.map((c, i) => `<button type="button" data-file="${c.file}" aria-pressed="false"><b>${esc(c.name)}, ${c.age}</b><span>${many(Object.values(c.channels).reduce((a, b) => a + b, 0), 'conversation')}${c.photos ? ', photo' : ''}</span></button>`).join('');
  const open = async (b) => { press($$('button', box), b); const p = await get(b.dataset.file); if (p && b.getAttribute('aria-pressed') === 'true') { show(p); history.replaceState(null, '', `#${b.dataset.file.match(/\d+/)[0]}`); } };
  $$('button', box).forEach((b) => b.addEventListener('click', () => open(b)));
  const wanted = $(`[data-file*="${/^#\d\d$/.test(location.hash) ? location.hash.slice(1) : '01'}"]`, box), hash = location.hash;
  open(wanted ?? $('button', box)).then(() => { if (hash) { if (!/^#\d\d$/.test(hash)) history.replaceState(null, '', hash); document.getElementById(hash.slice(1))?.scrollIntoView(); } });
}

function agents(list) {
  let open = false;
  const draw = () => {
    const [, key, up] = $('#agent-sort').value.match(/(\w+)(-?)/), sorted = [...list].sort((a, b) => (up ? 1 : -1) * (a[key] - b[key]));
    $('#agent-list').innerHTML = sorted.slice(0, open ? 99 : innerWidth < 640 ? 3 : 6).map((a) => `<article class="card"><h3>${esc(a.name)} <span class="chip">${a.style}</span></h3><p>${esc(a.story)}</p>${a.says[0] ? `<q>${esc(a.says[0])}</q>` : ''}
      <dl class="meters">${[['patience', 'Patient'], ['listening', 'Listens'], ['strictness', 'Strict'], ['accuracy', 'Careful with records']].map(([k, w]) => `<dt>${w}</dt><dd role="img" aria-label="${pct(a[k])}" title="${pct(a[k])}"><i style="width:${a[k] * 100}%"></i></dd>`).join('')}</dl>
      <small>${a.channels.map((c) => ({ email: 'email', chat: 'chat', phone: 'phone' }[c])).join(', ')}. ${many(a.conversations, 'conversation')}, ${a.refused || 'no'} ${a.refused === 1 ? 'refusal' : 'refusals'}${a.left ? `. Left in ${month(a.left)}` : ''}</small></article>`).join('');
    $('#agent-more').hidden = false;
    $('#agent-more').textContent = open ? 'Show fewer' : `Show all ${list.length} agents`;
  };
  $('#agent-sort').addEventListener('change', draw);
  $('#agent-more').addEventListener('click', () => { open = !open; draw(); if (!open) $('#agents').scrollIntoView(); });
  draw();
}

function bands(found) {
  const box = $('#bands');
  if (!found?.rows?.length) { box.innerHTML = '<p class="note">The finished shop has not been measured yet. The figures will be here once it has, whether they lie in the ranges or not.</p>'; return; }
  const inside = (r) => r.value >= r.low && r.value <= r.high, d = (x) => pct(x, Number.isInteger(+(x * 100).toFixed(6)) ? 0 : 1), out = found.rows.filter((r) => !inside(r));
  const GROUPS = { overall: 'All orders', denied: 'Refusals', category: 'By kind of product', reason: 'Reasons', returners: 'Who returns' }, BASIS = { sourced: 'published', worked_out: 'worked out from surveys', judged: 'our judgment' };
  box.innerHTML = `<p class="now">${found.sample ? `The trial shop, ${num(found.lines)} order lines: ` : ''}${out.length ? `${found.rows.length - out.length} of ${found.rows.length} figures lie in their range.` : `${found.sample ? 'all' : 'All'} ${found.rows.length} figures lie in their range.`}</p>` + Object.keys(GROUPS).map((g) => { const rows = found.rows.filter((r) => (r.group in GROUPS ? r.group : 'overall') === g); if (!rows.length) return '';
    const top = Math.max(...rows.flatMap((r) => [r.high, r.value])) * 1.1;
    return `<h3>${GROUPS[g]}</h3><div class="cmp bands">${rows.map((r) => `<div class="row"><span>${esc(r.title)}</span><div class="track" aria-hidden="true"><i class="band" style="left:${r.low / top * 100}%;width:${(r.high - r.low) / top * 100}%"></i><i class="dot" style="left:${r.value / top * 100}%"></i></div><span><b>${pct(r.value, 1)}</b> <small>${d(r.low)} to ${d(r.high)}, ${BASIS[r.basis] ?? ''}</small> ${inside(r) ? '<span class="chip good">✓ in range</span>' : '<span class="chip bad">✕ outside</span>'}</span></div>`).join('')}</div>`; }).join('');
}

function census(found) {
  const pick = $('#census-pick');
  pick.innerHTML = found.fields.map((f, i) => `<button type="button" aria-pressed="false" data-i="${i}">${cap(plain(f.field))}</button>`).join('');
  const draw = (i) => {
    const { field, rows } = found.fields[i], label = (v) => cap(FIELD[field]?.[v] ?? plain(v)), top = Math.max(...rows.flatMap((r) => r.slice(1))) * 1.08;
    const far = rows.reduce((a, b) => (Math.abs(b[2] - b[1]) > Math.abs(a[2] - a[1]) ? b : a)), gap = (far[2] - far[1]) * 100;
    press($$('button', pick), $(`[data-i="${i}"]`, pick));
    $('#census').innerHTML = `<p class="now">The largest difference is ${Math.abs(gap).toFixed(1)} points: “${label(far[0]).toLowerCase()}” is ${pct(far[2], 1)} of the shop’s ${num(found.people)} people and ${pct(far[1], 1)} of the survey.</p>
      <div class="cmp">${rows.map(([v, c, s]) => `<div class="row"><span>${label(v)}</span><div class="track" aria-hidden="true"><i class="ring" style="left:${c / top * 100}%"></i><i class="dot" style="left:${s / top * 100}%"></i></div><span><b>${pct(s, 1)}</b> <small>of ${pct(c, 1)}</small></span></div>`).join('')}</div>`.replaceAll('<small>of ', '<small>vs. ');
  };
  $$('button', pick).forEach((b, i) => b.addEventListener('click', () => draw(i)));
  draw(0);
}

const CHAINS = { relationship: 'Relationship with the shop', mood: 'Mood', channel: 'Channel', case: 'Case', dialogue: 'Dialogue', shopping: 'Kinds of products', 'life/work': 'Work', 'life/partnership': 'Partner', 'life/move': 'Moving', 'life/home': 'Home', 'life/fertility': 'Children', 'life/child': 'Children moving out', 'life/health': 'Health', 'life/pet': 'Pets' };
function chains(list) {
  const shown = ['relationship', 'mood', 'channel', 'case'].map((n) => list.find((c) => c.name === n)).filter((c) => c?.intended);
  const verdict = (c) => (c.passes ? '<span class="chip good">✓ agrees</span>' : c.departures_there < 1000 ? '<span class="chip open">– too few steps to tell</span>' : '<span class="chip bad">✕ off by too much</span>');
  const pick = $('#chain-pick');
  pick.innerHTML = shown.map((c, i) => `<button type="button" aria-pressed="false">${CHAINS[c.name]}</button>`).join('');
  const draw = (i) => {
    const c = shown[i], from = Object.keys(c.intended), to = [...new Set([...from, ...from.flatMap((f) => Object.keys(c.intended[f]))])].filter((s) => from.some((f) => (c.intended[f][s] ?? 0) + (c.estimated[f]?.[s] ?? 0) > 0));
    press($$('button', pick), $$('button', pick)[i]);
    const cell = (f, s) => { const want = c.intended[f][s] ?? 0, got = c.estimated[f]?.[s] ?? 0; if (want + got === 0) return '<td class="soft">·</td>';
      return `<td style="background:color-mix(in oklab, var(--brand) ${Math.round(got * 85)}%, var(--sunk));${got > 0.5 ? 'color:var(--brand-ink)' : ''}">${pct(got, got < 0.095 ? 1 : 0)}<small>${pct(want, want < 0.095 ? 1 : 0)}</small></td>`; };
    $('#matrix').innerHTML = `<div class="scroll"><table class="matrix"><caption class="sr">${CHAINS[c.name]}: counted share, then intended share</caption><thead><tr><td></td>${to.map((s) => `<th scope="col">${plain(s)}</th>`).join('')}</tr></thead><tbody>${from.map((f) => `<tr><th scope="row">${plain(f)}</th>${to.map((s) => cell(f, s)).join('')}</tr>`).join('')}</tbody></table></div>
      <p class="now">Over ${num(c.moves)} steps, the largest difference is ${(c.gap * 100).toFixed(1)} points, at “${c.where.replaceAll('_', ' ').replace(' -> ', '” to “')}”.</p>`;
  };
  $$('button', pick).forEach((b, i) => b.addEventListener('click', () => draw(i)));
  draw(0);
  const bad = list.filter((c) => !c.passes).length;
  $('#chain-list').innerHTML = `<p>${bad ? `${list.length - bad} of ${list.length} chains agree within 2 points. The fewer steps there are to count, the more chance alone moves the shares.` : `All ${list.length} chains agree within 2 points.`}</p><details><summary>All ${list.length} chains</summary><div class="scroll"><table><thead><tr><th>Chain</th><th>Steps</th><th>Largest difference</th><th></th></tr></thead><tbody>${list.map((c) => `<tr><td>${CHAINS[c.name] ?? plain(c.name)}</td><td>${num(c.moves)}</td><td>${(c.gap * 100).toFixed(1)} points</td><td>${verdict(c)}</td></tr>`).join('')}</tbody></table></div></details>`;
}

const start = (name, draw, where) => get(name).then((d) => { if (d === null && name !== 'benchmarks.json') throw 0; draw(d); }).catch((e) => { if (e) console.error(e); $(where).innerHTML = '<p class="note">These data could not be loaded.</p>'; });
start('index.json', people, '#person'); start('agents.json', agents, '#agent-list'); start('benchmarks.json', bands, '#bands'); start('population.json', census, '#census'); start('chains.json', chains, '#matrix');
