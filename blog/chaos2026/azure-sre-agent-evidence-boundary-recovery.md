# Azure SRE Agent: evidence before action, recovery before closure

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/azure-sre-agent-evidence-boundary-recovery

In short: Peter De Tender (Microsoft) at Conf42 Chaos Engineering 2026 on Azure SRE Agent as an investigate-act-verify loop, with a live outage demo.

At 3am the hard part is rarely typing the fix. It is knowing which command is justified, finding the evidence, and confirming the service really recovered. At Conf42 Chaos Engineering 2026, Peter De Tender, a senior content developer at Microsoft in Redmond, presents Azure SRE Agent as a teammate that investigates, acts within the permissions you grant, and helps verify the outcome. This is a vendor talk about a Microsoft product, and he is open about its limits.

## What is the agent, architecturally?

Peter calls it a managed loop, not a language model wired to a command line. Input starts or continues a thread, the reasoning runtime picks a tool, the tool runs in a separate sandbox, and the connected estate returns an observation that revises the hypothesis. It can be triggered by a person asking, by an incident matched to a response plan, or by a schedule. In Azure it is a resource of type microsoft.app/agents, with a user-assigned managed identity that you give role assignments, and the target still enforces RBAC.

His security framing is the most useful part. Isolation helps with untrusted code, but not with an authorised action that is simply wrong: a permitted restart can still interrupt a healthy service, and a connector can return misleading evidence. "A sentence in a prompt is not an authorization to go and check something on the target," he says. So permissions decide whether an identity can touch a resource, the run mode decides whether the workflow pauses for approval, and anything that must never happen belongs in the target's permissions or the tool, not in the instructions. His advice is to test one denied and one allowed action.

## What does an incident look like?

His sequence: establish impact and scope, collect evidence and test a hypothesis, propose or run a permitted response, then check the customer-facing signal and escalate if still unhealthy. A restart can succeed while requests keep failing, a rollback can finish while the queue grows, and a ticket update proves nothing to customers. A good handoff says what was checked, what is still uncertain and what the next operator needs. Extensions should be the smallest that does the job (a skill, a custom agent, an MCP connector), because nobody wants to debug an orchestration graph in the middle of an outage.

## What does the demo show?

A sample retail API on Azure (a web app, Application Insights, Cosmos DB) is flagged unhealthy, and browsing products returns nothing. Peter asks the agent to investigate the outage. It picks a built-in web-app-down skill, asks for authorisation per command with a low, medium or high risk label, and queries Azure Monitor with Kusto. It finds that the health, product and order APIs return HTTP 500, narrows it to identity, and concludes the default Azure credential cannot get a token from Cosmos DB. The proposed fix is to enable the web app's system-assigned identity, grant the RBAC permissions and re-check the endpoints, ending at HTTP 200 once approved. He then has it open a GitHub issue with the root cause, and shows an incident response plan that routes Azure Monitor HTTP 5xx alerts to a custom agent.

## Is there evidence it works?

He cites Microsoft's own figures from the March general availability announcement: more than 35,000 incidents mitigated internally and more than 20,000 engineering hours saved. He frames them as reported examples, not promises, and adds that fewer alerts is not the same as fewer missed incidents.

His three takeaways: evidence before action, enforcement outside the large language model, and recovery before closure. "Azure SRE Agent gives you a managed loop and a practical way to cut investigation toil, but your SRE team still owns the service."

## Who should watch

SREs on Azure weighing an agentic assistant for on-call, and anyone designing approval and identity boundaries for operations agents. Skip it if you are looking for a vendor-neutral comparison. A self-paced lab is linked at aka.ms/mslearn-devops (Agentic, then SRE Lab).

Related Conf42 talks: [You Build It, You Run It Is Dead](https://www.conf42.com/Chaos_Engineering_2026_Itamar_Knafo_agent_reliability_author) by Itamar Knafo of Dalton AI, [When the Fixer Breaks](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations) by Madhu Chenna of Electronic Arts, and [We let AI agents touch production](https://www.conf42.com/Chaos_Engineering_2026_Jose_Escrich_agents_production_platform) by Jose Escrich of WHAWIT.

[Watch Peter De Tender's talk](https://www.conf42.com/Chaos_Engineering_2026_Peter_De_Tender_azure_sre_agent) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

## Watch the talk

[How Azure SRE Agent supports your Chaos Engineering streams](https://www.conf42.com/Chaos_Engineering_2026_Peter_De_Tender_azure_sre_agent) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
