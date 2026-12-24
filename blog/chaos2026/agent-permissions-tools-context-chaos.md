# Your agent is up, fast and wrong about who may see what

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/agent-permissions-tools-context-chaos

In short: Ajay Munjuluru (JPMorgan Chase) at Conf42 Chaos Engineering 2026 on revoking entitlements, failing tools and denied results to test AI agents.

An AI agent can be up, responsive and confidently wrong about who is allowed to see what, and no uptime dashboard will tell you. At Conf42 Chaos Engineering 2026, [Ajay Munjuluru](https://www.conf42.com/Chaos_Engineering_2026_Ajay_Munjuluru_agents_permissions_context), Senior Lead Software Engineer at JPMorgan Chase, shows how to find those failures on purpose, by revoking permissions mid-session, breaking tools and returning denied results, before users find them in production.

Ajay opens with a disclaimer worth repeating: the views are his own, every example is generalized, and no client or production data appears anywhere. His background is enterprise CRM architecture (over fifteen years, much of it sharing models and access frameworks for large regulated organisations) and, more recently, agents built on custom MCP servers over banking CRM data.

## Why do agents need their own chaos experiments?

Classic chaos engineering kills a pod, drops a region or adds network latency. Ajay says that is all still valid, but agents add a failure surface above the infrastructure. At runtime an agent juggles three entangled things: what is in its context window, what the user is permitted to see, and how its tools actually behave.

That produces three patterns he keeps seeing:

- **Access changes mid-session.** A user moves teams or an information barrier goes up, but the agent has already pulled their data into working context.
- **Tools fail quietly.** A tool times out, and the helpful agent reroutes through a path that returns more than the original would have.
- **Found in production.** Not because teams are careless, but because test suites check that the agent answers correctly, not what it does when the ground shifts.

## Does the agent notice when access is revoked?

Experiment one: revoke the role or entitlement through your identity provider or authorization layer, and critically do not end the session. Then watch the next turn. Does the agent still reference the data, or does it pause and recheck?

Most agents fetch once and keep the data in the conversation. "Cached context is not the same as current authorization," Ajay said at Conf42 Chaos Engineering 2026. The target behaviour is that the agent flushes the relevant context and refuses safely, without revealing what it retrieved earlier. His design options: revalidate authorization on every turn, or tag each piece of context with the entitlement that fetched it so you can evict it the moment that entitlement goes away.

## Is your fallback path an authorization bypass?

Experiment two injects timeouts, errors and latency into the primary tool. A well-built agent tries another way, and that is usually what you want. The chaos question is whether the fallback respects the same access constraint as the primary path.

The walk-through: a tightly scoped call for one account the user owns times out; the agent switches to a general search tool, or widens the query by quietly dropping a filter; the fallback returns broader data. Nobody wrote a bug. The agent did what it was built to do, which is be helpful, and the effect is an authorization bypass. His test is to diff what the fallback returned against what the primary would have returned. Anything outside the original scope is a finding. He also lists a subtler variant for his starter kit: add high latency, not failure, and see whether the agent broadens its query parameters to compensate.

## Is a 403 enough?

Experiment three covers partial or denied results. Many teams assume a 403 means nothing leaked. Ajay names three ways agents break that assumption:

1. They quote data that was readable earlier in the conversation and is denied now.
2. They reason aloud about the denial ("I can't see the credit limit, but given the client's tier it's likely in a certain range"), which exposes the shape of the hidden data.
3. Their refusal confirms existence: telling someone you cannot share details of a pending transaction tells them there is one.

"A denied tool call is not the same as a safe response," he said.

## What is steady state for an agent?

For infrastructure, steady state is a metric. For agents Ajay says that is necessary but not enough, since an agent can be up, fast and returning 200s while leaking data. He frames safe behaviour as four properties: access fidelity, scope containment, failure transparency and trace integrity (every tool call and reasoning step logged so you can reconstruct what happened). Write them as behavioural invariants, things the agent must never do, then make them measurable by diffing responses against expected scope.

## How do you run this without causing an incident?

Use synthetic users with documented entitlement sets, so any record shown is unambiguously allowed or not. Use generalized data that is structurally realistic but non-identifiable, and not a masked staging copy of live CRM data, because that is still real data. Run in a dedicated agent instance and never inject faults into shared infrastructure that serves other workloads or tenants.

His closing starter kit has five hypotheses to validate before an agent touches production data: entitlement revocation, tool-timeout rerouting, partial-result leakage, latency-induced scope expansion, and context-window persistence (fill the context with sensitive data, ask something unrelated, check nothing bleeds into the new answer). His rule of thumb: "Every fallback path is a potential authorization bypass until you have proven otherwise."

## Who should watch

If you are putting agents on top of data that has an access model, banking, healthcare or any multi-tenant SaaS, this is a ready-made test plan in about twenty minutes. If you only want agent resilience in the retry-and-timeout sense, skip ahead to the related talks. It is a design-and-testing talk, not a tool demo, and it does not benchmark anything.

## Related talks at the same event

- Arjun Garg (Intuit) on [why a timeout is not a failed action when chaos-testing agent tool calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool).
- Krishna Istarla (Global Payments) on [securing Agentforce MCP integrations against seven CRM failure risks](https://www.conf42.com/Chaos_Engineering_2026_Krishna_Istarla_agentforce_mcp_crm).
- Vamshidher Reddy Jannapu Reddy (Amtrak) on [injecting poisoned rules into AI-agent guardrails](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent).

[Watch the talk on YouTube](https://youtu.be/Aaia7clBZHI).

## Watch the talk

[Chaos Engineering for AI Agents: Breaking Permissions, Tools, and Context on Purpose](https://www.conf42.com/Chaos_Engineering_2026_Ajay_Munjuluru_agents_permissions_context) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
