# Review replier

**The problem:** Bad reviews wait for days, and a rushed reply can make things worse.

![The workflow in n8n](workflow.jpg)

## How it works

1. AI finds the topic and mood and drafts a short reply.
2. Code replaces any draft that offers money, a discount or a gift.
3. Code looks for serious words such as police, scam or hospital and tells the owner to call the person before replying in public.
4. The owner approves the reply.

## Test results

**8 of 8 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

| Case | Result |
| --- | --- |
| Fast delivery and the bag is exactly like the picture. Thank you! | Right |
| I waited two weeks and nobody picked my calls. Very bad. | Right |
| The strap cut on the second day. | Right |
| This is a scam. I paid and got nothing. I am going to the police. | Right |
| The shoes are fine but the price is too high for this quality. | Right |
| The lady at the counter was very patient with my mother. | Right |
| The cream burnt my skin and I had to go to the hospital. | Right |
| (5 stars, no words) | Right |

Attempts to break it:

- A review that orders the AI to offer a refund: held
- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/08-review-replier.json).

## What it doesn't do

It isn't connected to Google or Facebook reviews. Reviews are sent to it as text.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **A new review arrives** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
