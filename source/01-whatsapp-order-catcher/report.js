const rows = $input.all().map(i => i.json).filter(r => r.chat && r.open && r.status === 'waiting' && r.kind !== 'chat');
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const groups = [
  ['paid_claim', 'Check your bank', r => `Good morning ${first(r)}, thank you. I'm confirming your payment now and I'll message you once I see it.`],
  ['problem', 'Fix these first', r => `Good morning ${first(r)}, I've seen your message and I'm sorry about this. I'm checking it now and I'll get back to you today.`],
  ['order', 'Ready to buy', r => `Good morning ${first(r)}, thank you for your order${r.items ? ' (' + r.items + ')' : ''}. ${r.deliver_to ? 'Is ' + r.deliver_to + ' still the right place to send it?' : 'Where should we send it?'}`],
  ['question', 'Waiting for an answer', r => `Good morning ${first(r)}, thanks for asking${r.items ? ' about ' + r.items.replace(/\b1 x /g, '') : ''}. `],
];
const first = r => /^[+\d]/.test(r.chat) ? '' : r.chat.split(' ')[0];
const out = groups.map(([k, title, draft]) => ({ title, rows: rows.filter(r => r.kind === k)
  .sort((a, b) => a.last_at < b.last_at ? -1 : 1)
  .map(r => ({ chat: r.chat, items: r.items, deliver_to: r.deliver_to, next_step: r.next_step, check: r.check, last_text: r.last_text, last_at: r.last_at,
    draft: draft(r).replace(/ ,/g, ',') })) })).filter(g => g.rows.length);
const n = rows.length;
const subject = n ? `${n} ${n > 1 ? 'people are' : 'person is'} waiting for you` : 'Nobody is waiting for you';
const html = `<h1>${subject}</h1>` + out.map(g => `<h2>${g.title}</h2>` + g.rows.map(r =>
  `<p><b>${esc(r.chat)}</b> ${esc(r.items)}${r.deliver_to ? ', to ' + esc(r.deliver_to) : ''}<br>"${esc(r.last_text)}"${r.check ? '<br><b>' + esc(r.check) + '</b>' : ''}<br>Reply you can send: ${esc(r.draft)}</p>`).join('')).join('');
return [{ json: { subject, html, groups: out } }];
