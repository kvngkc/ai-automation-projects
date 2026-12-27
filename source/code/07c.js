//PARSE
const m = $('Tidy the notes').first().json;
const flat = t => String(t).toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, ' ').replace(/[."]+$/, '').trim();
const base = DateTime.fromISO(m.date);
// Turn "by Friday" into a real date with code. The AI is not asked to do dates
function toDate(words) {
  const w = flat(words); if (!w) return '';
  if (/\btoday|end of day\b/.test(w)) return base.toISODate();
  if (/\btomorrow\b/.test(w)) return base.plus({ days: 1 }).toISODate();
  const days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'];
  const d = days.findIndex(x => w.includes(x));
  if (d >= 0) { let n = (d + 1 - base.weekday + 7) % 7 || 7; if (/next week/.test(w)) n = 7 - base.weekday + d + 1; return base.plus({ days: n }).toISODate(); }
  if (/end of (the )?month|month end/.test(w)) return base.endOf('month').toISODate();
  const months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  const mon = '(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(?:uary|ruary|ch|il|e|y|ust|t|tember|ober|ember)?';
  const x = w.match(new RegExp(`\\b(\\d{1,2})(?:st|nd|rd|th)?\\s+(?:of\\s+)?${mon}\\b|\\b${mon}\\s+(\\d{1,2})\\b`));
  if (x) { const mo = months.indexOf(x[2] ?? x[3]) + 1; if (mo) { let r = DateTime.fromObject({ year: base.year, month: mo, day: Number(x[1] ?? x[4]) }); if (r < base) r = r.plus({ years: 1 }); if (r.isValid) return r.toISODate(); } }
  return '';
}
if (!a) return [{ json: { meeting: m.meeting, task: 'Read the notes yourself', owner: '', due: '', quote: '', check: 'The AI could not read them', status: 'open' } }];
const found = (a.tasks ?? []).filter(t => t.task);
const real = found.filter(t => flat(m.notes).includes(flat(t.quote)) && flat(t.quote).length > 8);
const rows = real.map(t => {
  // The name must be someone who was there, and must be in the sentence itself
  const said = flat(t.quote).split(/[^a-z]+/);
  const owner = m.people.find(p => flat(p).split(' ')[0] === flat(t.owner).split(' ')[0] && said.includes(flat(p).split(' ')[0])) ?? '';
  const due = toDate(t.due) || toDate(t.quote);   // the AI sometimes forgets the date, so look again
  const why = [];
  if (!owner) why.push('Nobody was named'); if (!due) why.push(t.due ? `Unclear date: ${t.due}` : 'No date was given');
  return { json: { meeting: m.meeting, task: t.task, owner, due, quote: t.quote, check: why.join('. '), status: 'open' } };
});
// Never miss something silently. Look for promises the AI did not list
const listed = real.map(t => flat(t.quote));
const missed = m.notes.split(/(?<=[.!?])\s+/).filter(x => /\b(will|needs? to|must|agreed to)\b/i.test(x) && !listed.some(q => flat(x).includes(q) || q.includes(flat(x))));
if (missed.length || real.length < found.length) rows.push({ json: { meeting: m.meeting, task: 'Read the notes again', owner: '', due: '', quote: missed.join(' '), check: 'The AI may have missed a task here', status: 'open' } });
return rows.length ? rows : [{ json: { meeting: m.meeting, task: 'No tasks were agreed', owner: '', due: '', quote: '', check: '', status: 'none' } }];
