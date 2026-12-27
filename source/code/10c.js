// No AI here. This job is sums, and sums should give the same answer every time
const { products = [], sales = [], days = 14 } = $('Stock and sales arrive').first().json.body ?? {};
const COVER = 14;                                       // how many days of stock to buy
const num = v => Number(v);
const rows = products.map(p => {
  const sold = sales.filter(s => s.sku === p.sku).reduce((t, s) => t + (num(s.qty) || 0), 0);
  const perDay = sold / days, stock = num(p.stock), wait = num(p.lead_days) || 0;
  const left = perDay > 0 ? stock / perDay : Infinity;
  let action = 'fine', why = '';
  if (!Number.isFinite(stock) || stock < 0) { action = 'count it'; why = 'The stock number cannot be right'; }
  else if (perDay === 0) { action = stock > 0 ? 'not selling' : 'fine'; why = stock > 0 ? `None sold in ${days} days` : ''; }
  else if (left <= wait) { action = 'order now'; why = stock === 0 ? 'Finished' : `${Math.floor(left)} days left, and delivery takes ${wait}`; }
  else if (left <= wait + 5) { action = 'order this week'; why = `${Math.floor(left)} days left, and delivery takes ${wait}`; }
  const order = action.startsWith('order') ? Math.max(0, Math.ceil(perDay * (wait + COVER) - stock)) : 0;
  return { sku: p.sku, name: p.name, stock: Number.isFinite(stock) ? stock : 0, sold, days_left: Number.isFinite(left) && stock >= 0 ? Math.floor(left) : -1, action, order_qty: order, why };
});
const unknown = [...new Set(sales.map(s => s.sku))].filter(k => !products.some(p => p.sku === k));
unknown.forEach(k => rows.push({ sku: k, name: '', stock: 0, sold: sales.filter(s => s.sku === k).reduce((t, s) => t + num(s.qty), 0), days_left: -1, action: 'check the name', order_qty: 0, why: 'Sold, but not on the product list' }));
const rank = ['order now', 'count it', 'check the name', 'order this week', 'not selling', 'fine'];
return rows.sort((x, y) => rank.indexOf(x.action) - rank.indexOf(y.action) || x.days_left - y.days_left).map(json => ({ json }));
