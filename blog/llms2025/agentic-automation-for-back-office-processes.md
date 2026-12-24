# People are the glue between apps, and agents want that job

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/agentic-automation-for-back-office-processes

In short: Manish Ballal, GenAI GTM lead at AWS, at Conf42 LLMs 2025 on agentic automation for invoices and claims, large action models, and why orchestration is the hard part.

In most large enterprises, the integration layer between dozens of applications that don't talk to each other is a person copying data from one screen to another. At Conf42 Large Language Models 2025, Manish Ballal, Global GTM Lead for Generative AI at AWS, argued that agentic automation, combining LLMs, action-taking models and existing automation under one orchestration layer, is the realistic way to take that work off people. He framed the talk as his personal view, not his employer's.

## The problem is white-collar plumbing

Ballal is specific about scope. He is not talking about factories but about processes like invoice handling, sales order processing, and claims in healthcare and insurance. Enterprises run productivity apps, ERPs, off-the-shelf and custom software, and the glue is staff stuck in repetitive work with no time to improve the process or talk to customers. His example: banks where hundreds of people do nothing but anti-money-laundering and know-your-customer checks.

The existing tools each cover a slice. RPA handles simple rule-based flows but is fragile with unstructured data and needs real infrastructure. API integration stalls on legacy apps that expose no APIs. Document processing, low-code platforms, data integration and classic ML each solve a piece.

## Brain and brawn

His mental model is easy to remember. An agent is an LLM as the brain, an orchestration layer taking input from a web app, chat or mobile, and tools to act with: portals, applications, knowledge bases, SaaS platforms, even user interaction. Then come large action models, the brawn, trained to act through interfaces such as browsers; he cites Anthropic's computer use and OpenAI's Operator.

The catch he points out: an action model can book you an Italian dinner in New York and Broadway tickets in a handful of steps, maybe asking a follow-up question. Ask it to run a 70- or 80-step business process and it struggles. A dinner booking that goes wrong is an anecdote; a claims process that goes wrong is an audit.

## Orchestration is the secret sauce

So the answer is not one more model but orchestration: combining action models, LLMs, document processing, API integration and low-code tools into one managed process. The business user, he stresses, does not care which technology runs. They care about the outcome, transparency into where a work item is, and the right metrics.

To size the prize he cites McKinsey's estimate of $2.6 to $4.4 trillion in value from generative AI, and US healthcare spending of about $4 trillion, of which he puts around $1 trillion down to inefficient processes.

## The four non-negotiables

His closing challenges for developers are the useful checklist:

- **Orchestration** of many services into a transparent, measurable process.
- **Governance and guardrails.** Would you accept 90% accuracy on the process that computes your monthly paycheck? Deterministic processes need auditability and responsible AI built in.
- **Human in the loop** for edge cases, because LLMs hallucinate.
- **Change management.** Archaic governance and security policies won't fit, and organisations need to get used to working alongside digital employees.

## Who should watch

Architects and engineering leads being asked to "add agents" to back-office operations, and anyone who needs a clear vocabulary for the business side. It's a strategy talk with no code; it frames the problem rather than showing an implementation.

## Related Conf42 talks

- [When AI Automation Goes Wrong: Real-World MLOps Lessons from Warehouse Deployment Disasters](https://www.conf42.com/MLOps_2025_Shubham_Beldar_when_ai_automation) by Shubham Beldar (Symbotic) at Conf42 MLOps 2025.
- [Bridging Legacy and Modern Systems: RPA-Driven Automation in Salesforce Ecosystems](https://www.conf42.com/Platform_Engineering_2025_Uday_Bheemarpu_salesforce_rpa_ecosystems) by Uday Bheemarpu (Clean Earth) at Conf42 Platform Engineering 2025.
- [A Unified Readiness Framework for Mission-Critical AI Agents and Autonomous Platforms](https://www.conf42.com/AI_Agents_2026_Shubham_Sharma_readiness_platform_enterprise) by Shubham Sharma (Microsoft) at Conf42 AI Agents 2026.

[Watch Manish Ballal's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Manish_Ballal_automation_process_operations)

[Watch the talk on YouTube](https://youtu.be/mTMknZfNzlA).

## Watch the talk

[Agentic Automation - How it will change the world of business process operations?](https://www.conf42.com/Large_Language_Models_LLMs_2025_Manish_Ballal_automation_process_operations) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
