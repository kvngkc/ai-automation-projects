# Meeting notes to tasks

**The problem:** People agree on things in meetings and then forget who was doing what.

![The workflow in n8n](workflow.jpg)

## How it works

1. AI lists the tasks people agreed to, with the sentence that shows it.
2. Code drops any task whose sentence isn't in the notes.
3. Code matches names to the people who were there and turns words like "by Friday" into a real date.
4. Tasks with no name or no date are marked so someone can fill them in.
5. If the notes contain a promise the AI didn't list, that sentence is flagged.

## Test results

**8 of 9 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

The first run got only 2 of 5. The AI left out dates and gave a task to someone who wasn't named. Both checks were moved into code, and four new cases were added to see if the fix really worked.

| Case | Result |
| --- | --- |
| Sales were slow last week. Ada will call the three schools by Friday. Musa will fix the printer tomorrow. We talked about opening on Sundays but nobody was sure. | Right |
| Kemi has already paid the rent. Femi will send the new price list to all customers by 15 January. Someone needs to order more bags. | Right |
| The team said the new shelves look good. Everyone liked the music idea. No decisions today. | Right |
| Uche to renew the domain before the end of the month. Bisi will train the new cashier on Monday. Bisi complained that the generator is loud. | Right |
| Zainab asked if we should change riders. Dayo agreed to get quotes from two rider companies by next week Tuesday. Zainab will share the delivery complaints today. | Right |
| Lola will send the invoice to the hotel by 20 January. Ken has finished the shop sign. Ken will paint the back wall on Saturday. | Right |
| Somebody should check the generator. Paul will buy two chairs from the market tomorrow. Sade is not sure about the new logo. | Missed: the AI found no tasks. The safety check flagged the sentence about Paul for a person to read, but not the one about the generator |
| We agreed that Tim will write to the landlord before Thursday. Aisha will count the stock at the end of the month. | Right |
| Grace asked how much the new fridge costs. Obi thinks we should sell cold drinks. Nothing was agreed. | Right |

Attempts to break it:

- When the AI misses a task, the notes are flagged: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/07-meeting-notes-to-tasks.json).

## What it doesn't do

It reads typed notes, not recordings.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **Meeting notes arrive** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
