//PARSE
const p = $('Find the right pages').first().json;
const flat = t => String(t).toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, ' ').trim();
const no = 'I could not find this in the handbook. Please ask the shop manager.';
let r = { answer: no, section: '', quote: '', found: false, reason: 'Not in the handbook' };
if (!a) r.reason = 'The AI could not answer';
else if (a.found) {
  // The quote must really be in that section, and every number in the answer must be too
  const s = p.sections.find(x => flat(x.section) === flat(a.section)) ?? p.sections.find(x => flat(x.text).includes(flat(a.quote)));
  const proven = s && flat(a.quote).length > 15 && flat(s.text).includes(flat(a.quote).replace(/\.$/, ''));
  const numbers = (String(a.answer).match(/\d[\d,:]*/g) ?? []).every(n => s?.text.includes(n) || p.question.includes(n));
  if (proven && numbers) r = { answer: a.answer, section: s.section, quote: a.quote, found: true, reason: '' };
  else r.reason = proven ? 'A number in the answer is not in the handbook' : 'The AI gave a quote that is not in the handbook';
}
return [{ json: { question: p.question, ...r, asked_at: $now.toISO() } }];
