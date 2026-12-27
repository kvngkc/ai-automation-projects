//PARSE
const p = $('Check the basics').first().json;
const seen = (p.title + ' ' + p.text).toLowerCase();
const ok = (t, min, max) => { const s = String(t ?? '').trim(); return s.length >= min && s.length <= max && (s.match(/\d+/g) ?? []).every(n => seen.includes(n)) && !/\b(best|cheapest|guaranteed|no\.? ?1|number one)\b/i.test(s) ? s : ''; };
const score = Math.max(0, 100 - p.problems.reduce((s, x) => s + { high: 25, medium: 10, low: 4 }[x.level], 0));
const little = p.text.split(' ').length < 30;            // too few words to describe honestly
if (little) a = null;
const t = ok(a?.title, 15, 60), d = ok(a?.description, 50, 160);
return [{ json: { url: p.url, score, high: p.problems.filter(x => x.level === 'high').length, problems: p.problems.map(x => `${x.level}: ${x.problem}`).join('. '), new_title: t, new_description: d, check: [little && 'Too little on the page to write from', !t && 'No safe title was written', !d && 'No safe description was written'].filter(Boolean).join('. '), checked_at: $now.toISO() } }];
