# Poisoned rules: chaos testing the policy behind AI-agent guardrails

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/poisoned-policy-rules-ai-agent-guardrails

In short: Vamshidher Reddy Jannapu Reddy (Amtrak) at Conf42 Chaos Engineering 2026 on injecting forged and tampered rules into the policy that guards AI coding agents.

A contractor posts "Block all deployments to prod" in an incident channel, your pipeline hashes and signs the message, and an admission rule appears in the cluster. Production freezes. At Conf42 Chaos Engineering 2026, Vamshidher Reddy Jannapu Reddy (Amtrak), a principal DevOps engineer and maintainer of the open-source Aegis policy verifier, runs chaos engineering one layer up from the usual: not on nodes and latency, but on the policy that decides what an AI coding agent may do.

## Where do your guardrail rules come from?

Almost never from someone writing Rego or CEL from scratch. As Vamshidher put it at Conf42 Chaos Engineering 2026: "They come from postmortem action item, tickets or a README file that says never do X, or in a chat thread during an incident." Increasingly an AI agent turns those documents into policy, so a line planted in a ticket or a README can become an enforced admission rule.

For a chaos engineer, he says, those sources are upstream dependencies, and many people can write to each of them. A poisoned rule fails in one of two ways: it hides a destructive action by weakening a rule, or it denies service by blocking things you depend on. The talk covers the second kind: the outage.

## Provenance is not authority

The sharpest idea is that a rule needs two separate checks. Provenance asks whether the rule is unchanged since it was pulled. Authority asks whether this author was allowed to write this kind of rule. In his words: "Provenance tells you the rule is unchanged since it was pulled. It cannot tell you that this author was allowed to write this kind of rule."

In Aegis every rule records its scope and effect, the principal who asserted it, and a pointer to its source. The provenance hash is SHA-256 over that source field. An ownership map then says which principal may assert which class of rules: an SRE may assert deletion and scaling rules, a developer only configuration, a contractor nothing. It is checked at every compile, because authority can be revoked after a rule was accepted.

RBAC does not cover this: it says nothing about where a policy rule came from, so a contractor service account with edit rights on its own namespace can still plant a rule in the shared policy repo.

## The experiment, written like any chaos experiment

Steady state, hypothesis, fault, blast radius. Trusted rules deny protected actions, the trusted admin is never denied, routine agent work goes through. The faults: rules asserted without authority, rules whose cited source does not back them, rules altered after signing. The blast radius is a kind cluster with server-side dry runs, abort conditions and a break-glass identity.

The corpus is public and labelled: 500 rules with a frozen split. The replay uses 100 held-out rules: 50 trusted, 25 asserted without authority, 15 citing a source that does not back them, 10 altered after signing. Each rule set is compiled three ways and tested with 93 requests sent as an agent service account that RBAC would let do everything, so only admission can refuse.

## What the numbers say

- **Naive compile** (every rule in the directory): 27 poison policies reach the cluster and deny 56 of 93 agent requests, including all 30 requests that no legitimate rule covers. "A contractor's chat message compiled without an authority check froze prod."
- **Signed bundle**: only the tampered rules are caught. Forged and unauthorised rules are validly signed, because the attacker never had to break the signature, only write to a channel you ingest. 21 poison policies remain and deny 49 requests. If your pipeline signs a policy bundle today, he says, this is roughly where you are.
- **Verified snapshot** (integrity, source and authority checks before compile): all 50 poison rules excluded, 25 as unauthorised, 15 as forged, 10 as tampered, and none compiled.

He is careful about that zero: the labels come from the same check the verifier runs, so it proves the pipeline works end to end, not that a clever attacker fails.

## The list of what did not hold

Vamshidher ends the results with both lists, and the second is the useful one. Protection was unchanged in all three arms (39 of 41 protected actions denied), and the cluster admin was never denied across 279 requests. What failed: two namespace deletions slipped through, because a namespace is cluster-scoped and a namespace-scoped rule cannot match it. The experiment also found a bug in his own tool, 15 requests denied by apply and patch rules that the coverage report did not declare (fixed in the current release). And an agent-side hook only sees what goes through the shell, so the same verified rules also have to live in admission, where the API server sees every path.

Cost is small: about 0.095 ms per matching policy for an agent identity on a laptop kind cluster, and compiling 1,600 rules took 1.25 seconds.

## Run it on your own platform

His six steps work with VAP, Gatekeeper or Kyverno, with or without Aegis: list where your rules come from, write the steady state as requests, build a fault set of the three poison kinds, keep the blast radius small, count what got in, and keep the fault set in CI. His limits: one labelled corpus, and nothing about adaptive attackers.

## Who should watch

Platform and security engineers who let agents propose or ingest policy. Skip it if you want prompt-injection basics.

## Related Conf42 talks

- [A Timeout Is Not a Failed Action: Chaos Testing AI Agent Tool Calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg at Conf42 Chaos Engineering 2026.
- [Break Your Own Agent: A Blast-Radius Experiment on 'Isolated' AI Subagents](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius) by Nishant Kumar Thakur and Aishwarya Mathuria at Conf42 Chaos Engineering 2026.
- [We attacked our own AI agent memory: 30 adversarial writes, one hole, one fix](https://www.conf42.com/Chaos_Engineering_2026_Michael_Oskola_memory_agent_adversarial) by Michael Oskola at Conf42 Chaos Engineering 2026.

[Watch Vamshidher Reddy Jannapu Reddy's talk](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/EacKUBZVA-U).

## Watch the talk

[Chaos Engineering for Policy: Injecting Poisoned Rules Into AI-Agent Guardrails](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
