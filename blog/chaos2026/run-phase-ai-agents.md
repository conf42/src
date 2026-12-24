# Deployed is not live: the run phase is where AI agents stall

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/run-phase-ai-agents

In short: Jaroslav Pantsjoha (Nearform) at Conf42 Chaos Engineering 2026 on who owns an AI agent after the demo, from budgets and identity to EvalOps and handover

Building an impressive agent demo is the easy part now. At Conf42 Chaos Engineering 2026, [Jaroslav Pantsjoha](https://www.conf42.com/Chaos_Engineering_2026_Jaroslav_Pantsjoha_agents_ai_run), technical director at Nearform, argues that the bottleneck has moved to the run phase: who owns an agent in production, what it may touch, what it costs when it surprises you, and who can tell whether it is still doing the right thing. This is a people-and-process talk, with a platform shape at the end, not a tooling demo.

## What actually stalls between the demo and production?

Pantsjoha, a Google Developer Expert and author of the book "Building the Agentic Enterprise", says 2025 was full of proofs of concept and accelerators, and that going from idea to production still takes about twelve months. In his telling that is mostly not about the model: "the model is a commodity now". It is about whether the organisation learns to trust the system, with governance and policies for when things inevitably go wrong. He cites a figure that 42% of systems pass sign-off and about half of those then fail at some point.

He lists the questions agents change: who is accountable now that the expertise is embodied in an agentic workflow, whether identity still tracks who did what when an agent sits in the middle, how you know a non-deterministic workflow follows its path, and how you organise operations around all of it.

## What goes wrong in production?

- **Runaway cost.** A prototype session might cost a dollar, but a truly agentic system can pursue goals you did not foresee, and the surprise bill can be $1,000 or $10,000 a month. Is that a runaway loop, or an adoption success that grew from 10 journeys to 10,000? Users also repurpose tools: his example is a customer-service workflow being used to generate test code.
- **Lost knowledge.** Agents can collapse a 20-step process into three, but if you reorganise the 20 people who ran it down to five, who is the domain expert and what is plan B?
- **Unclear owners.** With platform-as-a-service you knew where to point. Now the people who built the system may not maintain it, and the people running it may not know the business logic.
- **Over-broad access.** A tool connector can read more files than it needs, and a customer chatbot told to "ignore your previous instructions" is a security problem and a scope problem.

## What does the run phase need?

His answer is an operating model. Choose the route first (adopt SaaS, combine it with shared controls, or build a platform), then name the team that builds and the team that runs. The shared agent platform he sketches has identity (he mentions SPIFFE-style identity), an agent gateway for tracing, policy checks, prompt-injection and data-loss checks, an agent registry that works like a container registry for approved tools and skills, orchestration, and governed context and memory. "Every layer will need an owner."

Two specifics worth stealing. For identity, an agent acting for a user can use delegated access that logs the user, but an agent pursuing its own goals should get its own identity with short-lived tokens, "so you can track effectively which agent did what when", and your SIEM team will thank you. And keep an accountable human in the loop for key business or risk decisions: "agents are not accountable. They're not even aligned to you."

He adds the new role to the classic product owner and IT ops pair: a business engineer or domain expert who defines what good looks like and runs continuous evaluation (EvalOps), because drift can come from a model change, a prompt, the business logic or the architecture.

## What should you do before launch?

His five takeaways: build trust through adoption with a feedback loop; treat the harness as your SDLC but expect it to commoditise and look at the product delivery life cycle next; consider one platform, possibly run in-house, much like managed Kubernetes; bring cyber in early and test beyond happy paths, with adversarial and performance testing; and plan the handover and documentation for the EvalOps team before go-live. A game day, he suggests, is a good way to find the unintended consequences of upgrades and maintenance.

## Who should watch it?

Platform, SRE and security leads who are about to inherit a pilot, and the engineering managers deciding who is on call for it. Reliability readers get the practical thread: agree access and action boundaries, support and rollback before live use, and when a change to a model, tool or context needs fresh evaluation. It is a talk about operating models, so expect checklists and diagrams rather than code. His closing line: "AI is your culture. It will exacerbate the positive and unfortunately the negatives."

[Watch the talk on YouTube](https://youtu.be/Y9gZNMTf9TM).

## Watch the talk

[Solving the Run Phase: The Next Bottleneck for AI Agents](https://www.conf42.com/Chaos_Engineering_2026_Jaroslav_Pantsjoha_agents_ai_run) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
