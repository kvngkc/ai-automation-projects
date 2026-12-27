// Put this customer's open messages together, oldest first, without repeats
const rows = $input.all().map(i => i.json).sort((a, b) => a.id - b.id).slice(-15);
const lines = rows.map(r => r.media ? `[sent ${r.text}]` : r.text).filter((t, i, a) => t !== a[i - 1]);
const s = $('Settings').first().json;
return [{ json: {
  chat: rows[0].chat, lines, first_at: rows[0].at, last_at: rows.at(-1).at,
  request: {
    model: s.ai_model, temperature: 0, max_tokens: 400,
    messages: [
      { role: 'system', content: s.instructions },
      { role: 'user', content: 'Customer messages:\n' + lines.map(l => '- ' + l).join('\n') },
    ],
    response_format: { type: 'json_schema', json_schema: { name: 'order', schema: {
      type: 'object', required: ['kind', 'items', 'deliver_to'], additionalProperties: false,
      properties: {
        kind: { type: 'string', enum: ['order', 'question', 'paid_claim', 'problem', 'chat'] },
        items: { type: 'array', items: { type: 'object', required: ['name', 'qty'], additionalProperties: false,
          properties: { name: { type: 'string' }, qty: { type: 'integer' } } } },
        deliver_to: { type: 'string' },
      } } } },
  } } }];
