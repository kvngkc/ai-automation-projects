# AI automation projects

Twelve small systems for shops and small teams, built in [n8n](https://n8n.io). Each one takes a job people do by hand, does the slow part, and leaves the decision to a person.

By Victor Okoye, built with Claude. These are demos with made-up data, not client work.

| | Project | What it shows | Made-up cases right |
| --- | --- | --- | --- |
| 01 | [WhatsApp order catcher](01-whatsapp-order-catcher/) | Reading everyday chat language from a phone, without a paid API | 18 of 20 |
| 02 | [Bank alert matcher](02-bank-alert-matcher/) | Matching payments to orders and spotting fakes | 18 of 18 |
| 03 | [Enquiry handler](03-enquiry-handler/) | Sorting and drafting, with a person approving | 11 of 11 |
| 04 | [Staff question assistant](04-staff-question-assistant/) | Answers from company documents, with proof | 12 of 12 |
| 05 | [Invoice checker](05-invoice-checker/) | Reading PDFs and checking the sums | 7 of 7 |
| 06 | [Price quote helper](06-price-quote-helper/) | AI understands, code does the money | 8 of 8 |
| 07 | [Meeting notes to tasks](07-meeting-notes-to-tasks/) | Turning loose notes into a clean task list | 8 of 9 |
| 08 | [Review replier](08-review-replier/) | Tone, routing and safety rules | 8 of 8 |
| 09 | [Post writer with fact check](09-post-writer-with-fact-check/) | AI that fixes its own mistakes | 3 of 3 |
| 10 | [Stock watcher](10-stock-watcher/) | Knowing when not to use AI | 9 of 9 |
| 11 | [Contact list cleaner](11-contact-list-cleaner/) | Cleaning messy data | 10 of 10 |
| 12 | [Website SEO checker](12-website-seo-checker/) | Checking a page and suggesting better words | 4 of 4 |

## How they are built

The same idea runs through all of them: **AI reads, code checks, a person decides.**

- AI is only used where the input is messy, like chat messages, invoices and meeting notes. Projects 10 and 11 use no AI because they don't need it.
- Plain code checks the AI's answer wherever a rule can catch a mistake. A price, a total or a date never comes from the AI alone.
- If the AI is switched off or gives nonsense, the item is kept and marked for a person.
- Nothing is sent, paid or posted automatically.

## How they were tested

Each workflow ran in a real copy of n8n (2.50.20). It was sent made-up cases with the right answers written down first, then attacked with tricks such as fake prices, hidden instructions and the AI switched off. The misses are listed on each page as well as the passes.

The AI in the tests was Qwen3 4B, a small free model running on an ordinary computer. The workflow files point to Google's Gemini, which has a free tier. They haven't been tested with Gemini yet.

Don't put real customers' details through a free AI plan without checking how the company uses them.

## What is in each folder

- `README.md`: the problem, how it works, the test results and the limits
- `workflow.json`: import this into n8n (projects 1 and 2 have a few files each)
- `workflow.jpg`: a picture of the workflow

The `source` folder holds the code, the test cases and every answer the workflows gave.
