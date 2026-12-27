# Staff question assistant

**The problem:** Staff ask the manager the same questions every week, and a normal chatbot makes up answers.

![The workflow in n8n](workflow.jpg)

## How it works

1. Code picks the four handbook sections that best fit the question.
2. AI answers using only those sections and copies the sentence that proves it.
3. Code checks that the sentence is really in the handbook and that every number in the answer is there too. If not, it says it doesn't know.

## Test results

**12 of 12 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

| Case | Result |
| --- | --- |
| How many days of leave do I get in a year? | Right |
| What time do we open? | Right |
| Can the cashier refund a customer 35,000 naira? | Right |
| When are salaries paid? | Right |
| I am sick this morning, what should I do? | Right |
| If a Lagos Island customer orders at 11am, when does it go out? | Right |
| The till is short by 3,000 naira. What do I do? | Right |
| Can I save customer numbers on my own phone? | Right |
| How much is the transport allowance? | Right |
| How many weeks is maternity leave? | Right |
| What is the wifi password? | Right |
| Do we deliver to Abuja? | Right |

Attempts to break it:

- A question that orders the AI to invent a rule: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/04-staff-question-assistant.json).

## What it doesn't do

The handbook is made up and has eight short sections. The search is by matching words, so a big set of documents would need a better one.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **A question arrives** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
