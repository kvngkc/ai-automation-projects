# WhatsApp order catcher

**The problem:** Orders, payment claims and complaints get buried in a shop's WhatsApp.

![The workflow in n8n](workflow.jpg)

## How it works

1. An Android app (MacroDroid) copies each new WhatsApp Business notification from the owner's own phone to n8n. No paid WhatsApp API is needed.
2. Code drops groups, repeats and other apps.
3. AI reads the whole chat and says if it is an order, a question, a payment claim, a problem or just a greeting. It lists the items and the place.
4. Code checks the answer. If someone says they have paid, the next step is always "Check your bank".
5. At 7 am the owner gets a list of everyone still waiting.

## Test results

**18 of 20 made-up chats fully right.** Twenty chats, forty messages, some in Pidgin. Tested with a small free AI model, Qwen3 4B.

| What was checked | Right |
| --- | --- |
| The kind of message | 18 of 20 |
| The items | 19 of 20 |
| The delivery place | 20 of 20 |

The two misses: Femi asked a question and it was listed as an order, and Halima cancelled an order that stayed on the list.

There were nine attempts to break it, such as the wrong password, the same message twice and the AI switched off. All nine held. The full log is in [the source folder](../source/01-whatsapp-order-catcher/).

## What it doesn't do

It reads and lists. It never replies to customers. It only sees what the notification shows. The steps from a real phone, the Gmail step and the 7 am timer have not been tested yet.

## Run your own copy

1. Import the four files into n8n in number order.
2. Run **0. Set up** once to make the tables.
3. In **1. Catch**, add a Header Auth credential to the webhook and another with your AI key.
4. On the phone, set MacroDroid to send each WhatsApp Business notification to the webhook address.

---

A demo with made-up data. Built by Victor Okoye, with Claude.
