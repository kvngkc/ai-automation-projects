const text = String($('Read the PDF').first().json.text ?? '').replace(/[ \t]+/g, ' ').trim();
return [{ json: { text, ask: text.slice(0, 5000) || 'EMPTY' } }];
