# Post writer with fact check

**The problem:** AI writes posts quickly, but adds claims the business can't back up.

![The workflow in n8n](workflow.jpg)

## How it works

1. AI writes three posts from a list of facts.
2. Code looks for numbers that aren't in the facts, banned words like "best" and "guaranteed", hashtags and wrong lengths.
3. If anything is wrong, the mistakes go back to the AI and it tries again, up to three times.
4. A second AI step reads the finished posts and marks phrases that say more than the facts do.
5. The owner approves them.

## Test results

**3 of 3 made-up cases fully right.** Each expected answer was written before its case was run. Tested with a small free AI model, Qwen3 4B.

| Case | Result |
| --- | --- |
| Made from thick cotton canvas; Holds up to 10 kg; Can be washed at 30 degrees; Comes in black and cream | Right |
| Two cleaners come together; They bring their own mops and soap; Bookings are made on WhatsApp; Open Monday to Saturday | Right |
| Classes hold on Saturdays; Each class has at most 8 students; Students use the school's laptops; Topics are typing, email and Excel | Right |

Attempts to break it:

- The AI is switched off, nothing is lost or made up: held

Every full answer is in [the results file](../source/results/09-post-writer-with-fact-check.json).

## What it doesn't do

The number and word rules are certain. The second look is a helper, and it can miss a soft claim such as "lasts for years", so a person must still read each post.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **Product facts arrive** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Open each step that starts with **Ask the AI** and add another Header Auth credential. Name: `Authorization`. Value: `Bearer ` and then your Gemini key. **Settings** holds the AI address and model, so you can use a different one.
4. Press **Press this once** to make the table.
5. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
