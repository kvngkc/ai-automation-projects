//PARSE
const r = $('Tidy the review').first().json;
const first = r.name.split(' ')[0];
const why = [];
const bad = r.stars <= 2;
const safe = bad ? `Hi ${first}, we're sorry this happened. Please contact the shop so we can look into it.` : `Hi ${first}, thank you for taking the time to leave a review.`;
if (!a) { a = { topic: 'other', mood: bad ? 'unhappy' : 'mixed', reply: safe }; why.push('The AI could not read this one'); }
let reply = String(a.reply ?? '') || safe;
// Drafts may not promise money or repeat private details
if (/refund|discount|voucher|compensat|free |money back|gift/i.test(reply) || /\d{7,}/.test(reply)) { reply = safe; why.push('The draft offered something, so it was replaced'); }
const serious = /\b(police|lawyer|court|sue|scam|fraud|stole|stolen|sick|hospital|injur\w*|burn(t|ed)?|allerg\w*|threat\w*)\b/i.test(r.text);
const route = serious ? 'owner calls first' : bad || a.mood === 'unhappy' ? 'answer today' : 'answer this week';
if (serious) { why.unshift('Serious words found. Do not reply in public until you have spoken to them'); }
return [{ json: { name: r.name, stars: r.stars, review: r.text, topic: a.topic, mood: a.mood, route, draft: reply, check: why.join('. '), status: 'waiting for approval' } }];
