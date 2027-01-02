// "Teach the feed" and "Where did their path lead?" on games.html. Words come from tools/guest-pages/games.py and path_game.py.
// Nothing a visitor does here is sent, saved or counted.
(() => {
const id = i => document.getElementById(i), rnd = n => Math.floor(Math.random() * n);
const mix = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const read = i => JSON.parse(id(i).textContent);
// The games redraw their whole box, so what a screen reader should announce goes in a line of its own that stays put.
const voice = box => { const p = document.createElement('p'); p.className = 'sr-only'; p.setAttribute('role', 'status'); box.after(p); return t => { p.textContent = t; }; };

// ----- Teach the feed: a real, tiny learner. One point for a topic you pick, one off for the topic you skip. -----
(() => {
  const F = read('feed-data'), K = Object.keys(F), box = id('feed-game'), tell = voice(box), LEARN = 6, GUESS = 4;
  let like, round, right, used, plan, pair, guess;
  const post = t => { const fresh = F[t].filter(x => !used.has(x)), p = mix(fresh.length ? fresh : F[t])[0]; used.add(p); return p; };
  const start = () => { like = Object.fromEntries(K.map(t => [t, 0])); round = right = 0; used = new Set(); const a = mix(K); plan = [[0, 1], [2, 3], [4, 5], [0, 2], [1, 4], [3, 5]].map(([x, y]) => [a[x], a[y]]); step(''); };
  const step = (msg, focus) => {
    if (round === LEARN + GUESS) return end(msg);
    const learning = round < LEARN;
    if (learning) pair = plan[round];
    else { // guess on the two topics it feels surest about, without repeating a pair
      let best = -1; for (const x of mix(K)) for (const y of K) { const gap = Math.abs(like[x] - like[y]) - (used.has(x + y) ? 9 : 0); if (x !== y && gap > best) { best = gap; pair = [x, y]; } }
      used.add(pair[0] + pair[1]).add(pair[1] + pair[0]); pair = mix(pair);
    }
    guess = like[pair[0]] >= like[pair[1]] ? pair[0] : pair[1];
    box.innerHTML = `<h3 tabindex="-1">${learning ? `Learning: ${round + 1} of ${LEARN}` : `Guessing: ${round - LEARN + 1} of ${GUESS}`}</h3><p class="jg-q">${learning ? 'Which would you tap?' : 'It has locked in a guess. Which would you tap?'}</p>
      <div class="g-duo">${pair.map(t => `<button type="button" data-t="${t}"><b>${post(t)}</b><span>${t}</span></button>`).join('')}</div><p class="jg-out">${msg}</p>`;
    tell(msg);
    box.querySelectorAll('.g-duo button').forEach(b => b.onclick = () => {
      const t = b.dataset.t, other = pair.find(x => x !== t); let m = '';
      if (!learning) { const ok = t === guess; right += ok; m = ok ? `It guessed ${t.toLowerCase()}. It knew.` : `It guessed ${guess.toLowerCase()}. You fooled it.`; }
      else m = `It gave ${t.toLowerCase()} a point and took one from ${other.toLowerCase()}.`;
      like[t]++; like[other]--; round++; step(m, 1);
    });
    if (focus) box.querySelector('h3').focus();
  };
  const end = msg => {
    tell(`${msg} It guessed ${right} of ${GUESS}.`);
    const r = [...K].sort((a, b) => like[b] - like[a]), lo = like[r[r.length - 1]], hi = like[r[0]];
    box.innerHTML = `<h3 tabindex="-1">The result</h3>${msg ? `<p>${msg}</p>` : ''}<p class="jg-q g-gap">It guessed ${right} of ${GUESS}</p><p>A coin flip gets about 2. This is what it thinks you like:</p>
      <ul class="g-bars">${r.map(t => `<li><span>${t}</span><i aria-hidden="true" style="width:${Math.max(3, (like[t] - lo) / (hi - lo || 1) * 100)}%"></i></li>`).join('')}</ul>
      <p>From here on, it would show you mostly ${r[0].toLowerCase()}. When would you see ${r[r.length - 1].toLowerCase()} again?</p>
      <p class="g-said">\u201cWhen you log off, it\u2019s a failure for them.\u201d <a href="questions/apps.html">Syon Bhanot, on how apps keep you scrolling</a></p><div class="jg-row"><button type="button" class="jg-b f">Start over</button></div>`;
    box.querySelector('h3').focus(); box.querySelector('.f').onclick = () => { start(); box.querySelector('h3').focus(); };
  };
  start(); box.hidden = false;
})();

// ----- Where did their path lead? Five guests a round, and everyone comes up before anyone comes back. -----
(() => {
  const all = read('path-data'), box = id('path-game'), tell = voice(box), ROUND = 5;
  let pile = [], n = 0, first = 0, p, shown, done, opts, wrong;
  const next = focus => { if (n === ROUND) n = first = 0; if (!pile.length) pile = mix(all); p = pile.pop(); n++; shown = 1; done = false; wrong = new Set(); opts = mix([p.a, ...p.x]); draw(''); if (focus) box.querySelector('h3').focus(); };
  const draw = msg => {
    box.innerHTML = `<h3 tabindex="-1">Guest ${n} of ${ROUND}</h3><p class="jg-q">${done ? p.name : 'What do they do now?'}</p>
      <ol class="g-trail">${p.stops.slice(0, done ? 99 : shown).map(s => `<li><b>${s[0]}</b>${s[1]}</li>`).join('')}${done ? `<li><b>Today: ${p.today}</b>${p.line}</li>` : ''}</ol>
      ${done ? '' : `<div class="jg-list g-two">${opts.map(o => `<button type="button" class="jg-b g ${wrong.has(o) ? 'miss' : ''}" ${wrong.has(o) ? 'aria-disabled="true"' : ''}>${o}</button>`).join('')}</div>`}<p class="jg-out">${msg}</p>
      <div class="jg-row">${done ? `<button type="button" class="jg-b f">${n < ROUND ? 'Next guest' : 'Play again'}</button><a href="${p.href}">Hear ${p.name}</a>${p.family ? '<span>Family of the hosts</span>' : ''}` : shown < p.stops.length ? '<button type="button" class="jg-b f">Show the next turn</button>' : ''}</div>`;
    const last = p.stops[shown - 1]; tell(done ? `${msg} It\u2019s ${p.name}.` : msg || shown > 1 ? `${msg} Clue ${shown}: ${last[0]}. ${last[1]}`.trim() : '');
    box.querySelectorAll('.g').forEach((b, i) => b.onclick = () => {
      const o = opts[i]; if (wrong.has(o)) return;
      if (o === p.a) {
        done = true; first += !wrong.size;
        draw(`Yes: ${p.a.charAt(0).toLowerCase() + p.a.slice(1)}. ${shown === 1 ? 'From one clue!' : `It took ${shown} clues.`}${n === ROUND ? ` You got ${first} of ${ROUND} on the first try.` : ''}`); box.querySelector('.f').focus();
      } else { const more = shown < p.stops.length; wrong.add(o); if (more) shown++; draw(more ? 'Not this one. There\u2019s a new clue above.' : 'Not this one. You have every clue now.'); box.querySelectorAll('.g')[i].focus(); }
    });
    const f = box.querySelector('.f'); if (f) f.onclick = done ? () => next(1) : () => { shown++; draw(''); (box.querySelector('.f') || box.querySelector('.g')).focus(); };
  };
  next(); box.hidden = false;
})();
})();
