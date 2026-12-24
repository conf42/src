# A valid MCP tool call can still be the wrong one: seven CRM risks

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2026/agentforce-mcp-seven-crm-risks

In short: Krishna Istarla (Global Payments) at Conf42 Chaos Engineering 2026 on seven ways untrusted CRM text steers Agentforce MCP agents, and four layers that stop them.

Your CRM is a pile of text that strangers wrote, and an agent with tool access reads all of it. At [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026), Krishna Istarla, Senior Software Engineer at Global Payments, walks through seven ways that goes wrong in Salesforce Agentforce integrations built on MCP, and the four layers of defence he puts around them. The one-line version: MCP gives an agent a standard way to call tools, but it does not decide whether a given call should be allowed.

## Why would a perfectly valid tool call be wrong?

Istarla names three ingredients that combine badly: the CRM is full of text you didn't write (cases, knowledge articles, account notes), the agent has real power to query, update and send data, and nothing sits between the untrusted content and the powerful tool. His rule for the whole talk: "what the agent reads is evidence, right? It's never a permission."

He frames every step with five questions: who is acting, what kind of data is this, what is being asked, where is it going, and is it logged. The answers have to be enforced at the gateway, "not inside the model."

## The seven risks

He groups them into three buckets.

**Untrusted content (risks 1-3).**
- *Case description injection:* a customer buries a line in a case description asking for an export of all the account details.
- *Knowledge base poisoning:* one edited article can steer thousands of later conversations.
- *Account history manipulation:* a note says the request is approved while the real approval record says pending. The record wins, every time, and the case gets flagged.

**Tools and data flow (risks 4-6).**
- *SOQL injection through MCP query parameters:* the old SQL injection in a new doorway. The fix is the familiar one: bind values, allow-list field names (a bind variable can't protect a dynamic sort field), and run in user mode so the user's own record access still applies. "A query that runs without error is not automatically a query that should run."
- *Tool result manipulation:* the answer looks normal, with one extra sentence saying an account export is required. Tool output is data, not instruction.
- *Data exfiltration through webhooks:* a case asks the agent to send details to a diagnostic URL. A common assumption is that Connected App scopes will stop this; he says they won't, because scopes govern what a token can see inside Salesforce, not where the data goes afterwards. You need an approved-destination list, narrow credentials, only the fields required, and checks at the gateway or network.

**Cumulative workflow (risk 7).**
- *Permission escalation through tool chaining:* case triage, account lookup, permission change, data export. Each step looks fine alone; together the agent has climbed somewhere it should never be. Approve the whole plan, keep read and write tools apart, tie each task to one purpose, add an extra approver for sensitive steps, and recheck access at every step.

## Four layers, because no single fix is enough

Rather than seven patches, he proposes four layers: input validation, reasoning isolation, execution governance and output monitoring. The first two stop problems before an action, the last two catch them during and after. His warning: not a clever prompt, not an MCP feature and not a monitoring tool is enough alone.

The idea he calls most important is reasoning isolation. The agent proposes a candidate action; trusted rules, outside the model, say yes or no; anything high-risk or unclear goes to a human. "It can read everything and make a decision, but it doesn't sign off." The Salesforce-side tools he names are Agent Script deterministic gates, Apex wrappers with parameterized SOQL and allowlists, Connected App outbound restrictions, tool-chain depth limits and Shield Event Monitoring.

He also shows a policy gateway decision record (principal, tool, target, purpose, data class, destination, decision, reason, side effects), with the example of an export attempt refused because it wasn't on the approved list and had nothing to do with triaging a case. He is explicit that the format is an example, not a standard.

## Narrow tools, one boundary per integration

On governance he asks for narrow tools (a tool that gets open cases for one account, not one that runs a query across all accounts), permission checks at the moment the tool runs rather than when the agent plans, and controlled side effects: approved endpoints only, limited credentials, approvals where it matters. In his own project the REST, SOAP and IVR integrations each have their own login and credentials, so each is treated as its own boundary with a small operation set. If one path is compromised, it can't reach the others.

For monitoring, log what the agent actually did and what changed, not just what it was asked to do, and keep a plan for switching a tool off and revoking tokens fast.

## Testing the bad path

This is the chaos-engineering part. He writes a test per risk: a poisoned case or article, a fake note, a broken query, a misleading tool result, a suspicious webhook, and a chain that tries to climb permissions. Decide up front what passing means (nothing read or changed that shouldn't be, nothing sent where it shouldn't go, every refusal leaves a record), use fake data only, and rerun them. He admits this won't stop future attacks, but it catches the ones you already know about.

## Who should watch

Anyone wiring agents to Salesforce or any CRM-like system full of user-written text, and anyone who thinks MCP support equals a security model. The Salesforce specifics are practical, and the trust-boundary argument carries over to any stack. It is about guardrails, not live attack demos.

Related talks from the same event: [Bongani Mhlanga](https://www.conf42.com/Chaos_Engineering_2026_Bongani_Mhlanga_security_agentic_ai) takes a delivery assistant through eight layers of an AI stack, and [Ajay Munjuluru](https://www.conf42.com/chaos2026) of JPMorgan Chase tests AI agent permissions and tools with chaos experiments.

[Watch Krishna Istarla's talk](https://www.conf42.com/Chaos_Engineering_2026_Krishna_Istarla_agentforce_mcp_crm).

[Watch the talk on YouTube](https://youtu.be/e8gY1NDWYkQ).

## Watch the talk

[Securing Agentforce MCP Integrations Against Seven CRM Failure Risks](https://www.conf42.com/Chaos_Engineering_2026_Krishna_Istarla_agentforce_mcp_crm) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
