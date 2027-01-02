// Guide to 100 majors: the search box, "Compare two majors" and the three-major challenge.
// Everything comes from majors/words.json and runs in the browser. Nothing typed or picked is sent, saved or counted.
(()=>{
const $=(s,r=document)=>r.querySelector(s),A=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const base=location.pathname.includes('/majors/')?'':'majors/';
let all;const load=()=>all||(all=fetch(base+'words.json').then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{all=null;throw e}));
let pl;const plans=()=>pl||(pl=fetch(base+'plans.json').then(r=>r.ok?r.json():[]).then(P=>P.map(p=>({...p,jobs:[],like:[]}))).catch(()=>{pl=null;return []}));
const chip=(m,x='')=>`<a href="${base}${m.id}.html" style="--c:var(--${m.group})"${x}>${esc(m.name)}</a>`;
const money=n=>n?'$'+n.toLocaleString('en-US'):'No yearly figure';
// ---------- search ----------
const near=(a,b)=>{if(Math.abs(a.length-b.length)>1||a[0]!==b[0])return false;let i=0,j=0,d=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++d>1)return false;if(a[i]===b[j+1]&&a[i+1]===b[j]){i+=2;j+=2}else if(a.length>b.length)i++;else if(a.length<b.length)j++;else{i++;j++}}return d+(a.length-i)+(b.length-j)<2};
const find=(L,text,loose)=>{const q=norm(text).split(' ').filter(w=>w.length>1&&!['the','and','of','in','to','for','major','majors','degree','want','be','become','like','study'].includes(w));if(!q.length)return [];const s=q.join(' ');
 const hit=t=>{const n=norm(t),w=n.split(' ');return n===s?3:(' '+n+' ').includes(' '+s+' ')?2.4:(' '+n).includes(' '+s)?1.3:q.every(x=>w.some(y=>y.startsWith(x)||(loose&&x.length>3&&near(x,y))))?1:0};
 const all=L.map(m=>{let best=[hit(m.name)*30,''];const go=(l,k,why)=>l.forEach(t=>{const h=hit(t);if(h&&h*k>best[0])best=[h*k,why(t)]});if(best[0])best[0]+=20;go(m.words,25,t=>t);go(m.jobs.map(j=>j.name),18,t=>'Job: '+t);go(m.like,9,t=>'If you like: '+t);return{m,score:best[0],why:best[1]}}).filter(x=>x.score).sort((a,b)=>b.score-a.score);
 // two letters, like AI or IT: if they are a name of their own, skip words that only start with them
 return (s.length<3&&all.length&&all[0].score>=60?all.filter(x=>x.score>=60):all).slice(0,8)};
const box=$('#ms');
if(box){const r=$('#mr'),st=$('#mst');let n=0;$('.find').hidden=false;
 const go=async()=>{const t=box.value,k=++n;if(norm(t).length<2){r.innerHTML='';st.textContent='';return}let L,P;try{[L,P]=await Promise.all([load(),plans()])}catch(e){st.textContent='The search didn’t load. The full list is below.';return}if(k!==n)return;const look=(q,l)=>{const f=find(L,q,l),m=l?20:f.length&&f[0].score>60?61:30;return[find(P,q,l).filter(x=>x.score>=m).slice(0,/^\s*pre?[\s-]*$/i.test(q)?9:2),f]};let [g,f]=look(t),guess=false;const no=()=>!f.length&&!g.length;if(no()){[g,f]=look(t,true);guess=true}
  if(no())for(const w of norm(t.replace(/\bpre[\s-]+/gi,'pre')).split(' ').filter(w=>w.length>3)){const [a,b]=look(w);g.push(...a.filter(x=>!g.some(y=>y.m===x.m)));f.push(...b.slice(0,3).filter(x=>!f.some(y=>y.m===x.m)))}
  r.innerHTML=g.map(x=>`<li class="pn"><a href="${esc(x.m.url)}">${esc(x.m.name)}</a><span>${esc(x.m.line)}</span></li>`).join('')+f.map(x=>`<li>${chip(x.m)}${x.why&&norm(x.why)!==norm(x.m.name)?`<span>${esc(x.why)}</span>`:''}</li>`).join('');st.textContent=!f.length&&g.length?'Start here':f.length?`${guess?'Closest match':f.length===1?'1 major':f.length+' majors'}${guess?'':' to look at'}`:'No match. Try a shorter word, or a job you know.'};
 box.addEventListener('focus',()=>load().catch(()=>{}),{once:true});box.addEventListener('input',go);$('.find').addEventListener('submit',e=>{e.preventDefault();const a=$('a',r);if(a)a.focus()});if(box.value)go()}
