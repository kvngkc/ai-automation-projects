# AI automation projects

Twelve small systems for shops and small teams, built in [n8n](https://n8n.io). Each one takes a job people do by hand, does the slow part, and leaves the decision to a person.

By Victor Okoye, built with Claude. These are demos with made-up data, not client work.

{TABLE}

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
