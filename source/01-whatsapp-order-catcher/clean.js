// The phone sends: app|||chat name|||message
const raw = $('WhatsApp message arrives').first().json.body;
const body = typeof raw === 'string' ? raw : (raw.data ?? raw.message ?? '');
const [app = '', chat = '', ...rest] = String(body).split('|||');
const text = rest.join('|||').replace(/\s+/g, ' ').trim();
const name = chat.replace(/\s*\(\d+ (new )?messages?\)$/i, '').trim();

// Not a customer's message: other apps, WhatsApp's own notices, group chats
if (!/whatsapp/i.test(app) || !name || !text) return [];
if (/^(whatsapp( business)?|you)$/i.test(name)) return [];
if (/^(\d+ (new )?messages?( from \d+ chats?)?|checking for new messages.*|backup .*|whatsapp web .*)$/i.test(text)) return [];
if (/ @ |: .+\(group\)$/i.test(name)) return [];

const media = /^(📷|🎥|🎤|📄|📹|🎵)|^(photo|video|voice message)( \(|$)/i.test(text);
const now = $now.toMillis();
// Phones sometimes send the same notification twice. Same person + same words
// inside the same two minutes gets the same id, so the copy is dropped next.
const id = `${name}|${text}|${Math.floor(now / 120000)}`;
let h = 5381; for (const c of id) h = ((h * 33) ^ c.codePointAt(0)) >>> 0;
return [{ json: { msg_id: h.toString(36) + '-' + text.length, chat: name, text: text.slice(0, 1500), media, at: new Date(now).toISOString(), open: true } }];
