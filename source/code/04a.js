// Pick the sections that share the most words with the question
const q = String($('A question arrives').first().json.body?.question ?? '').trim().slice(0, 500);
if (!q) return [];
const stop = new Set('the and for are can what when how who does did with from you your our have has much many should will would about get'.split(' '));
const stem = w => w.replace(/(ing|ies|ed|es|s|y)$/, '');
const words = t => (t.toLowerCase().match(/[a-z0-9]{3,}/g) ?? []).filter(w => !stop.has(w)).map(stem);
const also = { money: ['refund', 'salar', 'cash'], salar: ['pay', 'paid'], holida: ['leave', 'closed'], vacation: ['leave'], ill: ['sick'], open: ['opens', 'hour'], late: ['arrive'], ship: ['deliver', 'order'] };
const want = new Set(words(q).flatMap(w => [w, ...(also[w] ?? []).map(stem)]));
const top = $input.all().map(i => i.json).map(s => ({ ...s, score: words(s.section).filter(w => want.has(w)).length * 3 + new Set(words(s.text).filter(w => want.has(w))).size }))
  .sort((x, y) => y.score - x.score).slice(0, 4);
return [{ json: { question: q, sections: top, ask: top.map(s => `## ${s.section}\n${s.text}`).join('\n\n') + `\n\nQuestion: ${q}` } }];
