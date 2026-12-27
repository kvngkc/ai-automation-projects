const b = $('A customer asks for a price').first().json.body ?? {};
const list = $input.all().map(i => i.json);
return [{ json: { customer: String(b.customer ?? '').trim().slice(0, 80), message: String(b.message ?? '').trim().slice(0, 1500), list,
  ask: 'Price list:\n' + list.map(p => `${p.code}: ${p.name}`).join('\n') + `\n\nCustomer: ${b.message}` } }];
