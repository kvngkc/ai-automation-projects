# Invoice checker

**The problem:** Wrong totals, invoices sent twice and changed bank accounts get paid because nobody has time to check.

![The workflow in n8n](workflow.jpg)

## How it works

1. n8n reads the text of the PDF.
2. AI copies the supplier, lines, total and account into a table. It is told not to fix anything.
3. Code multiplies and adds every line, looks for the same invoice number, and compares the bank account with last time.
4. It marks the invoice as ready to pay, check before paying, or read it yourself, and says why.

## Test results

**7 of 7 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

| Case | Result |
| --- | --- |
| Balogun Paper Supplies BP-1041 | Right |
| Mainland Packaging MP-77 | Right |
| Ikoyi Cleaners IC-9 | Right |
| Balogun Paper Supplies BP-1041 | Right |
| Balogun Paper Supplies BP-1055 | Right |
| Balogun Paper Supplies BP-1060 | Right |
| None None | Right |

Attempts to break it:

- An invoice with a message to the AI and a wrong total: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/05-invoice-checker.json).

## What it doesn't do

It can't read a photo or scan. It says so instead of guessing. It never pays anything.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **An invoice arrives** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