// ---------- compare ----------
const cmp=$('#cmp');
if(cmp){const s=A('select',cmp),out=$('#cmpo'),st=$('#cmps');load().then(L=>{const by=Object.fromEntries(L.map(m=>[m.id,m]));
 const row=(t,f,M)=>{const x=M.map(f);return x.some(Boolean)?`<section class="cr"><h2>${t}</h2><div class="cc">${x.map((h,i)=>`<div style="--c:var(--${M[i].group})"><h3 class="sr-only">${esc(M[i].name)}</h3>${h||'<p>Nothing yet.</p>'}</div>`).join('')}</div></section>`:''};
 const draw=say=>{const M=s.map(x=>by[x.value]);const same=M[0]===M[1],both=M[0].jobs.filter(j=>M[1].jobs.some(k=>k.name===j.name)).map(j=>j.name);
  out.innerHTML=`<div class="cc ch">${M.map(m=>`<div style="--c:var(--${m.group})">${chip(m)}</div>`).join('')}</div>`+row('What you study',m=>`<p>${esc(m.what)}</p>`,M)+row('What AI is doing',m=>`<p>${esc(m.ai)} <b>${esc(m.people)}</b></p>`,M)+row('You might love it if you like',m=>`<ul>${m.like.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`,M)+row('Where it can lead',m=>`<ul class="jb">${m.jobs.map(j=>`<li><b>${esc(j.name)}</b> ${money(j.pay)}<br>${esc(j.school)}. ${esc(j.growth)}</li>`).join('')}</ul>`,M)+row('Try this',m=>`<p>${esc(m.try)}</p>`,M)+row('Hear it on our show',m=>m.episodes.length?`<ul>${m.episodes.map(x=>`<li>${x.date?`${esc(x.title)} (coming ${esc(x.date)})`:`<a href="../guests/${x.guest}.html">${esc(x.title)}</a>`}</li>`).join('')}</ul>`:'',M)
   +(both.length&&!same?`<p class="cb"><b>Both can lead to:</b> ${esc(both.join('; '))}.</p>`:'');
  if(say)st.textContent=same?'That’s the same major twice. Pick a different one.':`Showing ${M[0].name} and ${M[1].name}`;history.replaceState(null,'',location.pathname+location.search)};
 const set=(a,b,say)=>{if(by[a])s[0].value=a;s[1].value=by[b]?b:by[s[0].value].near[0];draw(say)};
 s.forEach(x=>x.onchange=()=>draw(true));A('[data-pair]').forEach(b=>b.onclick=()=>set(...b.dataset.pair.split(' '),true));$('#cmpr').onclick=()=>{const a=L[Math.random()*L.length|0];let b;do b=L[Math.random()*L.length|0];while(a===b);set(a.id,b.id,true)};
 const h=location.hash.slice(1).split('+');set(h[0],h[1]);cmp.hidden=false}).catch(()=>{out.innerHTML='<p>This didn’t load. Please try again in a minute.</p>'})}
// ---------- the three-major challenge ----------
const ch=$('#chal');
if(ch){load().then(L=>{const by=Object.fromEntries(L.map(m=>[m.id,m])),steps=A('.st',ch),card=$('#card');
 const line='<span class="ln"></span>',rows=()=>{$('.cg',card).innerHTML=steps.map((s,i)=>{const m=by[$('select',s).value],v=$('input[type=radio]:checked',s),t=$('input[type=text]',s).value.trim();
  return `<section class="cx"><p class="ck">${esc(s.dataset.k)}</p><h3>${m?esc(m.name):'Major: '+line}</h3>${m?`<p>${esc(m.what)}</p><p><b>One job:</b> ${esc(m.jobs[0].name)}, ${money(m.jobs[0].pay)}. ${esc(m.jobs[0].school)}.</p>`:''}<p><b>My vote:</b> ${v?esc(v.value):'Love it &nbsp; / &nbsp; Maybe &nbsp; / &nbsp; Not for me'}</p><p><b>What surprised me:</b> ${t?esc(t):line}</p></section>`}).join('')};
 steps.forEach((s,i)=>{const sel=$('select',s),b=$('.pk',s),show=()=>{const m=by[sel.value],o=$('.so',s);o.innerHTML=m?`<p>${esc(m.what)}</p><p><a class="btn f" href="${m.id}.html" target="_blank" rel="noopener">Open ${esc(m.name)} (new tab)</a></p>`:'';s.style.setProperty('--c',m?`var(--${m.group})`:'#fff');s.classList.toggle('done',!!m);const n=steps.filter(x=>$('select',x).value).length,dup=new Set(steps.map(x=>$('select',x).value).filter(Boolean)).size<n;$('#cs').textContent=dup?'You picked the same major twice. Try a different one.':n===3?'All three picked. Spend two minutes on each, then vote.':`${n} of 3 picked.`;rows()};
  sel.onchange=show;b.onclick=()=>{const used=steps.map(x=>$('select',x).value),P=(i===2?L.filter(m=>m.rare):L).filter(m=>!used.includes(m.id));sel.value=P[Math.random()*P.length|0].id;show()};s.addEventListener('input',e=>{if(e.target!==sel)rows()})});
 $('#pr').onclick=()=>{rows();print()};rows();$('.steps',ch).hidden=false;$('.cw',ch).hidden=false}).catch(()=>{$('#cs').textContent='This didn’t load. Try the paper copy instead.'})}
})();
