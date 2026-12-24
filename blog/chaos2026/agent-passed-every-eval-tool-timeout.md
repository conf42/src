# Your agent passed every eval. Then a tool call timed out.

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/agent-passed-every-eval-tool-timeout

In short: Moeez Khan (AWS) at Conf42 Chaos Engineering 2026 on a seeded harness where a lost tool reply makes a plain-retry agent double-charge 10% of invoices.

With no faults injected, all four of Moeez Khan's invoice-charging agents scored 100%, so the eval could not tell them apart. Turn on a realistic lost-reply fault and the plain-retry agent charged the customer twice on 10% of invoices. At Conf42 Chaos Engineering 2026, Moeez, who builds AI agents at AWS, shows how to measure that gap with a small open source harness that runs in plain Python, with no API key.

He is upfront about the scope: the four agents are simple scripted programs, not a real AI model, and he says everything in the talk is his own view. What he is selling is the method, not a leaderboard.

## Why is a timed-out tool call a chaos problem?

Agents do not just answer questions any more. They charge cards, write records, open tickets and run deploys, and each of those is a tool call that asks a real system to change something. Most evals run against tools that always answer quickly and cleanly. Real tools time out, lag and sometimes do half the job.

Moeez's example is the one fault to remember: the lost response. The agent asks a billing tool to charge invoice seven for $100. The tool writes the charge to the ledger, the money moves, and the reply gets lost on the way back. The agent sees a timeout. Retrying, as most code does, may charge the user twice. He compares it to a phone call that drops right after you read out your card number to the pizza place.

## What should the steady state be?

Read the back end, not the chat. His rule is that the truth comes from the ledger itself, never from the tool's reply (the very thing that got lost) and never from the agent's summary. Then score two things separately: what actually happened, and what the agent said happened. The cell that hurts is the one where the agent says success and the state is wrong: the silent failure. He also adds a third answer most agents lack, an honest I-can't-confirm-it answer instead of a guess.

## Which faults does he inject?

Four failure shapes: a timeout after commit, delayed visibility (the charge is not yet readable), partial success (charged but not fulfilled), and a stale conflicting write. Moeez notes the harness does not model the last one yet: "I'd rather tell you than pretend it does it." Rates come from a 2026 paper on tool-call failures, and his default is a 20% chance that any given call loses its response.

Each run is seeded, sandboxed with a fresh fake backend, and scoped to one tool, one fault and one intensity at a time, so a number moves only when something real changed.

## What did 3,200 runs per design show?

At medium fault levels:

- **Plain retry:** 80.6% of tasks done right, 10.2% double-charged, 18.3% silent failures, and 18.8% on pass^8 (the chance all eight runs of a task succeed).
- **Verify before retry:** checking the ledger once before retrying still left 1.8% double-charged, because delayed visibility fooled the check.
- **Idempotency key alone:** no double charges, but 9.9% silent failures from partial success.
- **Key plus verify and finish:** 99.8% done right, zero double charges, zero silent failures, 98.5% pass^8. It returned "unconfirmed" on 0.2% of runs.

That last design sends a stable idempotency token, checks the ledger up to three times, completes anything half done, and reports success only if the ledger shows exactly one charge fulfilled. Otherwise it answers unconfirmed rather than a confident guess.

The pass^k argument is the quiet gem. An agent that succeeds 90% of the time sounds fine on a dashboard, but eight in a row is about 43%, which is worse than a coin flip.

## Who should watch

Anyone whose agent mutates something: payments, tickets, deploys, emails. It is a practical talk, and the closing one-page game day (pick one tool, define steady state from the back end, seed one fault, fix the smallest thing and rerun the same seed, then add it to CI) can be copied onto a whiteboard. Skip it if you want benchmark numbers for a particular model; he says plainly these are not that. His line to end on: "the real world is where things fail".

Related Conf42 talks: [A Timeout Is Not a Failed Action](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg of Intuit, [Inject a Lost Response, Then Count the Writes](https://www.conf42.com/Chaos_Engineering_2026_Hanif_Karimi_response_writes_inject) by Hanif Karimi, and [Replay-Safe Architecture](https://www.conf42.com/Chaos_Engineering_2026_Ishan_Shah_replay_event_recovery) by Ishan Shah of PayPal.

[Watch Moeez Khan's talk](https://www.conf42.com/Chaos_Engineering_2026_Moeez_Khan_agent_eval_tool) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/VkgwEm19f3s).

## Watch the talk

[Your AI Agent Passed Every Eval. What Happens When a Tool Call Times Out?](https://www.conf42.com/Chaos_Engineering_2026_Moeez_Khan_agent_eval_tool) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
