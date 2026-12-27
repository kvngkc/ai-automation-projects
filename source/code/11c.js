// No AI here. Cleaning rules must be the same for every row
const csv = String($('A messy list arrives').first().json.body?.csv ?? '');
function parse(text) {                                  // handles commas and quotes inside cells
  const out = [[]]; let cell = '', q = false;
  for (let i = 0; i < text.length; i++) { const c = text[i];
    if (q) { if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; } else if (c === '"') q = false; else cell += c; }
    else if (c === '"') q = true; else if (c === ',') { out.at(-1).push(cell); cell = ''; }
    else if (c === '\n') { out.at(-1).push(cell); cell = ''; out.push([]); } else if (c !== '\r') cell += c; }
  out.at(-1).push(cell); return out.filter(r => r.some(c => c.trim()));
}
const [head = [], ...body] = parse(csv);
const col = re => head.findIndex(h => re.test(h.trim()));
const at = { name: col(/name/i), phone: col(/phone|mobile|whatsapp|tel/i), email: col(/mail/i) };
const phone = v => { let d = String(v ?? '').replace(/\D/g, ''); if (d.startsWith('00')) d = d.slice(2); if (d.startsWith('2340')) d = '234' + d.slice(4); if (d.length === 11 && d[0] === '0') d = '234' + d.slice(1); if (d.length === 10 && /^[789]/.test(d)) d = '234' + d; return /^234[789][01]\d{8}$/.test(d) ? '+' + d : ''; };
const title = v => String(v ?? '').replace(/\s+/g, ' ').trim().toLowerCase().replace(/(^|[\s'-])([a-z])/g, (m, a, b) => a + b.toUpperCase());
const rows = body.map(r => { const g = k => at[k] < 0 ? '' : (r[at[k]] ?? '').trim(); const e = g('email').toLowerCase().replace(/\s/g, '');
  return { name: title(g('name')), phone: phone(g('phone')), email: /^[^@]+@[^@]+\.[a-z]{2,}$/.test(e) ? e : '', rawPhone: g('phone'), rawEmail: g('email') }; });
const people = [];
for (const r of rows) {                                 // same phone or same email means same person
  const hits = people.filter(p => (r.phone && p.phone === r.phone) || (r.email && p.email === r.email));
  if (!hits.length) { people.push({ ...r, copies: 1 }); continue; }
  const p = hits[0]; for (const h of hits.slice(1)) { p.copies += h.copies; for (const k of ['name', 'phone', 'email']) p[k] ||= h[k]; people.splice(people.indexOf(h), 1); }
  p.copies++; if (r.name.length > p.name.length) p.name = r.name; p.phone ||= r.phone; p.email ||= r.email;
}
return people.map(p => { const why = []; if (!p.phone && p.rawPhone) why.push(`Bad phone: ${p.rawPhone}`); if (!p.email && p.rawEmail) why.push(`Bad email: ${p.rawEmail}`); if (!p.phone && !p.email) why.push('No way to reach them');
  return { json: { name: p.name, phone: p.phone, email: p.email, merged_from: p.copies, check: why.join('. ') } }; });
