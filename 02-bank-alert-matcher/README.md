# Bank alert matcher

**The problem:** Shops release goods on fake transfer alerts, or lose time matching real ones to orders.

![The workflow in n8n](workflow.jpg)

## How it works

1. The phone copies the bank app's notification to n8n. Alerts from any other app are never trusted.
2. Code hides the account number and balance before anything else sees them.
3. AI reads the amount and the sender's name.
4. Code checks that amount against the alert, then matches the name and amount to an unpaid order.
5. If two orders fit, or the amount is wrong, the owner decides. A summary is prepared for 6 pm.

## Test results

**18 of 18 made-up alerts right.** Tested with a small free AI model, Qwen3 4B.

There were seven attempts to break it:

- The same alert twice is counted once.
- The balance and account number stay hidden.
- A bigger amount typed in the payment remark is caught.
- Instructions typed in the remark are ignored.
- Two customers called Emeka who owe the same amount are left for the owner.
- With the AI off, the alert is kept for the owner.
- The evening summary runs.

All seven held. The full log is in [the source folder](../source/02-bank-alert-matcher/).

## What it doesn't do

It never releases goods or moves money. It hasn't been tested with real bank alerts, a real phone, the Gmail step or the 6 pm timer. Banks word their alerts differently, so each new bank needs checking.

## Run your own copy

1. Import the four files into n8n in number order.
2. Run **Payments 0** once to make the tables.
3. In **Payments 2**, add a Header Auth credential to the webhook and another with your AI key, and put your bank app's name in **Settings**.
4. On the phone, set MacroDroid to send the bank app's notifications to the webhook address.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
