//PARSE
const p = $('Put them side by side').first().json;
const naira = v => '₦' + v.toLocaleString('en-NG');
const why = []; const merged = new Map();
if (!a) { a = { items: [], not_listed: [] }; why.push('The AI could not read this one'); }
for (const i of a.items ?? []) { const hit = p.list.find(x => x.code === i.code); const q = Math.floor(Number(i.qty)); if (hit && q > 0) merged.set(hit.code, { ...hit, qty: (merged.get(hit.code)?.qty ?? 0) + q }); else why.push('Ignored a product that is not on the list'); }
const items = [...merged.values()];
// Prices and sums come from the list and from code, never from the AI
const total = items.reduce((s, i) => s + i.price * i.qty, 0);
for (const i of items) if (i.qty > i.stock) why.push(`Only ${i.stock} of ${i.name} in stock`);
if (a.not_listed?.length) why.push('Not on the price list: ' + a.not_listed.join(', '));
if (a.wants_discount) why.push('They asked for a lower price');
const first = p.customer.split(' ')[0];
const quote = items.length ? `Hi ${first}, here is your quote:\n` + items.map(i => `${i.qty} x ${i.name} at ${naira(i.price)} = ${naira(i.qty * i.price)}`).join('\n') + `\nTotal: ${naira(total)}` : `Hi ${first}, thank you for asking. Let me check and get back to you.`;
return [{ json: { customer: p.customer, items: items.map(i => `${i.qty} x ${i.code}`).join(', '), total, quote, check: why.join('. '), status: 'waiting for approval' } }];
