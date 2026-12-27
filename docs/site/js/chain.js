// A walk through the dialogue chain. The odds are the generator's own (data/dialogue.json, from gd2/shop/talk.py), and so are the phrases
// (data/source/bank). What is simplified is the agenda below, which decides what makes sense at each moment, and that there is one case only.
const NAMES = {
  'c.greet': 'says hello', 'c.state_problem': 'says what is wrong', 'c.give_detail': 'adds a detail', 'c.give_circumstance': 'mentions the cooktop',
  'c.send_photo': 'sends a photo', 'c.answer': 'answers', 'c.ack': 'says okay', 'c.ask_policy': 'asks about the rules', 'c.push_back': 'pushes back',
  'c.accept': 'accepts', 'c.decline': 'declines', 'c.thank': 'says thanks', 'c.vent': 'lets off steam', 'c.goodbye': 'says goodbye',
  'a.greet': 'says hello', 'a.empathise': 'shows sympathy', 'a.ask_detail': 'asks for details', 'a.ask_photo': 'asks for a photo', 'a.ask_order': 'asks for the order number',
  'a.explain_policy': 'explains the rules', 'a.offer_refund': 'offers a refund', 'a.offer_exchange': 'offers a new one', 'a.offer_credit': 'offers store credit',
  'a.advise': 'gives a tip', 'a.refuse': 'refuses', 'a.hold': 'asks to wait', 'a.escalate': 'fetches a supervisor', 'a.confirm': 'confirms', 'a.close': 'wraps up',
};
const MOODS = ['calm', 'confused', 'annoyed', 'angry', 'relieved'];
const SAY = {
  'c.greet': ['Hi! Hope your queue isn’t too bad today', 'Hi, I have a question about something I ordered', 'hello, can you help me with a recent order?'],
  'c.state_problem': ['it’s about a skillet. the coating is coming off in black flakes, into the eggs'],
  'c.give_detail': ['I still have all the packaging', 'my neighbor is power washing his driveway for the third time this month, I think he’s going through something', 'ordered it from my phone if that makes any difference'],
  'c.give_circumstance': ['we’ve got an induction cooktop, so any pan without a magnetic bottom is just a paperweight'],
  'c.ack': ['Okay, thanks for checking.', 'ok'], 'c.push_back': ['With respect, that doesn’t really solve my problem.'],
  'c.decline': ['Let me think about it and get back to you.'], 'c.thank': ['Appreciate you looking into it.', 'awesome, that was painless'],
  'c.goodbye': ['Have a good one.', 'ok that’s everything, you can close the chat', 'byeee'],
  'c.vent': ['They just don’t make things to last anymore.', 'It shouldn’t be this hard to send something back.'],
  'a.greet': ['Hi there, you’ve reached the right person. What can I do?'],
  'a.empathise': ['ugh that stinks, sorry', 'That’s on us to sort out, not you'], 'a.ask_photo': ['Any chance of a picture? Blurry’s fine, I just want to see it'],
  'a.ask_order': ['do you have the order number? :)'], 'a.explain_policy': ['If it’s defective, it doesn’t matter that you opened it or used it.', 'You get 30 days from delivery, and you don’t need a reason'],
  'a.offer_refund': ['I can refund this one for you if you’d like'], 'a.offer_exchange': ['I can send you a new one. Bad ones happen, the next should be fine.'],
  'a.offer_credit': ['If you’d rather keep it as it is, I can credit you something for the damage.'], 'a.advise': ['Little tip, the customer photos usually tell you more than ours do'],
  'a.hold': ['Give me a minute to look, I’m still here'], 'a.escalate': ['I’m going to bring my lead into this, one sec'], 'a.close': ['Anything else I can do before you go?', 'You’re all squared away. Bye now.'],
};
const QUESTIONS = [['Did the box look beat up when it came?', 'there was a dent in one corner, nothing dramatic'], ['What kind of stove do you have it on?', ''],
  ['Does it do it every time, or only sometimes?', 'I tried it again this morning, same thing']];
const DONE = { refund: ['Yes, please refund it to my card.', 'Done, your refund’s in the works :)'], exchange: ['An exchange works. Same address as before.', 'Okay, I’ve got the exchange in. I hope this is the one.'],
  credit: ['ok, that’s fair', 'got it. The credit’s on your account.'] };

const pick = (list) => list[Math.floor(Math.random() * list.length)];
const draw = (row) => { let r = Math.random() * Object.values(row).reduce((a, b) => a + b, 0); for (const [k, p] of Object.entries(row)) if ((r -= p) <= 0) return k; return Object.keys(row).pop(); };

