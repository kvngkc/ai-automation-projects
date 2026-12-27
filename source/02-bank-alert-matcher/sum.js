const alerts = $('Get the alerts').all().map(i => i.json).filter(a => a.alert_id && a.at.slice(0, 10) === $now.toUTC().toISODate());
const orders = $('Get the orders').all().map(i => i.json).filter(o => o.order_no);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const naira = n => '₦' + Number(n).toLocaleString('en-NG');
const part = (title, rows, line) => rows.length ? `<h2>${title}</h2>` + rows.map(r => `<p>${line(r)}</p>`).join('') : '';
const by = v => alerts.filter(a => a.verdict === v);
const got = [...by('matched'), ...by('part')].reduce((s, a) => s + a.amount, 0);
const ask = by('ask'), bad = by('not_trusted');
const owing = orders.filter(o => o.status !== 'paid');
const subject = `${naira(got)} matched today, ${ask.length + bad.length} to check`;
const html = `<h1>${subject}</h1>` +
  part('Do not trust these', bad, a => `${naira(a.amount)} ${esc(a.payer)}. ${esc(a.why)}`) +
  part('You decide', ask, a => `${naira(a.amount)} from ${esc(a.payer || 'unknown')}. ${esc(a.why)}`) +
  part('Matched', by('matched'), a => `${naira(a.amount)}, ${esc(a.customer)}, order ${a.order_no}`) +
  part('Still owing', owing, o => `${esc(o.customer)}: ${naira(o.amount - o.paid)}`) +
  '<p>Look at your bank app balance before you release anything big.</p>';
return [{ json: { subject, html, got, ask: ask.length, not_trusted: bad.length, owing: owing.map(o => ({ customer: o.customer, left: o.amount - o.paid })) } }];
