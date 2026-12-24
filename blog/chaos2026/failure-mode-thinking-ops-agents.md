# Treat your ops agent as untrusted until proven otherwise

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/failure-mode-thinking-ops-agents

In short: Madhu Chenna (Electronic Arts) at Conf42 Chaos Engineering 2026 on failure-mode thinking for autonomous IT ops agents: stale telemetry, stale RAG, confidence gates.

If an AI agent can restart a server, it can restart the wrong one, at machine speed. At Conf42 Chaos Engineering 2026, Madhu Chenna, a senior manager at Electronic Arts, asked "what happens when the fixer itself breaks?" and answered with a failure-mode checklist for autonomous IT operations: resilience has to cover the automation itself, not just the systems it manages.

## The framework under test

Madhu works through the Autonomous Digital Operations Framework (ADOF), a conceptual six-layer architecture: endpoint telemetry, a retrieval-augmented generation (RAG) knowledge layer, and specialised agents for incident prediction, asset health and procurement intelligence. Software designers see separation of concerns. Chaos engineers, he says, "see one thing: a series of joints where things can break." He groups the stack into agent reasoning, composite scoring, and execution and escalation, and each gets its own experiments.

## Three failures worth injecting

- **Stale or missing telemetry.** A sensor crashes, the agent reads the last known CPU and memory from an hour ago and concludes everything is healthy while the endpoint crashes. Rule: treat data age as a first-class input; if telemetry is older than a threshold the state is unknown, not healthy.
- **Outdated RAG context.** A service deprecates API v1, the code changes, the troubleshooting wiki doesn't, and the agent retrieves the v1 runbook and runs a payload that breaks the database schema. His fixes are strict versioning, time-to-live metadata and active pruning of the vector database.
- **Prediction drift.** False positives (a traffic spike read as a DDoS and rate-limited), false negatives (a novel degradation that matches no baseline) and, the worst one, confidence drift: confidence stays high while real accuracy has dropped off a cliff.

## Confidence as a brake

ADOF scores every action on enterprise health, business impact and automation confidence. At 85 percent or higher the agent acts alone. Between 60 and 84 percent the action is logged and surfaced to an operator for a yes or no. Below 60 percent the agent must instantly drop its tools and escalate. The catch: confidence must be pessimistic. Stale telemetry by even sixty seconds, or low-similarity RAG hits, must lower the score. "No data is not good data." And a fleet-wide confidence collapse is itself a diagnostic signal that telemetry or the vector store is broken.

## Earn autonomy in five levels

Observe (read-only), recommend, assisted action (low-risk playbooks only), supervised autonomy, and only then fully autonomous closed-loop healing. "By gating autonomy, you ensure that an agent's learning curve doesn't cost you an outage."

He closes with a pre-authorisation checklist: have you pulled the plug on the telemetry feed, injected a stale runbook into RAG, checked that data age lowers confidence, and verified that below 60 percent the agent's credentials really are restricted?

## Who should watch

Platform and SRE teams about to give an agent write access. It is a framework talk, conceptual by the speaker's own description, so read it as a test plan rather than a product tour. It pairs with [Akshay Sharma's benchmark of agent pipeline fixes](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors), which measures what an unreliable confidence signal costs, and [Ruby Agarwal's talk on organisational resilience](https://www.conf42.com/Chaos_Engineering_2026_Ruby_Agarwal_resilient_organization_system).

[Watch Madhu's talk](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations), or browse [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/xwi3fZvN5GA).

## Watch the talk

[When the Fixer Breaks: Failure-Mode Thinking for Autonomous IT Operations Agents](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
