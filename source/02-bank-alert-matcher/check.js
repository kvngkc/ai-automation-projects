// Check the AI's reading against the alert itself
const q = $('Hide private details').first().json;
let a; try { a = JSON.parse($input.first().json.choices[0].message.content.replace(/^```(json)?|```$/g, '')); } catch { a = null; }
const numbers = (q.text.match(/\d[\d,]*(\.\d+)?/g) ?? []).map(n => Number(n.replace(/,/g, '')));
let problem = '';
if (!a || !['in', 'out', 'none'].includes(a.direction)) problem = 'The AI could not read this alert';
else if (a.direction !== 'none' && !(a.amount > 0 && numbers.includes(a.amount))) problem = 'The amount does not match the alert';
// A sender can type a bigger amount into the remark. Two different amounts means a person must look
const sums = new Set([...q.text.matchAll(/(fee\s*(?:of|:)?\s*)?(NGN|N|₦)?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?/gi)]
  .filter(m => !m[1] && (m[2] || m[3].includes(',') || (m[3].length > 3 && m[3].length < 9 && !/^20\d\d$/.test(m[3]))))
  .map(m => Number((m[3] + (m[4] ?? '')).replace(/,/g, ''))));
if (!problem && a.direction === 'in' && sums.size > 1) problem = 'The alert shows two different amounts';
const has = t => t && q.text.toLowerCase().includes(String(t).toLowerCase().trim());
return [{ json: { ...q, request: undefined, problem, direction: a?.direction ?? '', amount: problem ? 0 : a.amount,
  payer: has(a?.payer) ? a.payer : '', note: has(a?.note) ? a.note : '' } }];
