# Stock watcher

**The problem:** Shops find out something is finished when a customer asks for it.

![The workflow in n8n](workflow.jpg)

## How it works

1. The shop's stock and recent sales are sent in.
2. Code works out how many days each item will last and compares that with how long delivery takes.
3. It lists what to order now and how many, what isn't selling, and stock numbers that can't be right.

## Test results

**9 of 9 made-up cases fully right.** Each expected answer was written before its case was run.

| Case | Result |
| --- | --- |
| MUG | Right |
| PEN | Right |
| CAP | Right |
| BAG | Right |
| TEE | Right |
| OLD | Right |
| BAD | Right |
| ZZZ | Right |
| the same numbers sent twice | Right |

Every full answer is in [the results file](../source/results/10-stock-watcher.json).

## What it doesn't do

There is no AI in this one on purpose. These are sums, and sums should give the same answer every time. It assumes future sales look like the last 14 days.

## Run your own copy

1. In n8n, make a new workflow, open the three-dot menu and choose **Import from file**. Pick `workflow.json`.
2. Open **Stock and sales arrive** and add a Header Auth credential. Name: `Authorization`. Value: a long password you make up.
3. Press **Press this once** to make the table.
4. Send it a test, then look in **Data tables** for the result.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
