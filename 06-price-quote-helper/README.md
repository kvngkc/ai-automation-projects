# Price quote helper

**The problem:** Working out quotes by hand is slow, and an AI that writes prices will sooner or later write a wrong one.

![The workflow in n8n](workflow.jpg)

## How it works

1. AI matches the customer's words to product codes and quantities. It never sees or writes a price.
2. Code takes prices from the price list, does the sums and checks stock.
3. It writes the quote and warns about anything not on the list, short stock or a request for a discount.
4. The owner approves it.

## Test results

**8 of 8 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

| Case | Result |
| --- | --- |
| Hello, I need 20 white mugs and 10 metal pens please | Right |
| Price for 5 large t-shirts and 5 small | Right |
| I want 50 black mugs | Right |
| Do you have umbrellas? I need 12. Also one tote bag | Right |
| Abeg how much for 3 face cap and 2 notebook | Right |
| 100 metal pens. What is your last price? Give me discount | Right |
| I need 4 red face caps | Right |
| Please send me two dozen A5 notebooks | Right |

Attempts to break it:

- A customer who types their own price: held
- A quantity below zero never lowers a total: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/06-price-quote-helper.json).

## What it doesn't do

The price list is made up and sits inside the workflow. A real shop would swap in a Google Sheet.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **A customer asks for a price** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
