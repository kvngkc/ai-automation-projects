const b = $('A new review arrives').first().json.body ?? {};
const r = { name: String(b.name ?? '').slice(0, 80), stars: Math.min(5, Math.max(1, Number(b.stars) || 1)), text: String(b.text ?? '').trim().slice(0, 2000) };
return [{ json: { ...r, ask: `Stars: ${r.stars} of 5\nName: ${r.name}\nReview: ${r.text || '(no words, only stars)'}` } }];
