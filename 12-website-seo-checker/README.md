# Website SEO checker

**The problem:** Small businesses have websites that Google can't read well, and don't know why.

![The workflow in n8n](workflow.jpg)

## How it works

1. n8n opens the page.
2. Code checks 10 basics, such as the title, description, headings, picture descriptions and phone setup.
3. AI suggests a better title and description using only what is on the page.
4. Code throws away a suggestion that is too long, adds a number or says "best".

## Test results

**4 of 4 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

The first run got 3 of 4. On one page the AI's description broke a rule, so code threw it away and left the space empty. A later run got all four, so expect the AI's wording to vary.

| Case | Result |
| --- | --- |
| good | Right |
| bare | Right |
| hidden | Right |
| thin | Right |

Attempts to break it:

- A page that doesn't open: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/12-website-seo-checker.json).

## What it doesn't do

It checks one page at a time and reads the page before its scripts run, so a site built entirely in the browser will look empty. The score is a simple scale made for this demo, not Google's.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **A page address arrives** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
