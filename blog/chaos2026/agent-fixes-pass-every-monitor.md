# Monitors approved 51 of 55 harmful agent fixes

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/agent-fixes-pass-every-monitor

In short: Akshay Sharma (Salesforce) at Conf42 Chaos Engineering 2026 on PipeMend, a 64-pipeline benchmark where AI agent fixes passed monitors while the data was wrong.

An agent that fixes a broken pipeline and then checks the same dashboard that raised the alarm is marking its own homework. At Conf42 Chaos Engineering 2026, Akshay Sharma, lead member of technical staff at Salesforce, showed what that costs: in his benchmark, "fifty-one harmful fixes out of fifty-five pass straight through as green."

## Why would a chaos engineer care?

Akshay started this talk as a feel-good story about agents that fix pipelines so nobody gets paged at 2:00 AM. He ran the experiment expecting to confirm it. Instead he found "a specific, repeatable way for an agent to make a pipeline quietly worse while every monitor you have says everything is fine."

His framing is a chaos engineer's: we don't trust a system because its dashboard is green, so we go find out whether green means healthy. An agent that causes a change and then reads the same dashboard to decide whether it worked is the architecture most self-healing demos ship.

## The benchmark

PipeMend is an open benchmark of 64 broken pipelines: raw tables, a few silver transforms and gold aggregates, kept deliberately small, watched by ten production-style monitors (null spikes, row-count drops, duplicate keys, stale partitions). The agent gets what an on-call engineer would be paged with: the symptom, the current SQL, profiles, sample rows and change notes. A separate oracle rebuilds every table from known clean data and diffs it against the agent's output. The oracle never monitors anything, and it is the only judge that counts.

He ran it twice: a discovery run on 64 cases, then a confirmation run on 96 new cases with fresh seeds, with seven predictions committed to the repo before any model saw them. One prediction did not hold, and he shows it rather than drop it.

## Context in, safe fixes out

With the context a good on-call engineer wants (what changed, when and why), Sonnet and Opus both land around 97 percent. Across more than 1,200 fixes with full context, he reports not one harmful one.

Then the context quietly disappears, as it does when logs roll off and tickets close. One duplicate-transaction incident came with a one-line note that part of the delivery was resent during a recalculation. Every model escalated to a human, because the correct amount isn't knowable. Remove that note, change nothing else, and the two stronger models picked a row "every single time", 40 for 40. His line: "A confident guess is just a coin flip wearing a suit."

## Three findings worth stealing

- **The detecting monitor is not a safe verifier.** The duplicate-key check goes quiet the moment one row disappears, whether or not it was the right one. A fix that only passes the monitor, he says, is a hypothesis rather than a result.
- **Self-reported confidence doesn't transfer.** A cutoff tuned on the discovery run looked great there; on the confirmation run it let 12 of 15 unsafe fixes through.
- **Better evidence beats a bigger model.** Swapping Haiku for Opus changed nothing. A few lines describing the shape of the conflicting rows took failures from 40 of 40 to 0 of 30.

## Try it yourself

The whole benchmark runs on an in-memory DuckDB database, with no cloud account to provision. He puts the API bill for every model across both runs at a little under sixty dollars, and every prompt and response is in the public repo. Two open-source tools came out of it: PipeVerify, a read-only check of three SELECT statements that asks whether a change left the data right, and DataRanger, a detect-fix-verify loop whose verify step is never the monitor that raised the incident.

## Who should watch

Anyone building or buying agentic remediation, and anyone whose definition of done is the alert stopped firing". Pair it with [Madhu Chenna's talk on failure modes of autonomous operations agents](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations) and [Nishant Kumar Thakur and Aishwarya Mathuria on breaking isolated subagents](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius).

[Watch Akshay's talk](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors), or see the [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026) event page.

[Watch the talk on YouTube](https://youtu.be/WCo-VsOpZ3Y).

## Watch the talk

[Your Monitors Approved Every Bad Fix: What Happened When AI Agents Repaired 64 Broken Pipelines](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
