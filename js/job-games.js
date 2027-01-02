// One small game on each job page (careers/*.html), and all of them, dealt one at a time, on games.html. Questions and words come from tools/guest-pages/job_games.py.
// Nothing a visitor does here is sent, saved or counted. No game has a time limit.
(() => {
const box = document.getElementById('job-game');
if (!box) return;
const page = JSON.parse(document.getElementById('job-game-data').textContent);
let d = page.data;
const area = box.querySelector('.jg-area'), out = box.querySelector('.jg-out');
const $ = s => area.querySelector(s), all = s => [...area.querySelectorAll(s)];
const say = t => { out.textContent = t; };
const html = t => { area.innerHTML = t; };
const btn = (t, c = '', x = '') => `<button type="button" class="jg-b ${c}" ${x}>${t}</button>`;
const row = t => `<div class="jg-row">${t}</div>`;
const num = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
const rnd = n => Math.floor(Math.random() * n);
const mix = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const money = n => (n < 0 ? '\u2212$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US');
const off = b => b.setAttribute('aria-disabled', 'true'), isOff = b => b.getAttribute('aria-disabled') === 'true';
const again = f => { const b = document.createElement('button'); b.type = 'button'; b.className = 'jg-b f'; b.textContent = 'Play again'; const r = document.createElement('div'); r.className = 'jg-row'; r.append(b); area.append(r);
  if (document.activeElement === document.body) b.focus({ preventScroll: true }); // the button just pressed is gone
  b.onclick = () => { say(''); f(); const x = $('button,input,[tabindex]'); if (x) x.focus(); }; };
const range = (id, label, min, max, val, step = 1) => `<label class="jg-l" for="${id}">${label}</label><input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${val}">`;
// a shape in a drawing that works like a button
const hot = (n, f) => { n.addEventListener('click', f); n.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }); };

