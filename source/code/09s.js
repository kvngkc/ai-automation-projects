//PARSE
// The phrases are only a warning for the person who approves. They must really be in the post
const r = $('Prepare the second look').last().json;
if (!r.posts.length) return [{ json: { product: r.product, text: '', fact: '', tries: r.tries, status: 'rejected', check: 'The AI did not write any posts. Try again later' } }];
const flat = t => String(t).toLowerCase().replace(/[’']/g, "'").trim();
return r.posts.map((x, i) => {
  const odd = (a?.posts?.find(p => p.post === i + 1)?.phrases ?? []).filter(p => flat(p).length > 3 && flat(x.text).includes(flat(p)));
  const why = [...x.bad]; if (!a) why.push('The second look did not run'); if (odd.length) why.push('Not in the facts: ' + odd.map(o => `"${o}"`).join(', '));
  return { json: { product: r.product, text: x.text, fact: x.fact, tries: r.tries, status: x.bad.length ? 'rejected' : 'waiting for approval', check: why.join('. ') } };
});
