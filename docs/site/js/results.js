// The results page. Without results.json it shows the questions and their marks, and nothing else.
import { QUESTIONS } from './questions.js';

const $ = (s, root = document) => root.querySelector(s);

const scale = ({ zones, ticks }) => `<div class="scale" aria-hidden="true">
  <div class="zones">${zones.map(([kind, label, width]) => `<i class="${kind}" style="width:${width}%">${label}</i>`).join('')}</div>
  <div class="ticks">${ticks.map(([at, label, side = '']) => `<span class="${side}" style="left:${at}%">${label}</span>`).join('')}</div></div>`;

$('#qs').innerHTML = QUESTIONS.map((q, i) => `<article class="card q" id="q${i + 1}">
  <div class="no"><span>Question ${i + 1}</span>${q.main ? '<span class="chip">main result</span>' : ''}</div>
  <h3>${q.title}</h3><p>${q.text}</p>${scale(q)}</article>`).join('');