const G = {
// ----- shared kinds -----
spot() {
  const need = d.lines.filter(l => l[1]).length; let n = 0;
  html(`${d.before ? `<p class="jg-note">${d.before}</p>` : ''}<div class="${d.inline ? 'jg-words' : 'jg-list'}">${d.lines.map(l => btn(l[0])).join('')}</div>`);
  say(d.inline ? '' : `${need} to find.`);
  all('.jg-b').forEach((b, i) => b.onclick = () => {
    if (isOff(b)) return; const l = d.lines[i]; off(b);
    if (!l[1]) { b.classList.add('ok'); say(l[2] || d.good); return; }
    n++; b.classList.add(d.inline ? 'cut' : 'bad'); say(n === need ? `${d.inline ? '' : l[2] + ' '}${d.end}` : `${l[2]} ${need - n} to go.`);
    if (n === need) again(G.spot);
  });
},
sort() {
  const items = mix(d.items), open = items.every(x => x[1] === null); let i = 0, right = 0;
  html(`<p class="jg-card" aria-live="polite"></p>${row(d.bins.map(b => btn(b)).join(''))}`);
  const show = () => { $('.jg-card').textContent = items[i][0]; };
  all('.jg-b').forEach((b, k) => b.onclick = () => {
    if (i >= items.length) return; const [, a, why] = items[i], ok = a === k; right += ok;
    let t = open ? why : `${ok ? 'Yes.' : `No: ${d.bins[a] === 'Congress' ? d.bins[a] : d.bins[a].toLowerCase()}.`} ${why}`;
    if (++i < items.length) show(); else { $('.jg-card').textContent = open ? 'That\u2019s all of them.' : `${right} of ${items.length}`; all('.jg-b').forEach(off); t += ' ' + d.end; again(G.sort); }
    say(t);
  });
  show(); say(`${items.length} to go through.`);
},
order() {
  let list; do list = mix(d.items); while (list[0] === d.items[0]);
  let n = 0; html(`<div class="jg-list">${list.map(t => btn(t)).join('')}</div>`);
  all('.jg-b').forEach((b, i) => b.onclick = () => {
    if (isOff(b)) return;
    if (list[i] !== d.items[n]) { say('Someone else can\u2019t wait that long. Who\u2019s in the most danger?'); return; }
    n++; off(b); b.classList.add('ok'); b.innerHTML = `<b>${n}</b> ${list[i]}`; say(n === list.length ? d.end : 'Right. Who\u2019s next?');
    if (n === list.length) again(G.order);
  });
},
ask() {
  let left = d.most; const word = d.word || 'look', tests = mix(d.tests), gs = mix(d.guesses);
  html(`${row(tests.map(t => btn(t[0], 't')).join(''))}<ul class="jg-log" aria-live="polite"></ul><p class="jg-then">${d.then}</p><div class="jg-list">${gs.map(g => btn(g[0], 'g')).join('')}</div>`);
  say(`${num(left, word)} left.`);
  all('.t').forEach((b, i) => b.onclick = () => {
    if (isOff(b) || !left) return; left--; off(b); $('.jg-log').insertAdjacentHTML('beforeend', `<li><b>${tests[i][0]}:</b> ${tests[i][1]}</li>`);
    say(left ? `${num(left, word)} left.` : 'Time to decide.'); if (!left) all('.t').forEach(off);
  });
  all('.g').forEach((b, i) => b.onclick = () => {
    if (isOff(b)) return; if (left === d.most) { say(word === 'question' ? 'Ask first, then decide.' : 'Look first, then decide.'); return; }
    say(gs[i][2]); off(b); b.classList.add(gs[i][1] ? 'ok' : 'bad'); if (gs[i][1]) { all('.jg-b').forEach(off); again(G.ask); }
  });
},
keep() {
  const items = mix(d.items); let on = new Set;
  html(`<div class="jg-list">${items.map(t => btn(`${t[0]}${d.money ? ` <b>$${t[1]} million</b>` : ''}`, 'k', 'aria-pressed="false"')).join('')}</div>${row(btn(d.go || (d.money ? 'See the year' : 'Try it on a shift'), 'f go'))}`);
  const sum = () => [...on].reduce((a, i) => a + items[i][1], 0), tell = () => say(d.money ? `$${sum()} of $${d.cap} million spent.` : `${sum()} of ${d.cap} picked.`);
  all('.k').forEach((b, i) => b.onclick = () => {
    if (on.has(i)) on.delete(i); else { if (sum() + items[i][1] > d.cap) { say(d.money ? 'Not enough money left. Take something out first.' : 'That\u2019s too many. Drop one first.'); return; } on.add(i); }
    b.setAttribute('aria-pressed', on.has(i)); tell();
  });
  $('.go').onclick = () => {
    if (!on.size) { say('Pick something first.'); return; }
    const miss = d.items.find(t => t[2] && !on.has(items.indexOf(t))), extra = d.items.find(t => !t[2] && on.has(items.indexOf(t)));
    say(miss ? miss[3] + (extra ? ' ' + extra[3] : '') + ' Change it and try again.' : d.end);
  };
  tell();
},
slots() {
  const at = d.rows.map(() => -1);
  html(d.rows.map((r, i) => `<div class="jg-slot" role="group" aria-label="${r[0]}"><p><b>${r[0]}</b> ${r[1]}</p><div class="jg-row">${d.slots.map((s, k) => btn(s, 's', `data-r="${i}" data-k="${k}" aria-pressed="false" aria-label="${r[0]}, ${s}"`)).join('')}</div></div>`).join(''));
  all('.s').forEach(b => b.onclick = () => {
    const r = +b.dataset.r, k = +b.dataset.k, who = at.indexOf(k);
    if (at[r] === k) at[r] = -1;
    else if (!d.rows[r][2].includes(k)) { say(`That doesn\u2019t work for ${d.rows[r][0]}: ${d.rows[r][1][0].toLowerCase() + d.rows[r][1].slice(1)}.`); return; }
    else { if (who > -1) at[who] = -1; at[r] = k; }
    all('.s').forEach(x => x.setAttribute('aria-pressed', at[+x.dataset.r] === +x.dataset.k));
    say(at.includes(-1) ? (who > -1 && who !== r ? `${d.rows[who][0]} lost that spot. Find another.` : `${at.filter(x => x < 0).length} left to place.`) : d.end);
  });
},
pulse() {
  let t = [], quietFrom = d.quiet; const slow = d.ms > 2000;
  html(`<button type="button" class="jg-pad"><span>${d.label}</span></button>`);
  const pad = $('.jg-pad'); say(slow ? 'Squeeze to begin. Four squeezes in all.' : 'Tap to start. The light is your guide.');
  let lit = 0; const flash = () => { if (lit >= quietFrom) return; lit++; pad.classList.add('lit'); setTimeout(() => pad.classList.remove('lit'), 140); setTimeout(flash, d.ms); };
  pad.onclick = () => {
    const now = performance.now(); if (t.length && now - t[t.length - 1] > d.ms * 4) { t = []; lit = 0; }
    t.push(now); if (t.length === 1 && quietFrom) { lit = 0; flash(); }
    if (t.length < d.n) { say(slow ? `${t.length} of ${d.n}` : t.length < quietFrom ? 'With the light\u2026' : 'Now on your own.'); return; }
    const from = quietFrom ? quietFrom - 1 : 0, gap = (t[t.length - 1] - t[from]) / (t.length - 1 - from), p = Math.round((gap / d.ms - 1) * 100);
    say((slow ? `You averaged ${(gap / 1000).toFixed(1)} seconds. ` : '') + (Math.abs(p) <= (slow ? 10 : 3) ? 'Steady! ' : p < 0 ? `You sped up by ${-p}%. ` : `You slowed down by ${p}%. `) + d.end); t = []; lit = 99; setTimeout(() => { lit = 0; }, d.ms);
  };
},
// ----- health -----
nurse() {
  // three patients, three checks each: [name, heart, breaths, oxygen], why
  const P = mix([
    ['Ms. Park', [76, 86, 98], [14, 17, 20], [98, 96, 95], 1, 'Yes. Each number is still in the usual range, but all three are moving the wrong way, hour after hour.'],
    ['Mr. Cole', [96, 97, 96], [18, 18, 17], [96, 96, 96], 0, 'His numbers run high, but they haven\u2019t changed all afternoon. Someone else\u2019s have.'],
    ['Mr. Diaz', [72, 73, 72], [14, 14, 14], [98, 84, 98], 0, 'One odd number, then back to normal, and nothing else moved. The clip on his finger probably slipped. Check it, but someone needs you first.']]);
  const Q = [['You\u2019re in Ms. Park\u2019s room. What do you do first?', [['Ask how she feels and check her again', 1, 'Yes. She says she feels dizzy, and the numbers are real.'], ['Check again in an hour', 0, 'An hour is a long time when things are getting worse.'], ['Call the doctor right away', 0, 'Soon. The doctor will ask how she looks, so find out first.']]],
    ['Now you call the doctor. What do you say?', [['\u201cShe\u2019s dizzy, and her heart rate went from 76 to 98 in two hours.\u201d', 1, 'Yes. The doctor knows what changed and how fast, and is on the way. You noticed, you checked, and you spoke up.'], ['\u201cAll her numbers are in the normal range.\u201d', 0, 'True, but it hides the problem. What changed?'], ['\u201cI have a bad feeling about Ms. Park.\u201d', 0, 'That feeling matters. Add what you saw, so the doctor can act on it.']]]];
  html(`<p class="jg-note">Usual for a resting adult: heart rate 60 to 100, breaths 12 to 20 a minute, oxygen 95% or more.</p><div class="jg-list">${P.map(p => `<div class="jg-pt"><table class="jg-t"><caption>${p[0]}</caption><thead><tr><td></td><th scope="col">1:00</th><th scope="col">2:00</th><th scope="col">3:00</th></tr></thead><tbody>${['Heart rate', 'Breaths', 'Oxygen'].map((n, k) => `<tr><th scope="row">${n}</th>${p[k + 1].map(v => `<td>${v}${k === 2 ? '%' : ''}</td>`).join('')}</tr>`).join('')}</tbody></table>${btn(`See ${p[0]} first`, 'g')}<p class="jg-tip" role="status"></p></div>`).join('')}</div>`);
  const ask = k => { const [q, o] = Q[k], m = mix(o); html(`<p class="jg-then">${q}</p><div class="jg-list">${m.map(x => btn(x[0], 'g')).join('')}</div>`); wire(m, k); },
    wire = (m, k) => all('.g').forEach((b, i) => b.onclick = () => { if (isOff(b)) return; const r = m[i], ok = r[r.length - 2]; off(b); b.classList.add(ok ? 'ok' : 'bad'); if (k < 0) { all('.jg-tip').forEach(x => { x.textContent = ''; }); b.nextElementSibling.textContent = r[r.length - 1]; } else say(r[r.length - 1]); if (!ok) return; all('.g').forEach(off);
      if (k === 1) return again(G.nurse); (k < 0 ? b.parentNode : area).insertAdjacentHTML('beforeend', row(btn(k < 0 ? 'Go to her room' : 'Make the call', 'f'))); $('.f').onclick = () => { say(''); ask(k + 1); $('.g').focus(); }; });
  wire(P, -1); say('');
},
growth() {
  const base = [0, .5, 1], line = k => x => 88 - k * 24 - x * (24 + k * 6), kids = mix([['Small, but right on their own line. That\u2019s healthy.', 0, 0], ['Tall, and staying tall. That\u2019s healthy.', 2, 2], ['Yes. Dropping from line to line is worth a closer look, whatever the size.', 2, 0]]);
  html(`<div class="jg-three">${kids.map((k, i) => `<button type="button" class="jg-chart" aria-label="Child ${'ABC'[i]}: ${k[1] === k[2] ? `stays on the ${k[1] ? 'top' : 'bottom'} line` : 'starts on the top line and ends on the bottom line'}"><svg viewBox="0 0 100 100" aria-hidden="true">${base.map((_, l) => `<path d="M6 ${line(l)(0)}L94 ${line(l)(1)}"/>`).join('')}${[0, .25, .5, .75, 1].map(x => `<circle cx="${6 + x * 88}" cy="${line(k[1])(x) * (1 - x) + line(k[2])(x) * x}" r="4.5"/>`).join('')}</svg><span>Child ${'ABC'[i]}</span></button>`).join('')}</div>`);
  say('The lines show how most children grow.');
  all('.jg-chart').forEach((b, i) => b.onclick = () => { say(kids[i][0]); b.classList.add(kids[i][1] !== kids[i][2] ? 'ok' : 'seen'); });
},
xray() {
  // four fingers of three bones, a thumb of two, five in the palm
  const B = []; [[62, 74, 60, 42, 26, -8], [92, 66, 62, 46, 28, -2], [122, 70, 58, 42, 26, 4], [150, 84, 46, 32, 22, 11]].forEach(([x, top, a, b, c, r], f) => { let y = 152; [a, b, c].forEach((h, k) => { y -= h; B.push([x, y, 15 - k * 2, h - 5, r, `${['Pointer', 'Middle', 'Ring', 'Little'][f]} finger, bone ${k + 1}`, x, 152]); }); });
  [66, 92, 118, 143].forEach((x, i) => B.push([x, 156, 14, 62, 0, `Palm bone ${i + 1}`, x, 218])); B.push([34, 178, 15, 48, -38, 'Thumb, bone 1', 42, 226], [18, 138, 13, 36, -24, 'Thumb, bone 2', 24, 174]);
  const hit = rnd(B.length);
  html(`<svg class="jg-x" viewBox="-14 8 204 226" role="group" aria-label="X-ray of a hand">${B.map(([x, y, w, h, r, name, px, py], i) => `<g role="button" tabindex="0" aria-label="${name}${i === hit ? ', with a thin dark line across it' : ''}" transform="rotate(${r} ${px} ${py})"><rect x="${x - w / 2 - 4}" y="${y - 1}" width="${w + 8}" height="${h + 2}" fill="transparent"/><rect class="bn" x="${x - w / 2}" y="${y}" width="${w}" height="${h}" rx="${w / 2.4}"/>${i === hit ? `<path class="cr" d="M${x - w / 2} ${y + h * .4}l${w * .4} 4 ${w * .2} -5 ${w * .4} 5"/>` : ''}</g>`).join('')}</svg>`);
  say('Look closely. Breaks can be thin.'); let n = 0;
  all('g').forEach((g, i) => hot(g, () => { n++; if (i === hit) { g.classList.add('hit'); say(n === 1 ? 'First try! That thin line is a break.' : `There it is, on try ${n}. That thin line is a break.`); if (!$('.f')) again(G.xray); } else say('That one looks smooth all the way along.'); }));
},
alloc() {
  const U = [['Intensive care', 6, 2], ['Emergency room', 8, 4], ['Main ward', 20, 5]], n = [3, 3, 3]; let have = 9, step = 0; // 0 a normal day, 1 after the crash, 2 more nurses called, 3 done
  const sum = () => n.reduce((a, x) => a + x, 0), ok = () => U.every((u, k) => n[k] * u[2] >= u[1]), free = () => sum() < have ? `${num(have - sum(), 'nurse')} free.` : 'Every nurse is placed.';
  const draw = () => { html(`${U.map((u, i) => { const gap = u[1] - n[i] * u[2]; return `<div class="jg-slot"><p><b>${u[0]}</b> ${u[1]} patients. One nurse can care for ${u[2]}.</p><div class="jg-row">${btn('\u2212', 'q', `data-i="${i}" data-s="-1" aria-label="One nurse fewer in ${u[0]}"`)}<b class="jg-n">${num(n[i], 'nurse')}</b>${btn('+', 'q', `data-i="${i}" data-s="1" aria-label="One more nurse in ${u[0]}"`)}<span>${gap > 0 ? `${num(gap, 'patient')} without a nurse` : 'Covered'}</span></div></div>`; }).join('')}${step === 1 ? row(btn('Call in two more nurses', 'f call')) : ''}`);
    if (step === 3) { all('.q').forEach(off); again(G.alloc); return; }
    if ($('.call')) $('.call').onclick = () => { step = 2; have = 11; draw(); $('.q').focus(); say('Two more are here. Where do they go?'); };
    all('.q').forEach(b => b.onclick = () => { const i = +b.dataset.i, s = +b.dataset.s, stay = () => $(`[data-i="${i}"][data-s="${s}"]`).focus(); if (s > 0 && sum() === have) { say('No spare nurses. Take one from another unit first.'); return; } if (n[i] + s < 0) return; n[i] += s;
      if (ok() && !step) { step = 1; U[1][1] = 16; draw(); stay(); say('All covered! Then a bus crashes, and eight more people reach the emergency room. Can you move people, or do you need help?'); return; }
      if (ok() && step === 2) { step = 3; draw(); say('Everyone is covered again. You moved the people you had, saw it wasn\u2019t enough, and called for help.'); return; }
      draw(); stay(); say(step === 1 && U[1][1] <= n[1] * U[1][2] ? 'The emergency room is covered, but now another unit is short. Nine nurses can\u2019t do it.' : free()); }); };
  draw(); say('Three nurses each isn\u2019t working. One unit is short.');
},
luck() {
  html(`${range('jg1', 'People in each group: <b id="jgv"></b>', 0, 4, 0)}<div class="jg-bars" aria-hidden="true"><div><i></i><span>Pill</span></div><div><i></i><span>Sugar pill</span></div></div>${row(btn('Run the study', 'f'))}`);
  const N = [10, 30, 100, 1000, 10000], r = $('#jg1'), f = () => { $('#jgv').textContent = N[r.value].toLocaleString('en-US'); }; let runs = 0, big = 0;
  r.oninput = f; f(); $('.f').onclick = () => { const n = N[r.value], go = () => { let k = 0; for (let i = 0; i < n; i++) k += Math.random() < .5; return Math.round(k / n * 100); }, a = go(), b = go(), g = Math.abs(a - b); runs++; big = Math.max(big, g); all('.jg-bars i').forEach((x, i) => { x.style.height = [a, b][i] + '%'; });
    say(`Better after the pill: ${a}%. After sugar: ${b}%. ` + (g >= 10 ? 'Looks like a big deal! It\u2019s only luck.' : n >= 1000 ? 'With this many people, luck evens out.' : runs > 2 ? `Biggest gap so far: ${big} points. Try more people.` : 'Run it again.')); };
},
beats() {
  const H = mix([.62, .7, .78, .84, .9, .74, .66, .95]), Z = mix([.3, .42, .5, .36, .47, .28, .52, .4]), P = H.flatMap((h, i) => [h, Z[i]]), Y = v => 104 - v * 94;
  html(`<svg class="jg-w" viewBox="0 0 330 110" aria-hidden="true"><path d="M0 104${P.map((h, i) => { const x = 10 + i * 20; return `L${x} 104L${x + 5} ${Y(h)}L${x + 10} 104`; }).join('')}L330 104"/><line x1="0" x2="330"/></svg>${range('jg1', 'Move the line', 10, 100, 20)}`);
  const r = $('#jg1'), f = () => { const t = r.value / 100, n = P.filter(h => h > t).length; $('line').setAttribute('y1', Y(t)); $('line').setAttribute('y2', Y(t)); say(`${n} counted. ` + (n === 8 ? 'Eight! Now it ignores your arm moving but catches every beat.' : n > 8 ? 'Too many. Some of those are just your arm moving.' : 'You\u2019re missing real beats.')); };
  r.oninput = f; f();
},
// ----- law -----
lean() {
  const E = ['Muddy paw prints lead to Sam\u2019s gate.', 'Sam\u2019s dog was at the vet all that day. Here\u2019s the bill.', 'Look again: the bill is from the day before the garden was wrecked.', 'A neighbor\u2019s camera shows a fox, digging.']; let i = 0, last = null, flips = 0;
  html(`<ol class="jg-log" aria-live="polite"><li>${E[0]}</li></ol>${row(btn('The dog did it') + btn('Not the dog'))}`); say('What do you think so far?');
  all('.jg-b').forEach((b, k) => b.onclick = () => { if (i > 3) return; if (last !== null && last !== k) flips++; last = k; all('.jg-b').forEach(x => x.setAttribute('aria-pressed', x === b)); i++;
    if (i < 4) { $('.jg-log').insertAdjacentHTML('beforeend', `<li>${E[i]}</li>`); say('Wait, there\u2019s more. What now?'); } else { say(`${k ? 'Case closed. The dog goes free.' : 'With a fox on camera?'} You changed your mind ${flips === 1 ? 'once' : flips === 2 ? 'twice' : flips + ' times'}. That\u2019s why judges hear everything first.`); all('.jg-b').forEach(off); again(G.lean); } });
},
trade() {
  const R = [['No phones in class', [-5, 25, 0]], ['No phones at lunch', [-25, 15, 0]], ['Phones locked in pouches', [-10, 20, -20]], ['A desk phone for emergencies', [5, 0, 15]], ['Exceptions for medical needs', [5, 0, 10]]], S = [80, 30, 60], on = new Set;
  html(`<div class="jg-list">${R.map(r => btn(r[0], '', 'aria-pressed="false"')).join('')}</div><div class="jg-meters">${['Students', 'Teachers', 'Families'].map(x => `<div><span>${x}</span><i><u></u></i><b></b></div>`).join('')}</div>`);
  const f = () => { const v = S.map((s, k) => [...on].reduce((a, i) => a + R[i][1][k], s)); all('.jg-meters u').forEach((u, i) => { u.style.width = v[i] + '%'; }); all('.jg-meters b').forEach((b, i) => { b.textContent = v[i]; }); say(v.every(x => x >= 65) ? 'Everyone can live with it. Nobody got everything, and that\u2019s normal.' : `${['Students', 'Teachers', 'Families'][v.indexOf(Math.min(...v))]} are the least happy. (We made these numbers up.)`); };
  all('.jg-b').forEach((b, i) => b.onclick = () => { on.has(i) ? on.delete(i) : on.add(i); b.setAttribute('aria-pressed', on.has(i)); f(); }); f();
},
// ----- money, people and learning -----
offers() {
  const O = mix([[6, 10, 3], [14, 35, 16], [9, 12, 4], [5, 20, 9], [18, 25, 12], [7, 9, 2]]); let i = 0, t = 0, m = 0; const net = o => o[0] - o[2] * .3;
  let best = 0; for (let b = 0; b < 64; b++) { let T = 0, M = 0; O.forEach((o, k) => { if (b >> k & 1) { T += o[1]; M += net(o); } }); if (T <= 60) best = Math.max(best, M); }
  html(`<p class="jg-card" aria-live="polite"></p>${row(btn('Take it', 'f') + btn('Skip'))}`);
  const show = () => { const o = O[i]; $('.jg-card').textContent = `$${o[0]} fare, ${o[1]} minutes, ${o[2]} miles`; }, st = x => say(`${x}${60 - t} minutes left. You\u2019ve kept $${m.toFixed(2)}.`);
  const next = x => { i++; if (i === O.length) { $('.jg-card').textContent = `You kept $${m.toFixed(2)}`; say(`The best anyone could do with these rides was $${best.toFixed(2)}. You can\u2019t see the next offer, so skipping is a gamble.`); all('.jg-b').forEach(off); again(G.offers); } else { show(); st(x); } }, [a, b] = all('.jg-b');
  a.onclick = () => { if (isOff(a)) return; const o = O[i]; if (t + o[1] > 60) { say(`That ride takes ${o[1]} minutes and you have ${60 - t}. Skip it.`); return; } t += o[1]; m += net(o); next(`Gas and wear cost $${(o[2] * .3).toFixed(2)}. `); }; b.onclick = () => { if (!isOff(b)) next(''); }; show(); st('');
},
loan() {
  html(`${range('jg1', 'Pay it back over <b id="jgv"></b>', 2, 7, 7)}<p class="jg-big"></p>`);
  const r = $('#jg1'), f = () => { const n = r.value * 12, i = .08 / 12, p = 12000 * i / (1 - (1 + i) ** -n), x = p * n - 12000; $('#jgv').textContent = `${r.value} years`; $('.jg-big').textContent = `${money(p)} a month`; say(`Interest: ${money(x)} in all. ` + (p > 300 ? 'More than they can pay each month.' : +r.value > 4 ? 'They can pay it, but it costs more in the end. Can you do better?' : 'That\u2019s it. They can afford it, and they pay the least interest. (At 8% a year.)')); }; r.oninput = f; f();
},
mind() {
  const Q = [['\u00bd + \u2153 = \u2156', 'Next: \u00bc + \u00bc', [['\u00bd', 'That\u2019s correct, but this student wouldn\u2019t write it yet.'], ['2/8', 'Yes! They add the tops, then add the bottoms. Now you know what to teach.', 1], ['2/4', 'That\u2019s right too, just not simplified. What mistake were they making?']]], ['3.14 is bigger than 3.9', 'Next: which is bigger, 0.5 or 0.25?', [['0.5', 'Correct, so not this student. Look at how they compared the numbers.'], ['0.25', 'Yes! They think 25 beats 5, the way 14 beat 9. You read their mind.', 1], ['They\u2019re equal', 'What did they see in 3.14 that made it look big?']]]]; let k = 0;
  const show = () => { const q = Q[k]; html(`<p class="jg-paper">${q[0]}</p><p class="jg-then">${q[1]}</p>${row(mix(q[2]).map(o => btn(o[0], 'g')).join(''))}`); all('.g').forEach(b => b.onclick = () => { if (isOff(b)) return; const o = q[2].find(x => x[0] === b.textContent); say(o[1]); off(b); b.classList.add(o[2] ? 'ok' : 'bad'); if (o[2]) { all('.g').forEach(off); if (k === 0) { area.insertAdjacentHTML('beforeend', row(btn('Next student', 'f'))); $('.f').onclick = () => { k = 1; say(''); show(); $('.g').focus(); }; } else again(G.mind); } }); }; show();
},
split() {
  let min = 1 + rnd(4), me = 0, n = 0; html(`${range('jg1', 'You give them <b id="jgv"></b>', 0, 10, 5)}${row(btn('Make the offer', 'f'))}`);
  const r = $('#jg1'), f = () => { $('#jgv').textContent = `$${r.value}, and keep $${10 - r.value}`; }; r.oninput = f; f(); say('Each stranger is different. Some say no to a bad deal.');
  $('.f').onclick = () => { const g = +r.value, yes = g >= min; n++; if (yes) me += 10 - g; say(`${yes ? `Deal! You keep $${10 - g}.` : 'They said no. You both get nothing.'} ${n > 2 ? `You\u2019ve made $${me} from ${n} strangers. In real studies, about half of people turn down less than $3.` : 'A new stranger sits down.'}`); min = 1 + rnd(4); };
},
notice() {
  const dogs = 2 + rnd(2), um = ['red', 'yellow', 'blue'][rnd(3)], C = ['', ['3:00', '6:00', '9:00'][rnd(3)]];
  const things = mix([...['A dog under a table', 'A dog tied up outside', 'A dog on someone\u2019s lap'].slice(0, dogs), `The wall clock says ${C[1]}`, `A ${um} umbrella by the door`, 'A woman on a laptop', 'An older man, alone', 'A full cup of coffee, gone cold', 'A sign: cash only', 'A baby, asleep']);
  html(`<ul class="jg-scene" style="list-style:none;font-size:16px;line-height:1.35;color:#0a1140">${things.map(t => `<li>${t}</li>`).join('')}</ul>${row(btn('I\u2019ve seen enough', 'f'))}`); say('');
  const Q = [['How many dogs?', ['1', '2', '3', '4'], '' + dogs], ['What time was it?', ['3:00', '6:00', '9:00'], C[1]], ['What color was the umbrella?', ['red', 'yellow', 'blue'], um]]; let k = 0, ok = 0;
  const ask = () => { html(`<p class="jg-card">${Q[k][0]}</p>${row(Q[k][1].map(o => btn(o)).join(''))}`); all('.jg-b').forEach(b => b.onclick = () => { const y = b.textContent === Q[k][2]; ok += y; const m = y ? 'Yes.' : `It was ${Q[k][2]}.`; k++; if (k < 3) { say(m); ask(); $('.jg-b').focus(); } else { html(`<p class="jg-card">${ok} of 3</p>`); say(`${m} Memory slips fast. That\u2019s why ethnographers write everything down.`); again(G.notice); } }); };
  $('.f').onclick = () => { ask(); $('.jg-b').focus(); };
},
line() {
  const S = [['Slice bread', 30], ['Fill', 12], ['Wrap', 25], ['Pay', 20]], h = [0, 0, 0, 0]; let best = 12;
  const draw = () => { const v = S.map((s, i) => s[1] * (1 + h[i])), m = Math.min(...v), sum = h.reduce((a, b) => a + b, 0); best = Math.max(best, m);
    html(`<div class="jg-meters l">${S.map((s, i) => `<div><span>${s[0]}</span><i><u style="width:${v[i] / 60 * 100}%" class="${v[i] === m ? 'low' : ''}"></u></i><b>${v[i]} an hour</b>${btn(h[i] ? `${h[i]} helping` : '+ helper', 'q', `aria-label="${h[i] ? 'Take back a helper from' : 'Add a helper to'} ${s[0]}"`)}</div>`).join('')}</div><p class="jg-big">${m} sandwiches an hour</p>`);
    all('.q').forEach((b, i) => b.onclick = () => { if (h[i]) h[i]--; else if (sum < 2) h[i]++; else { say('Both helpers are busy. Take one back first.'); return; } draw(); all('.q')[i].focus(); });
    say(m === 24 ? 'You doubled it! Fix the slowest step, then find the new slowest one.' : sum === 0 ? 'A line only moves as fast as its slowest step.' : m === 12 ? 'No change. Was that the slowest step?' : 'Better! Something new is the slowest now.'); }; draw();
},
// ----- science and technology -----
late() {
  const T = [['Write script', 0, 2], ['Build set', 2, 3], ['Rehearse', 2, 5], ['Sew costumes', 2, 4], ['Show week', 7, 1]], add = [0, 0, 0, 0, 0];
  const draw = m => { const a = 2 + add[0], ends = [3 + add[1], 5 + add[2], 4 + add[3]], s = a + Math.max(...ends), st = [0, a, a, a, s], len = [2 + add[0], ...ends, 1];
    html(`<div class="jg-gantt">${T.map((t, i) => `<div>${i < 4 ? btn(t[0], 'q', `aria-pressed="${!!add[i]}"`) : `<b>${t[0]}</b>`}<i><u class="${add[i] ? 'low' : ''}" style="left:${st[i] / 11 * 100}%;width:${len[i] / 11 * 100}%"></u></i></div>`).join('')}</div><p class="jg-big">Show opens in week ${s + 1}</p>`);
    all('.q').forEach((b, i) => b.onclick = () => { const was = s; add[i] = add[i] ? 0 : 1; draw([i, was]); all('.q')[i].focus(); });
    if (m) { const [i, was] = m; say(s > was ? `${T[i][0]} pushed the whole show back.` : s < was ? 'Back on time.' : add[i] ? `${T[i][0]} ran late, and the show didn\u2019t move. It had time to spare.` : 'No change.'); } else say('The set and costumes can happen during rehearsals.'); }; draw();
},
route() {
  const N = [['Home', 22, 62], ['Park', 88, 22], ['Bank', 92, 102], ['Mall', 172, 20], ['Lake', 178, 98], ['School', 250, 58]], E = [[0, 1, 2], [0, 2, 4], [1, 2, 4], [1, 3, 6], [2, 3, 5], [2, 4, 3], [3, 4, 1], [3, 5, 5], [4, 5, 3]];
  const len = (a, b) => (E.find(x => (x[0] === a && x[1] === b) || (x[0] === b && x[1] === a)) || [])[2], ways = []; (function go(p, t) { const a = p[p.length - 1]; if (a === 5) { ways.push(t); return; } N.forEach((_, b) => { const l = len(a, b); if (l && !p.includes(b)) go([...p, b], t + l); }); })([0], 0);
  const best = Math.min(...ways); let path = [0], t = 0, tries = 0;
  html(`<svg class="jg-map" viewBox="0 0 272 124" role="group" aria-label="Map with six stops">${E.map(([a, b]) => `<path d="M${N[a][1]} ${N[a][2]}L${N[b][1]} ${N[b][2]}"/>`).join('')}<path class="go"/>${E.map(([a, b, l]) => { const x = (N[a][1] + N[b][1]) / 2, y = (N[a][2] + N[b][2]) / 2; return `<rect x="${x - 8}" y="${y - 8}" width="16" height="16" rx="3"/><text x="${x}" y="${y + 4}">${l}</text>`; }).join('')}${N.map((n, i) => `<g role="button" tabindex="0" data-i="${i}"><circle cx="${n[1]}" cy="${n[2]}" r="17"/><text x="${n[1]}" y="${n[2] + 3.5}">${n[0]}</text></g>`).join('')}</svg>${row(btn('Start over', 'r'))}`);
  const g = all('.jg-map g'), draw = () => { const a = path[path.length - 1]; $('.go').setAttribute('d', 'M' + path.map(i => `${N[i][1]} ${N[i][2]}`).join('L')); g.forEach((x, i) => { const l = len(a, i), ok = a !== 5 && l && !path.includes(i); x.classList.toggle('on', path.includes(i)); x.classList.toggle('nx', !!ok); x.setAttribute('aria-disabled', !ok); x.setAttribute('aria-label', path.includes(i) ? `${N[i][0]}, ${i === a ? 'you are here' : 'visited'}` : ok ? `${N[i][0]}, ${num(l, 'minute')} away` : `${N[i][0]}, not next to you`); }); };
  const reset = () => { path = [0]; t = 0; draw(); say('You\u2019re at home.'); };
  g.forEach((x, i) => hot(x, () => { const a = path[path.length - 1]; if (a === 5) { say('You\u2019re at school. Start over to try another way.'); return; } if (i === a) return; if (path.includes(i)) { say('You\u2019ve been there. Pick a new stop, or start over.'); return; } const l = len(a, i); if (!l) { say(`No road goes straight from ${N[a][0]} to ${N[i][0]}.`); return; } path.push(i); t += l; draw();
    if (i !== 5) { say(`${N[i][0]}. ${num(t, 'minute')} so far.`); return; } tries++;
    say(t === best ? `${t} minutes, the fastest there is. ${tries > 1 ? '' : 'But how could you be sure? '}This little map has ${ways.length} ways to go, and the shortest first step isn\u2019t on the best one.` : `${t} minutes. It can be done in less. Did you take the shortest road each time? Try starting another way.`); }));
  $('.r').onclick = reset; reset();
},
led() {
  html(`<div class="jg-led" aria-hidden="true"></div>${range('jg1', 'Resistor: <b id="jgv"></b>', 100, 2400, 2400, 50)}`); const r = $('#jg1'); let dead = 0;
  const f = () => { const v = +r.value, i = 7000 / v; $('#jgv').textContent = `${v.toLocaleString('en-US')} ohms`; if (i > 30) dead = 1; const l = $('.jg-led'); l.style.opacity = dead ? .25 : Math.min(1, .15 + i / 20); l.classList.toggle('on', !dead && i >= 10); l.classList.toggle('pop', !!dead);
    say(dead ? (v > 1000 ? 'Fresh LED in. Try again, gently.' : 'Pop! Too much current. Slide all the way right for a new one.') : i < 5 ? 'Barely a glow. The resistor is holding back too much.' : i < 10 ? 'Getting there.' : i <= 20 ? 'Bright and safe. That\u2019s a circuit you could sell.' : 'Very bright, and getting hot\u2026'); if (dead && v > 1000) dead = 0; }; r.oninput = f; f();
},
tank() {
  html(`<div class="jg-tank" aria-hidden="true"><i></i></div>${range('jg1', 'Tank size: <b id="jgv"></b>', 1, 10, 1)}${row(btn('Add cooling pipes', 'c', 'aria-pressed="false"'))}`); const r = $('#jg1'), c = $('.c'); let pipes = 0;
  const f = () => { const n = +r.value, t = 25 + n * (pipes ? 7 : 14), x = $('.jg-tank i'); $('#jgv').textContent = n === 1 ? 'one jar' : `${n} times as wide`; x.style.width = x.style.height = n * 10 + '%'; x.classList.toggle('hot', t > 95); say(`${n === 1 ? 'One jar' : (n ** 3).toLocaleString('en-US') + ' jars\u2019 worth'}, at ${t}\u00b0C. ` + (t > 95 ? 'Too hot! It makes heat faster than the walls can lose it.' : n === 10 ? 'A thousand times bigger, and still safe. That\u2019s the job.' : n === 1 ? 'Easy. Now go bigger.' : 'Safe so far.')); };
  r.oninput = f; c.onclick = () => { pipes = !pipes; c.setAttribute('aria-pressed', pipes); f(); }; f();
},
bump() {
  const n = Array(10).fill(0), hit = 1 + rnd(8); let runs = 0; html(`<div class="jg-hist">${n.map((_, i) => `<button type="button" aria-label="Bar ${i + 1}"><i></i></button>`).join('')}</div>${row(btn('Collect data', 'f'))}`); const B = all('.jg-hist button');
  $('.f').onclick = () => { runs++; for (let i = 0; i < 10; i++) for (let k = 0; k < 400; k++) n[i] += Math.random() < (i === hit ? .135 : .1); const m = Math.max(...n); B.forEach((b, i) => { b.firstChild.style.height = n[i] / m * 100 + '%'; b.setAttribute('aria-label', `Bar ${i + 1}: ${n[i]}`); }); say(runs === 1 ? 'Bumpy. Is one of those real, or is it luck?' : runs < 4 ? 'More data. Does one keep standing out?' : 'Random bumps fade. A real one stays.'); };
  B.forEach((b, i) => b.onclick = () => { if (!runs) { say('Collect some data first.'); return; } if (i === hit) { b.classList.add('ok'); say(runs < 3 ? 'You found it! Risky, though. With that little data, physicists wouldn\u2019t believe you yet.' : 'You found it! Physicists wait for lots of data before they say that.'); if (all('.f').length < 2) again(G.bump); } else say('That one was just luck. Collect more data.'); });
},
blink() {
  const P = []; while (P.length < 22) { const x = 8 + rnd(184), y = 8 + rnd(104); if (P.every(p => Math.hypot(p[0] - x, p[1] - y) > 17)) P.push([x, y, 1.6 + Math.random() * 2]); }
  const m = rnd(22), D = [P[m][0] + (P[m][0] > 100 ? -9 : 9), P[m][1] + (P[m][1] > 60 ? -5 : 5)]; let night = 0, seen = 0;
  html(`<svg class="jg-sky" viewBox="0 0 200 120" role="group" aria-label="Photo of the night sky">${P.map((p, i) => `<g role="button" tabindex="0" aria-label="Dot ${i + 1}"><circle r="8" fill="transparent"/><circle class="s" r="${p[2]}"/></g>`).join('')}</svg>${row(btn('Flip to night 2', 'f'))}`);
  const S = all('.jg-sky g'), put = () => S.forEach((g, i) => { const p = i === m && night ? D : P[i]; g.setAttribute('transform', `translate(${p[0]} ${p[1]})`); g.setAttribute('aria-label', `Dot ${i + 1}, ${Math.round(p[0])} across, ${Math.round(p[1])} down`); });
  $('.f').onclick = () => { night = 1 - night; seen++; put(); $('.f').textContent = `Flip to night ${night ? 1 : 2}`; say(`Night ${night + 1}. Keep flipping.`); };
  S.forEach((g, i) => hot(g, () => { if (!seen) { say('Flip between the photos first.'); return; } if (i === m) { g.classList.add('hit'); say('Found it! In 1930, Clyde Tombaugh found Pluto by flipping between two photos like this.'); if (all('.f').length < 2) again(G.blink); } else say('That one stayed put. Stars do.'); })); put(); say('Stars stay put. Planets move.');
},
// ----- trades -----
probe() {
  const cut = rnd(8), known = { 0: 1, 8: 0 }; let n = 0; // the break is between point `cut` and the next one
  html(`<div class="jg-wire"><b>Power</b>${[1, 2, 3, 4, 5, 6, 7].map(i => btn(i, 'p', `aria-label="Test point ${i}"`)).join('')}<b>Lamp</b></div>`); say('Tap a point to see if power gets there.');
  all('.p').forEach((b, k) => b.onclick = () => { if (isOff(b)) return; const i = k + 1, live = i <= cut; known[i] = live; n++; off(b); b.classList.add(live ? 'ok' : 'bad'); const l = Math.max(...Object.keys(known).filter(x => known[x]).map(Number)), h = Math.min(...Object.keys(known).filter(x => !known[x]).map(Number));
    if (h - l === 1) { say(`Found it in ${n} test${n > 1 ? 's' : ''}! The break is between ${l || 'the power'} and ${h === 8 ? 'the lamp' : h}. ${n <= 3 ? 'Nice work.' : 'Start in the middle and you never need more than three.'}`); all('.p').forEach(off); again(G.probe); } else say(live ? `Point ${i} has power. The break is farther along.` : `Point ${i} is dead. The break is before it.`); });
},
drain() {
  const J = [[12, 'Job 1: a sink. The pipe is 12 feet long.'], [20, 'Job 2: a shower. The pipe is 20 feet long.'], [16, 'Job 3: a washing machine. The pipe is 16 feet long.']]; let k = 0;
  const show = () => { const [ft, t] = J[k], need = ft / 4;
    html(`<p class="jg-then">${t}</p><svg class="jg-drain" viewBox="0 0 300 92" aria-hidden="true"><path class="fl" d="M0 8H300"/><path class="bm" d="M0 86H300"/><path class="pp"/><path class="wa"/></svg>${range('jg1', 'The far end is lower by <b id="jgv"></b>', 0, 8, 0, .5)}${row(btn('Run the water', 'f'))}`); say('');
    const r = $('#jg1'), b = $('.f'), f = () => { const y = 26 + r.value * 6.5; $('#jgv').textContent = `${r.value} ${+r.value === 1 ? 'inch' : 'inches'}`; $('.pp').setAttribute('d', `M14 26L286 ${y}`); $('.wa').setAttribute('d', ''); };
    r.oninput = f; f(); b.onclick = () => { if (isOff(b)) return; const v = +r.value, y = 26 + v * 6.5, ok = Math.abs(v - need) < .1; $('.wa').setAttribute('d', v < need ? `M14 27L${40 + v / need * 180} ${27 + (26 + v / need * 180) / 272 * (y - 26)}` : `M14 27L286 ${y + 1}`);
      if (!ok) { say(v < need ? `${v ? 'Too flat. The water crawls and leaves gunk behind.' : 'Level. The water just sits there.'} A quarter inch for each of ${ft} feet is how much?` : 'It drains, but it\u2019s steeper than it needs to be. Water can run ahead and leave solids behind, and the pipe takes up space under the floor.'); return; }
      off(b); off(r); r.disabled = true; say(`It all washes away. ${ft} feet, a quarter inch for each: ${need} inches.${k === 2 ? ' That\u2019s three drains, done right.' : ''}`);
      if (k === 2) { k = 0; again(G.drain); return; } area.insertAdjacentHTML('beforeend', row(btn('Next job', 'nx'))); $('.nx').focus({ preventScroll: true }); $('.nx').onclick = () => { k++; show(); $('#jg1').focus(); }; }; };
  show();
},
lathe() {
  let mm = 11.6 + rnd(200) / 100, cuts = 0, end = 0; const worn = 1.04 + rnd(5) / 100;
  html(`<p class="jg-big">${mm.toFixed(2)} mm</p>${row([1, .5, .1, .05].map(c => btn(`Cut ${c}`, 'c', `data-c="${c}" aria-label="Cut ${c} millimeters"`)).join('') + btn('Measure', 'f'))}`); const M = $('.jg-big'); say('Anything from 9.95 to 10.05 passes.');
  all('.c').forEach(b => b.onclick = () => { if (end) return; mm -= b.dataset.c * worn; cuts++; M.textContent = '? mm'; say('Cut. Measure before you trust it.'); });
  $('.f').onclick = () => { if (end) return; M.textContent = `${mm.toFixed(2)} mm`; if (mm < 9.95) { end = 1; say('Too small. It\u2019s scrap. This tool cuts a little deeper than it says, so measure often.'); } else if (mm <= 10.05) { end = 1; say(`Perfect, in ${cuts} cuts. 0.05 mm is thinner than a sheet of paper.`); } else say(`${(mm - 10).toFixed(2)} mm to go.`); if (end) { all('.jg-b').forEach(off); again(G.lathe); } };
},
farm() {
  const C = [['Corn', [9, 6, -5]], ['Sorghum', [2, 4, 6]], ['Hay', [3, 3, 3]]], W = ['a wet year', 'a normal year', 'a dry year'], n = [10, 0, 0];
  const draw = () => { html(`${C.map((c, i) => `<div class="jg-slot"><p><b>${c[0]}</b> ${['Loves rain, hates drought', 'Handles dry years', 'Steady, never exciting'][i]}</p><div class="jg-row">${btn('\u2212', 'q', `data-i="${i}" data-s="-1" aria-label="One field less of ${c[0]}"`)}<b class="jg-n">${num(n[i], 'field')}</b>${btn('+', 'q', `data-i="${i}" data-s="1" aria-label="One more field of ${c[0]}"`)}</div></div>`).join('')}${row(btn('Grow one year', 'f y') + btn('Grow ten years', 'f t'))}`);
    all('.q').forEach(b => b.onclick = () => { const i = +b.dataset.i, s = +b.dataset.s; if (s > 0 && n.reduce((a, x) => a + x, 0) === 10) { say('All 10 fields are planted. Take one away first.'); return; } if (n[i] + s < 0) return; n[i] += s; draw(); $(`[data-i="${i}"][data-s="${s}"]`).focus(); say(`${num(10 - n.reduce((a, x) => a + x, 0), 'empty field')}.`); });
    const bare = () => !n.some(Boolean) && (say('Plant something first.'), 1), year = () => { const w = rnd(3); return [w, C.reduce((a, c, i) => a + c[1][w] * n[i] * 1000, 0)]; };
    $('.y').onclick = () => { if (bare()) return; const [w, v] = year(); say(`${W[w][0].toUpperCase() + W[w].slice(1)}: you ${v < 0 ? 'lost' : 'made'} ${money(Math.abs(v))}.`); }; $('.t').onclick = () => { if (bare()) return; const y = Array.from({ length: 10 }, year).map(x => x[1]), lo = Math.min(...y); say(`Best year ${money(Math.max(...y))}, worst ${money(lo)}, total ${money(y.reduce((a, b) => a + b, 0))}. ` + (lo < 0 ? 'Could you survive that worst year?' : n.filter(Boolean).length > 1 ? 'No year sinks you. That\u2019s why farmers mix crops.' : 'No year sinks you. Could a mix do better?')); }; };
  draw(); say('Right now it\u2019s all corn.');
},
timers() {
  const F = [['Roast chicken', 60], ['Potatoes', 40], ['Rice', 20], ['Green beans', 10]], s = [null, null, null, null]; let t = 0;
  const clock = m => `${5 + (m / 60 | 0)}:${String(m % 60).padStart(2, '0')}`, draw = () => { html(`<p class="jg-big">${clock(t)}</p><div class="jg-list two">${F.map((f, i) => btn(`${f[0]} <b>${s[i] === null ? `takes ${f[1]} min` : t - s[i] >= f[1] ? 'ready' : `${f[1] - t + s[i]} min left`}</b>`, 'q', `aria-pressed="${s[i] !== null}"`)).join('')}</div>${row(btn('Let 10 minutes pass', 'f'))}`);
    all('.q').forEach((b, i) => b.onclick = () => { if (s[i] !== null) return; s[i] = t; draw(); all('.q')[i].focus(); say(`${F[i][0]} started at ${clock(t)}.`); });
    $('.f').onclick = () => { if (s.every(x => x === null)) { say('Start something first.'); return; } t += 10; draw(); $('.f').focus(); const e = s.map((x, i) => x === null ? null : x + F[i][1]);
      if (e.every(x => x !== null && x <= t)) { const wait = t - Math.min(...e), i = e.indexOf(Math.min(...e)); say(wait ? `Dinner at ${clock(t)}, but the ${F[i][0].toLowerCase()} sat for ${wait} minutes.` : `Everything\u2019s hot at ${clock(t)}. Now do it for 200 people.`); all('.jg-b').forEach(off); all('.jg-b').forEach(b => { b.onclick = null; }); again(G.timers); } else say(''); }; };
  draw(); say('It\u2019s 5:00. What goes in first?');
},
// ----- arts and media -----
face() {
  const T = mix([['furious', 2, 0, 'Brows down in the middle, mouth down.'], ['worried', 0, 1, 'Brows up in the middle, and the mouth stays flat.'], ['up to something', 2, 2, 'Angry brows and a smile. Mixing two feelings makes a third.'], ['hopeful, but nervous', 0, 2, 'Worried brows and a smile, both at once.'], ['disappointed', 1, 0, 'Only the mouth moves. Small changes say a lot.']]).slice(0, 3); let k = 0;
  const NOW = [['heartbroken', 'worried', 'hopeful, but nervous'], ['disappointed', 'blank', 'happy'], ['furious', 'suspicious', 'up to something']];
  const show = () => { let won = 0; const [w, we, wk, tip] = T[k];
    html(`<p class="jg-then">Face ${k + 1} of 3. Make them look ${w}.</p><svg class="jg-face" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><ellipse cx="42" cy="56" rx="5" ry="7"/><ellipse cx="78" cy="56" rx="5" ry="7"/><path class="b1"/><path class="b2"/><path class="m"/></svg>${range('jg1', 'Eyebrows', -10, 10, 0)}${range('jg2', 'Mouth', -14, 14, 0)}`);
    const a = $('#jg1'), b = $('#jg2'), f = () => { const e = +a.value, m = +b.value; $('.b1').setAttribute('d', `M30 ${40 - e * .7}L52 ${40 + e * .7}`); $('.b2').setAttribute('d', `M68 ${40 + e * .7}L90 ${40 - e * .7}`); $('.m').setAttribute('d', `M38 ${84 - m * .4}Q60 ${84 + m} 82 ${84 - m * .4}`);
      const E = e > 3 ? 2 : e < -3 ? 0 : 1, K = m > 4 ? 2 : m < -4 ? 0 : 1, hit = E === we && K === wk; if (!hit && !won) { say(`Right now they look ${NOW[E][K]}.`); return; } if (!hit || won) return;
      won = 1; say(`That\u2019s it: ${w}. ${tip}`); if (k === 2) { again(G.face); return; } area.insertAdjacentHTML('beforeend', row(btn('Next face', 'f'))); $('.f').onclick = () => { k++; show(); $('#jg1').focus(); }; }; a.oninput = b.oninput = f; f(); };
  show();
},
};
if (!Array.isArray(page)) G[page.kind]();
else {
  const id = i => document.getElementById(i), picks = document.querySelector('.g-picks'), left = {};
  let field = 'all', now;
  const deal = focus => {
    // go through a whole shuffled pile before any job comes up twice
    if (!(left[field] || []).length) left[field] = mix(page.filter(g => (field === 'all' || g.field === field) && g !== now));
    now = left[field].pop(); d = now.data; say('');
    box.dataset.field = now.field;
    id('jg-h').textContent = now.name; box.querySelector('.jg-q').textContent = now.q;
    box.querySelector('.jg-how').textContent = now.how; box.querySelector('.jg-why span').textContent = now.why;
    id('jg-more').href = now.href; id('jg-more').textContent = `About this job: ${now.name}`;
    G[now.kind](); if (focus) id('jg-h').focus();
  };
  picks.hidden = false; id('jg-deal').onclick = () => deal(1);
  picks.querySelectorAll('button').forEach(b => b.onclick = () => { field = b.dataset.field; picks.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); deal(); });
  const m = id('g-major'), links = JSON.parse(m.dataset.links); m.addEventListener('click', () => { m.href = links[rnd(links.length)]; });
  deal();
}
box.hidden = false;
})();