/** What makes sense now, and how pressing it is. Everything missing here has odds of zero. */
function agenda(s) {
  const a = {}, n = (act) => s.count[act] ?? 0, asked = s.pending;
  if (!s.last) return { 'c.greet': 3, 'c.state_problem': 1 };
  if (!s.count['c.state_problem']) return n('a.greet') ? { 'c.state_problem': 1 } : { 'c.state_problem': 1, 'a.greet': 1 };
  if (s.closed) return n('c.goodbye') ? {} : { 'c.thank': n('c.thank') ? 0 : 1, 'c.goodbye': 1 };
  if (s.offer) return { 'c.accept': 1, 'c.decline': n('c.decline') ? 0 : 1, 'c.push_back': n('c.push_back') ? 0 : 1, 'c.ask_policy': n('c.ask_policy') ? 0 : 1 };
  if (asked === 'accepted') return { 'a.confirm': 8 };
  if (asked === 'policy') return { 'a.explain_policy': 5 };
  if (asked === 'photo') return { 'c.send_photo': 6, 'c.vent': s.annoyed ? 1 : 0 };
  if (asked === 'order' || asked === 'detail') return s.stove && asked === 'detail' ? { 'c.give_circumstance': 1 } : { 'c.answer': 1 };
  if (!s.settled) {
    a['c.give_detail'] = n('c.give_detail') < 3 ? 1 : 0; a['c.give_circumstance'] = n('c.give_circumstance') ? 0 : 1;
    a['c.send_photo'] = n('c.send_photo') ? 0 : 1; a['c.ask_policy'] = n('c.ask_policy') ? 0 : 1;
    const enough = n('c.give_detail') + n('c.answer') + n('c.send_photo') >= 2;
    a['a.ask_detail'] = !enough && n('a.ask_detail') < (n('c.give_circumstance') ? 2 : 3) ? 2.5 : 0; a['a.ask_photo'] = n('a.ask_photo') || n('c.send_photo') ? 0 : 1; a['a.ask_order'] = n('a.ask_order') ? 0 : 1;
    a['a.offer_refund'] = a['a.offer_exchange'] = enough ? 5 : 0; a['a.offer_credit'] = enough ? 2 : 0;
    delete a[s.turned];  // what was just turned down isn't offered again
    a['a.explain_policy'] = n('a.explain_policy') ? 0 : 1; a['a.hold'] = n('a.hold') ? 0 : 1; a['a.escalate'] = s.mood === 'angry' && !n('a.escalate') ? 1 : 0;
  } else { a['a.close'] = 6; a['c.thank'] = n('c.thank') ? 0 : 1; a['c.ask_policy'] = n('c.ask_policy') ? 0 : 0.5; a['a.advise'] = n('a.advise') ? 0 : 1; }
  a['a.empathise'] = n('a.empathise') < 2 ? 1 : 0; a['c.vent'] = s.annoyed && n('c.vent') < 2 ? 1 : 0; a['c.ack'] = s.last[0] === 'a' ? 1 : 0;
  return a;
}

function rowOf(chain, s) {
  if (!s.last) return { 'c.greet': 0.75, 'c.state_problem': 0.25 };
  const base = chain.moves[s.mood][s.last], row = {};
  for (const [act, push] of Object.entries(agenda(s))) if (push) row[act] = (base[act] ?? 0.004) * push;
  const sum = Object.values(row).reduce((x, y) => x + y, 0);
  for (const act in row) row[act] /= sum;
  return row;
}

const PHOTO = '<svg viewBox="0 0 160 110" role="img" aria-label="A skillet with black flakes on it"><rect width="160" height="110" fill="#cbb99b"/><path d="M104 62l48 30 6-9-47-32z" fill="#3b3440"/><circle cx="70" cy="52" r="44" fill="#3b3440"/><circle cx="70" cy="52" r="36" fill="#6b6470"/><path d="M48 40l9-4 4 8-8 5zM74 58l12 2-3 9-11-3zM84 32l7 5-6 5zM52 66l7 3-5 5z" fill="#c9c3cc"/><path d="M95 78l4 2-2 3zM108 90l5 1-3 4zM30 92l4-2 1 5z" fill="#2b2530"/></svg>';

