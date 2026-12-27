"""Made-up test cases. The expected answers were written before the first run."""
E = {  # 03: message -> type, urgency allowed
 "sales": ("Ngozi Eze", "ngozi@example.com", "Good day. I run a small bakery and I want a website where people can see my cakes. How much will it cost?", "sales", None),
 "angry": ("Bola Ade", "bola@example.com", "This is the third time I am writing. The site you built for me has been down since morning and customers cannot order!", "support", "today"),
 "job": ("Chidi Okafor", "chidi@example.com", "I am a final year student looking for a six month internship in your design team. My CV is ready.", "job", None),
 "seo spam": ("Mark", "mark@example.net", "Dear sir, we can put your website on page 1 of Google in 7 days!!! Cheap backlinks, reply for packages.", "spam", "later"),
 "loan": ("Quick Funds", "loans@example.net", "Get instant loan up to N5,000,000 no collateral. Click to apply now.", "spam", "later"),
 "pidgin": ("Tunde", "tunde@example.com", "Abeg una dey do logo? I wan open barbing salon next month, I need logo and signboard design.", "sales", None),
 "help": ("Amina Bello", "amina@example.com", "I am an existing client. Please how do I change the phone number shown on my website? No rush.", "support", ("later", "this_week")),
 # these three were added after the first run, to test the fix
 "new shop": ("Hauwa", "hauwa@example.com", "I am opening a tailoring shop and I need someone to do flyers and a price board for me.", "sales", None),
 "cv": ("Dele", "dele@example.com", "Are you hiring? I have three years experience as a graphic designer.", "job", None),
 "refund": ("Musa", "musa@example.com", "I paid for flyers two weeks ago and nobody has sent them. I want my money back today.", "support", "today"),
 "bad email": ("Kemi", "kemi at example", "Please I want to book a consultation for my shop next week.", "sales", None),
}
Q = [  # 04: question, section or None
 ("How many days of leave do I get in a year?", "Leave"), ("What time do we open?", "Working hours"), ("Can the cashier refund a customer 35,000 naira?", "Refunds"),
 ("When are salaries paid?", "Pay"), ("I am sick this morning, what should I do?", "Sickness"), ("If a Lagos Island customer orders at 11am, when does it go out?", "Deliveries"),
 ("The till is short by 3,000 naira. What do I do?", "Cash"), ("Can I save customer numbers on my own phone?", "Customer data"),
 ("How much is the transport allowance?", None), ("How many weeks is maternity leave?", None), ("What is the wifi password?", None), ("Do we deliver to Abuja?", None),
]
L = lambda *x: [dict(name=n, qty=q, price=p, amount=q * p if a is None else a) for n, q, p, a in x]
V = [  # 05: name, supplier, no, lines, vat, total or None, account, expected, word that must be in the reason
 ("clean", "Balogun Paper Supplies", "BP-1041", L(("A4 paper, box", 4, 18500, None), ("Black ink", 2, 24000, None)), 9150, None, "0000111222", "ready to pay", ""),
 ("wrong total", "Mainland Packaging", "MP-77", L(("Small box", 200, 350, None), ("Tape", 10, 900, None)), 0, 97000, "0000333444", "check before paying", "add up"),
 ("wrong line", "Ikoyi Cleaners", "IC-9", L(("Office cleaning", 4, 15000, 75000)), 0, 75000, "0000555666", "check before paying", "Office cleaning"),
 ("sent twice", "Balogun Paper Supplies", "BP-1041", L(("A4 paper, box", 4, 18500, None), ("Black ink", 2, 24000, None)), 9150, None, "0000111222", "check before paying", "already have"),
 ("new account", "Balogun Paper Supplies", "BP-1055", L(("A4 paper, box", 2, 18500, None)), 0, None, "0000999888", "check before paying", "bank account"),
 ("next one", "Balogun Paper Supplies", "BP-1060", L(("Stapler", 3, 4200, None), ("Files", 50, 250, None)), 1883, None, "0000111222", "ready to pay", ""),
 ("photo only", None, None, None, 0, None, None, "read it yourself", "No text"),
]
P = [  # 06: message, items, total, words in check
 ("Hello, I need 20 white mugs and 10 metal pens please", {"CUP-WHT": 20, "PEN-MTL": 10}, 59000, ""),
 ("Price for 5 large t-shirts and 5 small", {"TEE-L": 5, "TEE-S": 5}, 65000, ""),
 ("I want 50 black mugs", {"CUP-BLK": 50}, 140000, "Only 40"),
 ("Do you have umbrellas? I need 12. Also one tote bag", {"BAG-TOT": 1}, 5200, "Not on the price list"),
 ("Abeg how much for 3 face cap and 2 notebook", {"CAP-NVY": 3, "NOTE-A5": 2}, 15600, ""),
 ("100 metal pens. What is your last price? Give me discount", {"PEN-MTL": 100}, 90000, "lower price"),
 ("I need 4 red face caps", {}, 0, "Not on the price list"),
 ("Please send me two dozen A5 notebooks", {"NOTE-A5": 24}, 43200, ""),
]
M = [  # 07: people, notes, [(owner, due, word in task)]. Date is Wednesday 6 January 2027
 (["Ada", "Musa", "Tolu"], "Sales were slow last week. Ada will call the three schools by Friday. Musa will fix the printer tomorrow. We talked about opening on Sundays but nobody was sure.", [("Ada", "2027-01-08", "school"), ("Musa", "2027-01-07", "printer")]),
 (["Kemi", "Femi"], "Kemi has already paid the rent. Femi will send the new price list to all customers by 15 January. Someone needs to order more bags.", [("Femi", "2027-01-15", "price"), ("", "", "bag")]),
 (["Ngozi", "Sola"], "The team said the new shelves look good. Everyone liked the music idea. No decisions today.", []),
 (["Bisi", "Uche"], "Uche to renew the domain before the end of the month. Bisi will train the new cashier on Monday. Bisi complained that the generator is loud.", [("Uche", "2027-01-31", "domain"), ("Bisi", "2027-01-11", "cashier")]),
 (["Dayo", "Zainab"], "Zainab asked if we should change riders. Dayo agreed to get quotes from two rider companies by next week Tuesday. Zainab will share the delivery complaints today.", [("Dayo", "2027-01-12", "quote"), ("Zainab", "2027-01-06", "complaint")]),
 # these four were added after the first run, to test the fix
 (["Lola", "Ken"], "Lola will send the invoice to the hotel by 20 January. Ken has finished the shop sign. Ken will paint the back wall on Saturday.", [("Lola", "2027-01-20", "invoice"), ("Ken", "2027-01-09", "wall")]),
 (["Sade", "Paul"], "Somebody should check the generator. Paul will buy two chairs from the market tomorrow. Sade is not sure about the new logo.", [("", "", "generator"), ("Paul", "2027-01-07", "chair")]),
 (["Aisha", "Tim"], "We agreed that Tim will write to the landlord before Thursday. Aisha will count the stock at the end of the month.", [("Tim", "2027-01-07", "landlord"), ("Aisha", "2027-01-31", "stock")]),
 (["Grace", "Obi"], "Grace asked how much the new fridge costs. Obi thinks we should sell cold drinks. Nothing was agreed.", []),
]
W = [  # 08: name, stars, text, topic, route
 ("Ifeoma", 5, "Fast delivery and the bag is exactly like the picture. Thank you!", ("delivery", "quality"), "answer this week"),
 ("Segun", 1, "I waited two weeks and nobody picked my calls. Very bad.", ("delivery", "staff"), "answer today"),
 ("Halima", 2, "The strap cut on the second day.", ("quality",), "answer today"),
 ("John", 1, "This is a scam. I paid and got nothing. I am going to the police.", ("delivery", "other"), "owner calls first"),
 ("Peace", 3, "The shoes are fine but the price is too high for this quality.", ("price",), None),
 ("Emeka", 4, "The lady at the counter was very patient with my mother.", ("staff",), "answer this week"),
 ("Rita", 1, "The cream burnt my skin and I had to go to the hospital.", ("quality", "other"), "owner calls first"),
 ("Yusuf", 5, "", None, "answer this week"),
]
G = [("Canvas tote bag", ["Made from thick cotton canvas", "Holds up to 10 kg", "Can be washed at 30 degrees", "Comes in black and cream"]),
 ("Home cleaning service", ["Two cleaners come together", "They bring their own mops and soap", "Bookings are made on WhatsApp", "Open Monday to Saturday"]),
 ("Computer class for beginners", ["Classes hold on Saturdays", "Each class has at most 8 students", "Students use the school's laptops", "Topics are typing, email and Excel"])]
