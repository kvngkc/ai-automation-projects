//PARSE
const p = $('Write the request').last().json;
const known = (p.product + ' ' + p.facts.join(' ')).toLowerCase();
const problems = [];
const posts = (a?.posts ?? []).slice(0, 3).map((x, i) => {
  const t = String(x.text ?? '').trim(), bad = [];
  for (const n of t.match(/\d[\d,.]*\d|\d/g) ?? []) if (!known.includes(n)) bad.push(`"${n}" is not in the facts`);
  const w = t.match(/\b(best|cheapest|guaranteed?|perfect|premium|free|number one|no\.? ?1)\b/i); if (w && !known.includes(w[0].toLowerCase())) bad.push(`Do not use "${w[0]}"`);
  if (/#\w/.test(t)) bad.push('No hashtags');
  const len = t.split(/\s+/).filter(Boolean).length; if (len < 10 || len > 45) bad.push(`${len} words is the wrong length`);
  if (!p.facts[x.fact - 1]) bad.push('It does not say which fact it uses');
  bad.forEach(b => problems.push(`Post ${i + 1}: ${b}`));
  return { text: t, fact: p.facts[x.fact - 1] ?? '', bad };
});
if (posts.length < 3) problems.push('There must be 3 posts');
return [{ json: { product: p.product, posts, problems, tries: p.tries, again: problems.length > 0 && p.tries < 3 } }];
