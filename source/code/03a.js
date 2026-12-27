const b = $('Someone fills in the form').first().json.body ?? {};
const clean = (s, n) => String(s ?? '').replace(/\s+/g, ' ').trim().slice(0, n);
const e = { name: clean(b.name, 80), email: clean(b.email, 120).toLowerCase(), message: clean(b.message, 3000) };
if (!e.message) return [];
e.email_ok = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(e.email);
return [{ json: { ...e, ask: `Name: ${e.name}\nMessage: ${e.message}` } }];
