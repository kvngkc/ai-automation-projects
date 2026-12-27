const b = $('Meeting notes arrive').first().json.body ?? {};
const m = { meeting: String(b.meeting ?? 'Meeting').slice(0, 80), date: String(b.date ?? $now.toISODate()), people: (b.people ?? []).map(String), notes: String(b.notes ?? '').slice(0, 6000) };
return [{ json: { ...m, ask: `People: ${m.people.join(', ')}\nNotes:\n${m.notes}` } }];
