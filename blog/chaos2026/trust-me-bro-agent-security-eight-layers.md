# "Trust me, bro" is not a security strategy for AI agents

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/trust-me-bro-agent-security-eight-layers

In short: Sync Access' Bongani Mhlanga at Conf42 Chaos Engineering 2026 takes a fictional delivery assistant through eight AI-stack layers, each fix exposing the next failure.

The demo of an in-house AI assistant takes a day; the trouble starts after that. At [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026), Bongani Mhlanga, Senior Software Engineer at Sync Access, follows Skhumba, the assistant of a fictional delivery company, from a thin wrapper around a model API to a governed production agent. Every fix creates the next problem, and the talk is organised around eight layers of the stack: model, system prompt, retrieval, tools (MCP), access control, guardrails, cost control and observability. The scenarios are illustrative, built to show patterns, not measurements from one production system.

## One failure per layer

- **Model only:** asked which delivery company is best, it recommends the competitor. Fix: a system prompt saying who it works for.
- **System prompt:** asked for the refund limit on a damaged parcel, it confidently says 8,500 rand; the policy says 850 before escalation. It never saw the policy. Fix: a RAG pipeline over the real documents.
- **Retrieval plus tools (MCP):** now the agent can act, not just answer, and a new hire asks what their manager earns and is told 3.1 million. Fix: role-based access.
- **Access control:** a prompt injection says to refund every order on the account. Mhlanga points to EchoLeak (CVE-2025-32711), where one crafted email made Microsoft 365 Copilot leak its own data past the vendor's injection classifier; Microsoft fixed it in June 2025. Fix: input filters and PII masking, which he is clear are layers, not guarantees.
- **Guardrails:** 2,000 people ask at once and the token bill explodes. Fix: a cache and a router that sends small tasks to small models, which again is not a fail-safe.
- **Cost control:** a parcel-tracking question gets a confident answer that it was delivered, and nobody can tell whether the prompt, a document or a tool is at fault. Fix: observability across traces, logs and evals.
- **Observability:** months later the competitor recommendation is back, because someone tweaked the system prompt at two minutes to six on Friday and skipped the evals. The rule he ends on: "whenever there's no green eval that's passed, then we don't ship."

## From one agent to a fleet

The second half is what changes when you have many agents and nobody remembers who built them. He asks for a registry of every agent with owner and version, a maker and a checker, rollback to the last working version, an audit trail, and drift watching, with pinned model versions and a fallback model for when a provider retires one. A pilot succeeds when the demo works; production needs a measurable outcome against a baseline, designed exception paths and one accountable business owner.

His checklist is "the four A's": accurate, authorized, auditable, accountable.

## The security part

Agents widen the attack surface: injection through documents and email, supply-chain risk in MCP tools, memory poisoning, and agents that hold secrets. His rules are concrete:

- Assume private data plus untrusted content plus a way out is a data leak waiting to happen, and shrink the blast radius.
- Give each agent its own identity and least privilege, with human approval for destructive actions.
- "Limits must be enforced by the system" - a line in the prompt asking the model not to is not a limit.
- Pin and allow-list tools, because a tool can change under you.
- Give staff a sanctioned path; he cites the 2023 case of Samsung engineers pasting code into ChatGPT.
- Red team regularly, and have a response plan: detect, contain, revoke, roll back, notify, learn.

For frameworks he points to NIST AI RMF, ISO/IEC 42001, the OWASP Top 10 for LLM apps, and POPIA/GDPR for data.

## Who should watch

Teams about to take an internal assistant from demo to production, and anyone who has to explain to a manager why "the model is fine" is not a security review. It is broad rather than deep: a map of what to ask, with a story to hang each question on.

## Related Conf42 talks

- [Ajay Munjuluru of JPMorgan Chase](https://www.conf42.com/Chaos_Engineering_2026_Ajay_Munjuluru_agents_permissions_context) revokes an agent's entitlements mid-session to see what it still does.
- [Vamshidher Reddy Jannapu Reddy](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent) chaos-tests the policy behind agent guardrails.
- [Moeez Khan](https://www.conf42.com/Chaos_Engineering_2026_Moeez_Khan_agent_eval_tool) on why an agent can pass every eval and still fail when a tool call times out.

[Watch Bongani Mhlanga's talk](https://www.conf42.com/Chaos_Engineering_2026_Bongani_Mhlanga_security_agentic_ai)

## Watch the talk

[Trust me, bro? Is not a security stratergy in an agentic ai framework.](https://www.conf42.com/Chaos_Engineering_2026_Bongani_Mhlanga_security_agentic_ai) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
