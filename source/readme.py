"""Writes each project's page and the front page from the test results."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = """1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **{hook}** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
{ai}{n}. Press **Press this once** to make the table.
{m}. Send it a test, then look in **Data tables** for the result."""
AISTEP = "3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.\n"
P = [
 ("03-enquiry-handler", "Enquiry handler", "Someone fills in the form", "Sorting and drafting, with a person approving",
  "Messages from a website form sit unread, and spam hides the real ones.",
  ["The form sends the message to n8n.", "AI decides if it is sales, support, a job request or spam, and how urgent it is. It also drafts a reply.", "Code checks the draft. If it contains a number the sender didn't write, or a promise, it is thrown away and a safe reply is used.", "A person reads the draft on a small form, edits it and approves or rejects it."],
  "Nothing is sent automatically. The last step records the approved reply. Connecting an email step is left to the owner."),
 ("04-staff-question-assistant", "Staff question assistant", "A question arrives", "Answers from company documents, with proof",
  "Staff ask the manager the same questions every week, and a normal chatbot makes up answers.",
  ["Code picks the four handbook sections that best fit the question.", "AI answers using only those sections and copies the sentence that proves it.", "Code checks that the sentence is really in the handbook and that every number in the answer is there too. If not, it says it doesn't know."],
  "The handbook is made up and has eight short sections. The search is by matching words, so a big set of documents would need a better one."),
 ("05-invoice-checker", "Invoice checker", "An invoice arrives", "Reading PDFs and checking the sums",
  "Wrong totals, invoices sent twice and changed bank accounts get paid because nobody has time to check.",
  ["n8n reads the text of the PDF.", "AI copies the supplier, lines, total and account into a table. It is told not to fix anything.", "Code multiplies and adds every line, looks for the same invoice number, and compares the bank account with last time.", "It marks the invoice as ready to pay, check before paying, or read it yourself, and says why."],
  "It can't read a photo or scan. It says so instead of guessing. It never pays anything."),
 ("06-price-quote-helper", "Price quote helper", "A customer asks for a price", "AI understands, code does the money",
  "Working out quotes by hand is slow, and an AI that writes prices will sooner or later write a wrong one.",
  ["AI matches the customer's words to product codes and quantities. It never sees or writes a price.", "Code takes prices from the price list, does the sums and checks stock.", "It writes the quote and warns about anything not on the list, short stock or a request for a discount.", "The owner approves it."],
  "The price list is made up and sits inside the workflow. A real shop would swap in a Google Sheet."),
 ("07-meeting-notes-to-tasks", "Meeting notes to tasks", "Meeting notes arrive", "Turning loose notes into a clean task list",
  "People agree on things in meetings and then forget who was doing what.",
  ["AI lists the tasks people agreed to, with the sentence that shows it.", "Code drops any task whose sentence isn't in the notes.", "Code matches names to the people who were there and turns words like \"by Friday\" into a real date.", "Tasks with no name or no date are marked so someone can fill them in.", "If the notes contain a promise the AI didn't list, that sentence is flagged."],
  "It reads typed notes, not recordings."),
 ("08-review-replier", "Review replier", "A new review arrives", "Tone, routing and safety rules",
  "Bad reviews wait for days, and a rushed reply can make things worse.",
  ["AI finds the topic and mood and drafts a short reply.", "Code replaces any draft that offers money, a discount or a gift.", "Code looks for serious words such as police, scam or hospital and tells the owner to call the person before replying in public.", "The owner approves the reply."],
  "It isn't connected to Google or Facebook reviews. Reviews are sent to it as text."),
 ("09-post-writer-with-fact-check", "Post writer with fact check", "Product facts arrive", "AI that fixes its own mistakes",
  "AI writes posts quickly, but adds claims the business can't back up.",
  ["AI writes three posts from a list of facts.", "Code looks for numbers that aren't in the facts, banned words like \"best\" and \"guaranteed\", hashtags and wrong lengths.", "If anything is wrong, the mistakes go back to the AI and it tries again, up to three times.", "A second AI step reads the finished posts and marks phrases that say more than the facts do.", "The owner approves them."],
  "The number and word rules are certain. The second look is a helper, and it can miss a soft claim such as \"lasts for years\", so a person must still read each post."),
 ("10-stock-watcher", "Stock watcher", "Stock and sales arrive", "Knowing when not to use AI",
  "Shops find out something is finished when a customer asks for it.",
  ["The shop's stock and recent sales are sent in.", "Code works out how many days each item will last and compares that with how long delivery takes.", "It lists what to order now and how many, what isn't selling, and stock numbers that can't be right."],
  "There is no AI in this one on purpose. These are sums, and sums should give the same answer every time. It assumes future sales look like the last 14 days."),
 ("11-contact-list-cleaner", "Contact list cleaner", "A messy list arrives", "Cleaning messy data",
  "Customer lists have the same person three times, with phone numbers written five different ways.",
  ["Code reads the spreadsheet text, including names with commas in them.", "Every Nigerian mobile number is rewritten as +234.", "Rows with the same phone or email are merged, keeping the fullest name.", "Bad numbers and emails are listed for a person to fix."],
  "It handles Nigerian mobile numbers only. It doesn't merge two people just because their names are alike."),
 ("12-website-seo-checker", "Website SEO checker", "A page address arrives", "Checking a page and suggesting better words",
  "Small businesses have websites that Google can't read well, and don't know why.",
  ["n8n opens the page.", "Code checks 10 basics, such as the title, description, headings, picture descriptions and phone setup.", "AI suggests a better title and description using only what is on the page.", "Code throws away a suggestion that is too long, adds a number or says \"best\"."],
  "It checks one page at a time and reads the page before its scripts run, so a site built entirely in the browser will look empty. The score is a simple scale made for this demo, not Google's."),
]
BREAK = {}
for f in ("trick", "off"):
    for x in json.load(open(f"{ROOT}/source/results/break-{f}.json")): BREAK.setdefault(x["test"][:2], []).append((x["test"][4:] if x["test"][2] == ":" else x["test"], x["passed"]))
cell = lambda t: str(t).replace("|", "/").replace("\n", " ")
def missed(c):
    if c["case"] == "Meeting 7": return "the AI found no tasks. The safety check flagged the sentence about Paul for a person to read, but not the one about the generator"
    return ", ".join(k for k, v in c["checks"].items() if not v)
FIRST = {
 "03": "The first run got 7 of 8. It took a shop owner who needed a logo for someone looking for a job, so that rule was made clearer and three new cases were added.",
 "07": "The first run got only 2 of 5. The AI left out dates and gave a task to someone who wasn't named. Both checks were moved into code, and four new cases were added to see if the fix really worked.",
 "12": "The first run got 3 of 4. On one page the AI's description broke a rule, so code threw it away and left the space empty. A later run got all four, so expect the AI's wording to vary.",
}
rows = []
for slug, name, hook, skill, prob, steps, limit in P:
    r = json.load(open(f"{ROOT}/source/results/{slug}.json")); ai = slug[:2] not in ("10", "11"); b = BREAK.get(slug[:2], [])
    t = [f"# {name}", "", f"**The problem:** {prob}", "", f"![The workflow in n8n](workflow.jpg)", "", "## How it works", ""] + [f"{i}. {s}" for i, s in enumerate(steps, 1)]
    t += ["", "## Test results", "", f"**{r['passed']} of {r['total']} made-up cases fully right.** Each expected answer was written before its case was run." + (" Tested with a small free AI model, Qwen3 4B." if ai else ""), ""] + ([FIRST[slug[:2]], ""] if slug[:2] in FIRST else []) + ["| Case | Result |", "| --- | --- |"]
    t += [f"| {cell(c['given'])} | {'Right' if c['passed'] else 'Missed: ' + missed(c)} |" for c in r["cases"]]
    if b: t += ["", "Attempts to break it:", ""] + [f"- {x[0].upper() + x[1:]}: {'held' if ok else '**failed**'}" for x, ok in b]
    t += ["", "Every full answer is in [the results file](../source/results/%s.json)." % slug, "", "## What it doesn't do", "", limit, "", "## Run your own copy", "", RUN.format(hook=hook, ai=AISTEP if ai else "", n=4 if ai else 3, m=5 if ai else 4), "", "---", "", "A demo with made-up data. Built by Victor Okoye, with Claude.", ""]
    open(f"{ROOT}/{slug}/README.md", "w").write("\n".join(t)); rows.append((slug, name, skill, f"{r['passed']} of {r['total']}"))
rows = [("01-whatsapp-order-catcher", "WhatsApp order catcher", "Reading everyday chat language from a phone, without a paid API", "18 of 20"), ("02-bank-alert-matcher", "Bank alert matcher", "Matching payments to orders and spotting fakes", "18 of 18")] + rows
front = open(f"{ROOT}/source/front.md").read().replace("{TABLE}", "| | Project | What it shows | Made-up cases right |\n| --- | --- | --- | --- |\n" + "\n".join(f"| {s[:2]} | [{n}]({s}/) | {k} | {v} |" for s, n, k, v in rows))
open(f"{ROOT}/README.md", "w").write(front)