export async function walk(root) {
  const chain = await fetch(root.dataset.chain).then((r) => r.json());
  const $ = (q) => root.querySelector(q);
  const box = $('.walk-talk'), odds = $('.walk-odds'), moods = $('.walk-moods'), next = $('.walk-next'), all = $('.walk-all'), again = $('.walk-again'), note = $('.walk-note');
  const tally = { runs: 0, told: 0 };
  let s, timer;

  const reset = () => { clearInterval(timer); s = { mood: draw({ calm: 45, confused: 20, annoyed: 27, angry: 8 }), count: {}, last: '', pending: null }; box.innerHTML = ''; next.disabled = all.disabled = false; all.textContent = 'Play to the end'; show(); };

  function words(act) {
    const seen = s.count[act] ?? 0;
    if (act === 'a.ask_detail') { if (seen === 1 && s.count['c.give_circumstance']) s.skip = 1; [s.q, s.a] = QUESTIONS[(seen + (s.skip ?? 0)) % 3]; s.stove = s.q.includes('stove'); return s.q; }
    if (act === 'c.answer') return s.pending === 'order' ? 'OK7QK2M4XB, copied straight from the email' : s.a;
    if (act === 'c.send_photo') return s.pending === 'photo' ? 'Here’s the photo you asked for.' : 'I took a picture, it’s attached.';
    if (act === 'c.ask_policy') return 'Can I still return it if I’ve opened the box?';
    if (act === 'c.accept') return DONE[s.offer][0];
    if (act === 'a.confirm') return DONE[s.deal][1];
    if (act === 'a.explain_policy') return SAY[act][s.pending === 'policy' ? 0 : 1];
    if (act === 'c.vent' && s.mood === 'angry') return 'You people have no trouble taking my money.';
    return act === 'c.give_detail' ? SAY[act][seen] : pick(SAY[act]);
  }

  function say(act) {
    const who = act[0] === 'c' ? 'customer' : 'agent', text = words(act), marked = act === 'c.give_circumstance';
    const p = Object.assign(document.createElement('div'), { className: `bubble rise ${who}` });
    p.innerHTML = `<span class="sr">${who}: </span>${marked ? `<mark>${text}</mark>` : text}${act === 'c.send_photo' ? PHOTO : ''}`;
    box.append(p); box.scrollTop = box.scrollHeight;
  }

  function step() {
    const act = draw(rowOf(chain, s));
    say(act);
    s.count[act] = (s.count[act] ?? 0) + 1;
    const before = s.pending;
    s.pending = { 'a.ask_photo': 'photo', 'a.ask_order': 'order', 'a.ask_detail': 'detail', 'c.ask_policy': 'policy', 'c.accept': 'accepted' }[act] ?? (act === 'c.vent' && before === 'photo' ? 'photo' : null);
    if (act.startsWith('a.offer_')) s.offer = act.slice(8);
    if (act === 'c.accept') { s.deal = s.offer; s.offer = null; }
    if (act === 'c.decline' || act === 'c.push_back' || act === 'c.ask_policy') { s.turned = act === 'c.ask_policy' || !s.offer ? s.turned : `a.offer_${s.offer}`; s.offer = null; }
    if (act === 'a.confirm') s.settled = true;
    if (act === 'a.close') s.closed = true;
    if (act[0] === 'a') s.mood = draw(chain.moods[chain.feel[act.slice(2)] ?? 'neutral'][s.mood]);
    s.annoyed = s.mood === 'annoyed' || s.mood === 'angry';
    s.last = act;
    if (act === 'c.goodbye') finish();
    show();
    return act !== 'c.goodbye';
  }

  function finish() {
    clearInterval(timer);
    next.disabled = all.disabled = true;
    tally.runs += 1; tally.told += s.count['c.give_circumstance'] ? 1 : 0;
    const n = tally.runs, k = tally.told;
    note.textContent = n === 1 ? (k ? 'In this conversation the cooktop came up. Start over and see if it does again.' : 'The cooktop never came up in this conversation, so the shop would not learn of it.')
      : `The cooktop came up in ${k} of the ${n} conversations you have made.${k < n ? ' From the others, the shop would not learn of it.' : ''}`;
  }

  function show() {
    const row = Object.entries(rowOf(chain, s)).sort((a, b) => b[1] - a[1]);
    $('.walk-state').innerHTML = s.last ? `${s.last[0] === 'c' ? 'The customer' : 'The agent'} ${NAMES[s.last]}` : 'Nobody has written yet';
    odds.innerHTML = Array.from({ length: 6 }, (_, i) => row[i]).map((x) => (x ? `<li class="${x[0][0] === 'c' ? 'customer' : 'agent'}"><span>${x[0][0] === 'c' ? 'Customer' : 'Agent'} ${NAMES[x[0]]}</span><i style="width:${Math.max(1, x[1] * 100)}%"></i><b>${x[1] < 0.01 ? '&lt;1' : Math.round(x[1] * 100)}%</b></li>` : '<li aria-hidden="true"><span>&nbsp;</span></li>')).join('');
    moods.innerHTML = MOODS.map((m) => `<li${m === s.mood ? ' aria-current="true"' : ''}>${m}</li>`).join('');
  }

  next.addEventListener('click', step);
  all.addEventListener('click', () => { if (timer) { clearInterval(timer); timer = null; all.textContent = 'Play to the end'; return; } all.textContent = 'Pause'; timer = setInterval(() => { if (!step()) { clearInterval(timer); timer = null; } }, 850); });
  again.addEventListener('click', () => { timer && clearInterval(timer); timer = null; reset(); });
  root.hidden = false;
  reset();
}
