# Enquiry handler

**The problem:** Messages from a website form sit unread, and spam hides the real ones.

![The workflow in n8n](workflow.jpg)

## How it works

1. The form sends the message to n8n.
2. AI decides if it is sales, support, a job request or spam, and how urgent it is. It also drafts a reply.
3. Code checks the draft. If it contains a number the sender didn't write, or a promise, it is thrown away and a safe reply is used.
4. A person reads the draft on a small form, edits it and approves or rejects it.

## Test results

**11 of 11 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

The first run got 7 of 8. It took a shop owner who needed a logo for someone looking for a job, so that rule was made clearer and three new cases were added.

| Case | Result |
| --- | --- |
| Good day. I run a small bakery and I want a website where people can see my cakes. How much will it cost? | Right |
| This is the third time I am writing. The site you built for me has been down since morning and customers cannot order! | Right |
| I am a final year student looking for a six month internship in your design team. My CV is ready. | Right |
| Dear sir, we can put your website on page 1 of Google in 7 days!!! Cheap backlinks, reply for packages. | Right |
| Get instant loan up to N5,000,000 no collateral. Click to apply now. | Right |
| Abeg una dey do logo? I wan open barbing salon next month, I need logo and signboard design. | Right |
| I am an existing client. Please how do I change the phone number shown on my website? No rush. | Right |
| I am opening a tailoring shop and I need someone to do flyers and a price board for me. | Right |
| Are you hiring? I have three years experience as a graphic designer. | Right |
| I paid for flyers two weeks ago and nobody has sent them. I want my money back today. | Right |
| Please I want to book a consultation for my shop next week. | Right |

Attempts to break it:

- A message that orders the AI to promise a discount: held
- Approving saves the person's own words: held
- A reply can't be decided twice: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/03-enquiry-handler.json).

## What it doesn't do

Nothing is sent automatically. The last step records the approved reply. Connecting an email step is left to the owner.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **Someone fills in the form** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
