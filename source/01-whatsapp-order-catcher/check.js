// The AI can misread. These rules check its answer before anything is saved.
const q = $('Put the chat together').first().json;
const said = q.lines.join(' ').toLowerCase();
const why = [];
let failed = false;
let a;
try { a = JSON.parse($input.first().json.choices[0].message.content.replace(/^```(json)?|```$/g, '')); }
catch { a = null; }

if (!a || !['order', 'question', 'paid_claim', 'problem', 'chat'].includes(a.kind)) {
  failed = true;
  // AI down or answer broken: keep the message and hand it to the owner
  a = { kind: 'question', items: [], deliver_to: '' };
  why.push('The AI could not read this one');
}
// Anything the customer never typed is thrown away
const words = t => String(t).toLowerCase().match(/[\p{L}\p{N}]{3,}/gu) ?? [];
const typed = t => words(t).some(w => said.includes(w.replace(/s$/, '')));
const items = (a.items ?? []).filter(i => typed(i.name));
if (items.length < (a.items ?? []).length) why.push('Removed an item the customer did not mention');
let to = String(a.deliver_to ?? '');
if (to && !typed(to)) { to = ''; why.push('Removed an address the customer did not mention'); }

// The next step is fixed text, never the AI's own words. In testing the AI once
// wrote "payment has been confirmed", and only the owner can say that.
const NEXT = { paid_claim: 'Check your bank, then reply', problem: 'Find out what went wrong, then reply', order: 'Confirm the order and the price', question: 'Answer their question', chat: '' };
let kind = a.kind;
const claims = /\b(i(['’]ve| have| don| just)?\s*(paid|pay am|transferred|sent (the|d) money)|(payment|transfer) (made|done|sent)|don (pay|transfer|send (the|d) money))\b/i.test(said);
if (claims && !['paid_claim', 'problem'].includes(kind)) { kind = 'paid_claim'; why.push('The AI missed this, but the words mention a payment'); }
if (kind === 'paid_claim') why.unshift('Check your bank before you release anything');
if (kind === 'order' && !items.length) why.push('No clear item yet');

return [{ json: {
  chat: q.chat, kind,
  items: items.map(i => `${Math.max(1, i.qty | 0)} x ${i.name}`).join(', '),
  deliver_to: to, next_step: failed ? 'Read this chat yourself' : NEXT[kind], check: why.join('. '),
  last_text: q.lines.at(-1), first_at: q.first_at, last_at: q.last_at, status: 'waiting', open: true,
} }];
