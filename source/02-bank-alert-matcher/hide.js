// The phone sends: app|||title|||text
const raw = $('Bank alert arrives').first().json.body;
const body = typeof raw === 'string' ? raw : (raw.data ?? '');
const [app = '', title = '', ...rest] = String(body).split('|||');
const full = [title, rest.join('|||')].join('. ').replace(/\s+/g, ' ').trim();
if (!app || !/\d/.test(full)) return [];               // no number, no money

// Hide what the AI doesn't need: balances, then account and card numbers
const text = full
  .replace(/\b((available|avail|current|new|ledger|book)\.?\s*)?bal(ance)?\b\.?\s*(is|:|-)?\s*(NGN|N|₦)?\s*[\d,]+(\.\d+)?/gi, '[balance hidden]')
  .replace(/\b[\dxX*]*[xX*]{2,}[\dxX*]*\b|\*{2,}\d+|\b\d{10}\b|\b\d{16}\b/g, '[account hidden]');

// Only the bank's own app counts. Texts and chats can be faked.
const trusted = $('Settings').first().json.bank_apps.split(',').map(s => s.trim()).includes(app.trim());
const now = $now.toMillis();
const id = `${app}|${full}|${Math.floor(now / 120000)}`;
let h = 5381; for (const c of id) h = ((h * 33) ^ c.codePointAt(0)) >>> 0;
const s = $('Settings').first().json;
return [{ json: { alert_id: h.toString(36) + '-' + full.length, app, trusted, text, at: new Date(now).toISOString(),
  request: { model: s.ai_model, temperature: 0, max_tokens: 200,
    messages: [{ role: 'system', content: s.instructions }, { role: 'user', content: 'Notification:\n' + text }],
    response_format: { type: 'json_schema', json_schema: { name: 'alert', schema: { type: 'object', additionalProperties: false,
      required: ['direction', 'amount', 'payer', 'note'],
      properties: { direction: { type: 'string', enum: ['in', 'out', 'none'] }, amount: { type: 'number' }, payer: { type: 'string' }, note: { type: 'string' } } } } } } } }];
