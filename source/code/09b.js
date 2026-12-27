// A second, separate look at the finished posts
const r = $input.first().json;
const p = $('Product facts arrive').first().json.body;
return [{ json: { ...r, ask: `Product: ${p.product}\nFacts:\n${(p.facts ?? []).map(f => '- ' + f).join('\n')}\n\nPosts:\n${r.posts.map((x, i) => `${i + 1}. ${x.text}`).join('\n')}` } }];
