# Two withdrawals, one balance - the race condition that drained a wallet

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/two-withdrawals-one-balance-race-condition

In short: Paul Edward (Compado) at Conf42 DevSecOps 2024 on the wallet race condition that let attackers withdraw the same money twice, and the locks that stop it

A wallet endpoint can check the balance, check the wallet exists, deduct, save and still hand out money it doesn't have. Paul Edward, Senior Fullstack Engineer at Compado, used his Conf42 DevSecOps 2024 talk to tell the story of a race condition in a financial app's withdrawal flow that attackers turned into a loss of over 70 million, then reproduced the bug live and fixed it with a database transaction and a row lock.

It is a short, practical talk with a live demo. If you have ever written read-balance, check, subtract, save without a lock, it is aimed at you.

## What actually went wrong?

The setup is the classic one. A user has 1,000 in their wallet. An attacker fires two withdrawal requests at exactly the same moment. Each request reads the balance, sees 1,000, passes the sufficiency check and writes its deduction. Both are approved, and the same money leaves twice. Multiply by hundreds of transactions and you have the incident.

"So it is like your code is running just too fast for his own good," Paul Edward said at Conf42 DevSecOps 2024. His point is that this is not a language problem: Java, Python and SQL databases are all just as exposed if nobody serialises access to the record.

He puts it next to some expensive company: Knight Capital losing $440 million in 45 minutes in 2012, the $40 million-plus NASDAQ paid out after the Facebook IPO glitches, and GTBank's October 2024 upgrade that brought two weeks of transaction failures.

## The demo: ten requests, a thousand out of five hundred

The best part is the live reproduction. A Laravel (PHP) wallet controller has a `withdraw` method that does everything a code reviewer would nod at: find the wallet, throw if it is missing, throw on insufficient balance, deduct, update the record, return success.

A single request from a small Python script behaves: 600 becomes 500. Then the script sends ten concurrent requests for 100 each against that 500 balance. All ten succeed, a thousand goes out, and the endpoint still reports a balance of 100. As he summed it up: "I have cheated the system."

His suggestion is blunt and worth taking: run a script like that against your own withdrawal or redemption endpoints. The results "might be very shocking to you."

## How do you fix a race condition in a wallet?

The second method, `withdrawFix`, takes the same payload and changes three things:

- It opens a database transaction (Laravel has this built in), so any failure rolls back everything before it.
- It reads the wallet with a lock for update, so a second request waits until the first one is done with the row.
- It checks the balance inside the transaction, rolls back on insufficient funds, and commits only after the deduction.

Same ten concurrent requests against 500: the balance steps down 400, 300, 200, 100, 0, and the rest get "insufficient balance".

The wider list from the incident response: disable the vulnerable feature and patch first, then redesign the transaction flow, add locking (distributed locks where you have more than one database), make API operations idempotent, add monitoring and anomaly detection so small irregularities alert, and bring in double-entry accounting so every debit has a matching credit. The investigation itself was log review plus reproducing the bug in a controlled environment; the key finding was missing synchronisation in database transactions.

## Treat every bug like a breach

The lessons slide is short. Small flaws have big consequences. Test concurrency under load, not just the happy path, and review code asking what happens when two people press the same button at once. Monitoring would have caught it earlier, and they hadn't built it yet. "Treat every bug like it could be your next big breach," he said, and repeated it for the people in the back.

## Who should watch

Backend engineers on payments, wallets, credits, coupons or inventory, and anyone reviewing that code. Seniors who already reach for `SELECT ... FOR UPDATE` by reflex can skip to the demo; it is still a good one to send a junior.

## Related Conf42 talks

- Nikita Melnikov (Atlantic Money) on [the actor model for financial transaction concurrency](https://www.conf42.com/Platform_Engineering_2024_Nikita_Melnikov_concurrency_actor_financial) at Conf42 Platform Engineering 2024.
- Dmitry Vinnik (Facebook) on [CompletableFuture and Java concurrency](https://www.conf42.com/Enterprise_Software_2021_Dmitry_Vinnik_concurrency) at Conf42 Enterprise Software 2021.
- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong) at Conf42 Chaos Engineering 2023.

[Watch Paul Edward's talk](https://www.conf42.com/DevSecOps_2024_Paul_Edward_race_financial_transactions)

[Watch the talk on YouTube](https://youtu.be/Rs4wlPzyCgg).

## Watch the talk

[The Race You Don't Want to Win - The Hidden Danger in Financial Transactions](https://www.conf42.com/DevSecOps_2024_Paul_Edward_race_financial_transactions) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
