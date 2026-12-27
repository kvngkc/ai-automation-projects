let a; try { a = JSON.parse($input.first().json.choices[0].message.content.replace(/^```(json)?|```$/g, '')); } catch { a = null; }
