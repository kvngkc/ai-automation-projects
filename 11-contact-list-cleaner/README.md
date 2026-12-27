# Contact list cleaner

**The problem:** Customer lists have the same person three times, with phone numbers written five different ways.

![The workflow in n8n](workflow.jpg)

## How it works

1. Code reads the spreadsheet text, including names with commas in them.
2. Every Nigerian mobile number is rewritten as +234.
3. Rows with the same phone or email are merged, keeping the fullest name.
4. Bad numbers and emails are listed for a person to fix.

## Test results

**10 of 10 made-up cases fully right.** Each expected answer was written before its case was run.

| Case | Result |
| --- | --- |
| 9 rows become 7 people | Right |
| Ada's two rows become one, longer name kept | Right |
| email kept when merging | Right |
| a comma inside a name is kept | Right |
| 234(0) number fixed | Right |
| bad email flagged | Right |
| bad phone flagged | Right |
| no contact flagged | Right |
| O'Neil-Smith keeps its capitals | Right |
| two different Adas stay apart | Right |

Every full answer is in [the results file](../source/results/11-contact-list-cleaner.json).

## What it doesn't do

It handles Nigerian mobile numbers only. It doesn't merge two people just because their names are alike.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **A messy list arrives** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Press **Press this once** to make the table.
4. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
