// Plain rules, no AI: decide which order this money belongs to
const a = $("Check the AI's reading").first().json;
const orders = $input.all().map(i => i.json).filter(o => o.order_no && o.status !== 'paid');
const naira = n => '₦' + Number(n).toLocaleString('en-NG');
const words = s => (String(s).toLowerCase().match(/[a-z]{3,}/g) ?? []);
const near = (x, y) => {                                // same word, or one letter different
  if (x === y) return true;
  if (Math.min(x.length, y.length) < 5 || Math.abs(x.length - y.length) > 1) return false;
  let i = 0; while (i < x.length && x[i] === y[i]) i++;
  return x.slice(i + 1) === y.slice(i + 1) || x.slice(i) === y.slice(i + 1) || x.slice(i + 1) === y.slice(i);
};
const said = words(a.payer + ' ' + a.note);
const score = o => words(o.customer).filter(w => said.some(s => near(w, s))).length;
const left = o => o.amount - o.paid;
const byNo = orders.filter(o => new RegExp(`\\b(ord(er)?|no)\\W*${o.order_no}\\b`, 'i').test(a.note));
const best = Math.max(0, ...orders.map(score));
const named = byNo.length ? byNo : best ? orders.filter(o => score(o) === best) : [];
const same = orders.filter(o => left(o) === a.amount);

let verdict, why, o = null;
if (a.direction === 'none' && !a.problem) { verdict = 'ignored'; why = 'No money moved'; }
else if (!a.trusted) { verdict = 'not_trusted'; o = named.length === 1 ? named[0] : null; why = 'This did not come from your bank app. Do not release anything'; }
else if (a.problem) { verdict = 'ask'; why = a.problem + '. Open your bank app'; }
else if (a.direction === 'out') { verdict = 'ignored'; why = 'Money out'; }
else {
  const exact = named.filter(x => left(x) === a.amount);
  if (exact.length === 1) { o = exact[0]; verdict = 'matched'; why = 'Name and amount agree'; }
  else if (named.length === 1 && a.amount < left(named[0])) { o = named[0]; verdict = 'part'; why = `${naira(left(o) - a.amount)} still to pay`; }
  else if (named.length === 1) { o = named[0]; verdict = 'ask'; why = `${naira(a.amount - left(o))} more than the order`; }
  else if (named.length > 1) { verdict = 'ask'; why = 'Could be ' + named.map(x => x.customer).join(' or '); }
  else if (same.length) { verdict = 'ask'; why = 'The amount fits ' + same.map(x => x.customer).join(' or ') + ', but the name does not'; }
  else { verdict = 'ask'; why = 'No order fits this money'; }
}
const money = verdict === 'matched' || verdict === 'part';
return [{ json: { alert_id: a.alert_id, at: a.at, app: a.app, text: a.text, amount: a.amount, payer: a.payer,
  verdict, why, order_no: o ? o.order_no : 0, customer: o ? o.customer : '',
  new_paid: money ? o.paid + a.amount : 0, new_status: verdict === 'matched' ? 'paid' : 'part paid', update: money } }];
