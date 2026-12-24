# When agents ship faster than you can review, prove it with chaos

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/harness-agents-ship-faster-than-review

In short: Uma Mukkara (Harness) at Conf42 Chaos Engineering 2026 on six practices for resilience testing when the developer is an agent - predict, prove, gate.

The old safety net was a human reading every change, and agents have put holes in it. At Conf42 Chaos Engineering 2026, Uma Mukkara, Head of Resilience Testing at Harness and co-creator of LitmusChaos, argued that if you can't review more, you have to prove more: predict the risk, rank it, prove it with an experiment, and gate the release on the evidence. His shorthand for the whole talk is "predict, prove, gate".

## Three questions that set the scene

Uma opens with three yes/no questions. Does an AI agent write or change code in your team? Does a human review every line before it merges? Have you tested what your system does when the model endpoint gets slow? His bet is that most people answer yes, no, no, and the rest of the keynote is what to do about that.

## Is the problem really the code?

Uma cites survey figures: 82% of respondents had a production failure caused by code in the last six months, 62% said AI-generated code ships without review, and 35% said it reaches production before the team fully understands it. His point is that the bottleneck has moved downstream, to review and testing, and the gap shows up in production.

He also notes that the two big outages he mentions, a Microsoft 365 outage in November and a US traffic incident around the same time, were caused by a change, not an attack. Without guardrails, load just moves to the next service until everything falls over. With guardrails (discard some requests instead of shifting the load), a system degrades partially instead of collapsing. That is exactly what you want a test to confirm before release.

## What are the six practices?

1. **Start from risk.** Use agents to scan five low-impact sources, none of which require touching production: pipeline metadata, the code, incident databases, observability data and deployment configuration. Typical findings are a single replica, no pod disruption budget, missing health probes, no circuit breaker. Then rank them.
2. **Write experiments as hypotheses with probes.** In Uma's words, "every experiment is a hypothesis with a probe": define the steady state, inject a fault, check whether the steady state held. A predicted risk is only a suspicion until an experiment confirms or clears it.
3. **Let agents draft, humans own policy.** Agents can scan, rank, suggest fixes, generate experiments and analyse results, while people own which environments may be tested, the blast radius, time windows, approvals and permissions. Suppressions are allowed, but they expire.
4. **Gate every environment, not just the last hop.** Unit and functional tests early, resilience tests in QA, and the accumulated risk profile before production. Expired suppressions turn into a roadmap for the next quarter.
5. **Chaos-test the agents themselves.** The system under test now includes the agent. Kill or slow the model endpoint and check that a timeout and a fallback model kick in rather than endless retries and a climbing bill. The nastier case is an agent that looks healthy (no errors, good latency) while telling a customer that a refund is possible after forty days when the policy says thirty. Uma's answer is probes for agent behaviour: does it touch the right sources, call only approved tools, stay in its token budget, match its output contract, and not drift?
6. **Treat beliefs as expiring.** "The checkout survives the loss of one payment pod" was true two releases ago. The gate should re-check the beliefs that matter on every release, and block when they've expired.

## Habits to retire

Uma's list of old habits: game days as the whole practice, fault lists not tied to a risk, production-first testing, trusting a model's own explanation, suppressions that never expire, and counting experiments run instead of risks removed. His suggested Monday morning is modest: take one pipeline, find its resilience risks, prove a few, put a gate on it, and add behavioural probes and a blast-radius policy for your agents.

## Who should watch

Platform, SRE and QA people whose teams already merge agent-written code and are wondering what replaces the reviewer. It's a practice list rather than a deep demo, and the last few minutes show Harness's resilience testing product, which Uma says covers predicting, proving (chaos, load or DR testing), reports, suppressions and gates, with a free plan available. If you came for hands-on fault injection, pair it with the agent-focused talks below.

Related talks from the same event: [A Timeout Is Not a Failed Action](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg (Intuit), [Chaos Engineering for AI Agents](https://www.conf42.com/Chaos_Engineering_2026_Ajay_Munjuluru_agents_permissions_context) by Ajay Munjuluru (JPMorgan Chase), and [Chaos Engineering for Policy](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent) by Vamshidher Reddy Jannapu Reddy (Amtrak).

[Watch Uma Mukkara's talk](https://www.conf42.com/Chaos_Engineering_2026_Uma_Mukkara_chaos_shipping_agents) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

## From Harness

Uma closes by pointing at Harness resilience testing, built around the same predict, prove, gate principle, with gating that works for Harness pipelines and other deployment pipelines.

- Harness: [harness.io](https://www.harness.io/)

[Watch the talk on YouTube](https://youtu.be/WDppQO0G7XQ).

## Watch the talk

[The Agent Ships Faster Than You Can Review: Chaos Engineering Best Practices for Agentic Developers](https://www.conf42.com/Chaos_Engineering_2026_Uma_Mukkara_chaos_shipping_agents) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
