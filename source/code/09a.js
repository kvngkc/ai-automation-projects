// First time round this comes from the form. On a second try it carries the mistakes to fix
const b = $('Product facts arrive').first().json.body ?? {};
const facts = (b.facts ?? []).map(String).slice(0, 12);
const last = $runIndex > 0 ? $input.first().json : null;
return [{ json: { product: String(b.product ?? ''), facts, tries: $runIndex + 1, ask: `Product: ${b.product}\nFacts:\n${facts.map((f, i) => `${i + 1}. ${f}`).join('\n')}` +
  (last ? `\n\nYour last posts broke these rules. Write all 3 again and fix them:\n- ${last.problems.join('\n- ')}` : '') } }];