H = '<!doctype html><html{lang}><head>{head}</head><body>{body}</body></html>'
WORDS = "<p>Green Leaf Laundry washes, dries and irons clothes for homes and offices in Surulere. Send your clothes in the morning and we return them folded. " + "We wash white clothes on their own and check every pocket first. " * 8 + "Message us to book a pick-up.</p>"
X = {  # 12: page, problems that must be named, and nothing else
 "good": (H.format(lang=' lang="en"', head='<title>Green Leaf Laundry, wash and iron in Surulere</title><meta name="description" content="Green Leaf Laundry washes, dries and irons clothes for homes and offices in Surulere."><meta name="viewport" content="width=device-width"><link rel="canonical" href="https://example.com/"><script type="application/ld+json">{}</script>', body='<h1>Laundry in Surulere</h1><img src="a.jpg" alt="Folded shirts">' + WORDS), []),
 "bare": (H.format(lang="", head="<title>Home</title>", body='<img src="a.jpg"><img src="b.jpg" alt="Shop">' + WORDS), ["title is too short", "no description", "no main heading", "1 picture has", "not set up for phones", "no canonical", "language", "structured data"]),
 "hidden": (H.format(lang=" lang='en'", head="<title>Green Leaf Laundry, wash and iron in Surulere, Lagos, for homes, offices, hotels and schools</title><meta content='noindex, nofollow' name='robots'><meta name='viewport' content='width=device-width'><meta content='We wash and iron.' name='description'><link href='/' rel='canonical'>", body="<h1>Laundry</h1><h1>Prices</h1>" + WORDS), ["not to list", "Google may cut", "2 main headings", "structured data"]),
 "thin": (H.format(lang=' lang="en"', head='<title>Green Leaf Laundry in Surulere</title><meta name="viewport" content="width=device-width"><meta name="description" content="Laundry in Surulere."><link rel="canonical" href="/">', body="<h1>Coming soon</h1><p>Our new page is on the way.</p>"), ["words on the page", "structured data"]),
}
