# AI advises, policy authorizes, a human reopens the store

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/agentic-self-healing-retail-reopen-gate

In short: Kishore Chandra Rajapudi (7-Eleven) at Conf42 Chaos Engineering 2026 on a proposed retail agent where policy limits containment and humans reopen.

An alert that clears has not told you checkout works again. At Conf42 Chaos Engineering 2026, Kishore Chandra Rajapudi, a senior software engineer at 7-Eleven, presents a proposed architecture for self-healing retail systems where an AI agent interprets evidence, a separate policy engine decides what is allowed, and a human starts the reopening. His one-line summary of the split: "AI advises. Policy authorizes. Human controlled reopening."

Worth stating up front: this is a design he proposes and explains how he would test, not a production war story, and the talk gives no incident numbers.

## What breaks when a checkout half-works?

He opens with a customer whose payment request times out while the order sits pending. Several services still look healthy, and the customer has no answer. A retail transaction crosses ordering, payment, inventory and often loyalty and delivery, and one failing dependency can block the whole journey while everything else is green. Add fragmented evidence (one dashboard for timeouts, another for delayed events, a support ticket saying checkout fails) and a recovery gap, where an alert clears because traffic dropped or a store stopped accepting orders.

## Who is allowed to do what?

The architecture has an agent that builds a candidate explanation and a recommendation, including what it observed and what it is unsure about. That goes to a policy engine, a separate enforcement component that checks permissions, scope and conditions. An operations workflow carries out the approved steps, and a durable incident record keeps evidence, decisions and outcomes so the workflow can resume after an interruption.

The word autonomous is narrow here. The model has no general authority over retail systems and gets no unrestricted credentials. Guardrails live outside the model: "Instructions in a prompt are not a substitute for authorized checks at the point where an action executes." Observation, recommendation, containment and reopening hold separate permissions.

## What does containment look like?

The example action is temporarily disabling new digital orders at one affected store. Before it runs, the policy checks that the incident is active, the evidence holds, and both store and action are explicitly permitted. Duplicate incident events must not trigger a second disablement. If one update succeeds and another fails, the workflow records the partial result, reconciles it and alerts the operator. And it is only containment: pending payments and inventory reservations still need attention.

## Why must a human reopen the store?

Because quiet can lie. He puts it this way: "A quiet dashboard can simply mean there is no traffic left to fail." An authorized operator initiates recovery, with role-based access and an approval tied to the incident, and the system then enforces a gate with four checks:

- **Dependency health**, on the integrations the transaction path needs, not just process health.
- **A representative transaction** through an approved method with controlled side effects.
- **State consistency.** As he notes, "a payment timeout does not tell us whether the provider processed the payment", so the real outcome has to be established before retrying or cancelling.
- **An observation window**, since one brief success proves little.

If any check fails, the store stays contained and the operator sees why.

## How would he chaos-test it?

With a hypothesis first: a sustained dependency failure on one test store triggers only the permitted containment, and orders stay off until a human starts recovery and every check passes. Stop conditions and scope come before injection, in a controlled environment. The planned cases: a transient error that should not meet a "sustained failure" policy, duplicate events, stale signals, permission denial, a disablement interrupted halfway then restarted, and a reopen attempt while a check still fails. He would measure unnecessary containment, duplicate side effects, incomplete recovery checks and audit completeness. Predictive detection, cross-store correlation and digital twins come later, after the core controls hold.

## Who should watch

Platform and SRE people being asked to put an agent near production remediation, and anyone designing the approval and idempotency story around one. Skip it if you want benchmarks or a live demo; it is a clear architecture walkthrough.

## Related talks at Conf42 Chaos Engineering 2026

- [Arjun Garg (Intuit) on chaos testing AI agent tool calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool), where a timeout is not the same as a failed action.
- [Meher Bhaskar Madiraju (Walmart Global Tech) on agent incident stories and recovery patterns](https://www.conf42.com/Chaos_Engineering_2026_Meher_Bhaskar_Madiraju_agents_incident_recovery), the production-side view of agents failing.

[Watch Kishore Chandra Rajapudi's talk](https://www.conf42.com/Chaos_Engineering_2026_Kishore_Chandra_Rajapudi_retail_agentic_recovery), part of [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/zWEah11Tf_E).

## Watch the talk

[Engineering Self-Healing Retail Systems with Agentic AI and Failure Recovery](https://www.conf42.com/Chaos_Engineering_2026_Kishore_Chandra_Rajapudi_retail_agentic_recovery) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
