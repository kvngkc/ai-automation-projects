//PARSE
const e = $('Tidy the form').first().json;
const why = [];
const safe = `Hi ${e.name.split(' ')[0] || 'there'}, thank you for your message. A member of our team will read it and get back to you.`;
if (!a || !['sales', 'support', 'job', 'spam'].includes(a.type)) { a = { type: 'unsorted', urgency: 'today', summary: e.message.slice(0, 90), reply: safe }; why.push('The AI could not read this one'); }
// A draft may not contain a number, a price or a promise the sender didn't mention
const nums = t => String(t).match(/\d[\d,.]*/g) ?? [];
let reply = a.type === 'spam' ? '' : String(a.reply ?? '');
if (nums(reply).some(n => !e.message.includes(n)) || /guarantee|refund|discount|free of charge|we promise/i.test(reply)) { reply = safe; why.push('The draft made a promise, so it was replaced'); }
if (a.type !== 'spam' && !reply) reply = safe;
if (!e.email_ok) why.push('Check the email address');
return [{ json: { ref: 'E' + $now.toMillis().toString(36), name: e.name, email: e.email, message: e.message, type: a.type, urgency: a.type === 'spam' ? 'later' : a.urgency,
  summary: String(a.summary ?? '').slice(0, 160), draft: reply, check: why.join('. '), status: a.type === 'spam' ? 'spam' : 'waiting for approval' } }];
