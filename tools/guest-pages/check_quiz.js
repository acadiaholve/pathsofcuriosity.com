// Career quiz check: runs every possible set of answers and says how often each guest and job comes up.
// Usage: node tools/guest-pages/check_quiz.js .     Fails if one never comes up or one guest comes first too often.
const fs = require('fs'), path = require('path');
const repo = path.resolve(process.argv[2] || '.');
const match = require(path.join(repo, 'js', 'career-quiz.js'));
const data = JSON.parse(fs.readFileSync(path.join(repo, 'career-quiz.html'), 'utf8').match(/id="cq-data">(.*?)<\/script>/s)[1]);
const sizes = [...data.answers.map(a => a.length), data.school.length];
const first = {}, any = {}, jobs = {}; let n = 0;
const bump = (o, k) => { o[k] = (o[k] || 0) + 1; };
(function walk(p) {
  if (p.length < sizes.length) { for (let i = 0; i < sizes[p.length]; i++) walk([...p, i]); return; }
  const m = match(data, p); n++;
  if (new Set(m.guests).size !== 3 || new Set(m.jobs).size !== 5) throw Error('wrong number of matches for ' + p);
  bump(first, m.guests[0]); m.guests.forEach(g => bump(any, g)); m.jobs.forEach(j => bump(jobs, j));
})([]);
const pct = v => ((v || 0) / n * 100).toFixed(1).padStart(5) + '%';
console.log(n, 'sets of answers\n\nguest: first / in the top three');
Object.keys(data.guests).sort((a, b) => (first[b] || 0) - (first[a] || 0)).forEach(g => console.log(pct(first[g]), pct(any[g]), g));
console.log('\njob: in the list of five');
Object.keys(data.jobs).sort((a, b) => (jobs[b] || 0) - (jobs[a] || 0)).forEach(j => console.log(pct(jobs[j]), j));
const bad = [...Object.keys(data.guests).filter(g => !first[g] || first[g] / n > 0.12), ...Object.keys(data.jobs).filter(j => !jobs[j])];
if (bad.length) { console.log('\nNEEDS A LOOK:', bad.join(', ')); process.exit(1); }
console.log('\nEvery guest can come first and every job can come up.');
