# Hand an LLM the architecture diagram and it drafts your chaos plan

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/llm-reads-architecture-diagram-writes-chaos

In short: Indika Wimalasuriya (Virtusa) at Conf42 Chaos Engineering 2024 on generative AI for each stage of chaos engineering, from dependencies to blast radius

Testers test what they know, and outages come from what nobody knew. Indika Wimalasuriya, Senior Systems Engineering Manager at Virtusa, used his [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI) to show generative AI filling in the stages of chaos engineering that people still do by hand: give a model the architecture diagram and it lists dependencies, steady state, hypotheses, test cases and blast radius. He calls the end-to-end version Smart Chaos.

It is a walkthrough of prompts and their outputs on one example system, built in AWS PartyRock, plus a proposed pipeline. Not a production story.

## Why are distributed systems still falling over?

Indika's framing: layered architectures mean a bug in one layer ripples into the others, and bugs can show up a week after the deploy that caused them. He points to the 2021 Facebook outage (around five hours, Instagram and WhatsApp down with it), the Fastly outage that took Amazon, eBay, Reddit, Twitch and UK government sites with it, and a large Datadog outage. These companies have the money, tools and people, and still fail.

His explanation is that QA teams build test cases from requirements, so they test the knowns. Chaos engineering exists to probe the unknowns, but done properly: "there's nothing like doing a chaos engineering a chaos way, and that will not give you any value," Indika Wimalasuriya said at Conf42 Chaos Engineering 2024. He recommends starting outside production, and measuring everything (observability, SLOs, the four golden signals) while you do it.

## Ten stages, mostly manual today

He lists ten steps of a chaos workflow and marks where people do the work today: discovery, dependency identification, steady state definition, hypothesis, experiment design, blast radius, the Rumsfeld matrix of knowns and unknowns, monitoring and analysis, documentation and reporting, and iteration. Each needs a subject matter expert, and he argues each is something a model can draft.

## The EV charging demo

The example is an electric vehicle charging system on AWS, taken from an Amazon case study: Route 53, a Network Load Balancer, Fargate, IoT components, Lambda, SQS, Step Functions, DynamoDB and S3. With PartyRock apps he feeds the diagram to a model and asks, stage by stage:

- **Dependencies.** The model names the charging station, the OCPP protocol handler, the charging station management system, payment provider, notifications, telemetry ingestion, billing and authentication. His pro tip: try different models, as one gave a clearly better list than another.
- **Steady state.** For example, the API gateway is available and returns a 200 for OCPP requests, and the payment gateway processes charging-session payments.
- **Hypotheses.** If the OCPP handler goes down, stations cannot start or stop sessions. If billing goes down, new sessions cannot be authorised or paid for. The slides name Claude as the model here.
- **Experiments and blast radius.** Test cases such as powering off the OCPP handler or stopping the database, then the services and users each one would hit.
- **Known knowns and known unknowns** from the Rumsfeld matrix, as separate prompts.

Diagrams go stale, so he suggests adding a live service map, such as the one CloudWatch with X-Ray generates, so the model can compare the design with what actually runs.

## Smart Chaos as a pipeline step

The end state plugs into CI/CD. After a deploy, the workflow pulls service maps, logs, metrics and traces, defines steady state and dependencies, writes hypotheses, assembles experiments from a library of small templates (API failure, instance termination, resource exhaustion), runs them with a small blast radius, watches SLOs and error budgets, and widens the radius on later runs.

His best practices are sensible: clean, relevant data in; a big library of small experiment templates; gradual expansion, no big bang; feedback loops. The pitfalls: data bias (a model that only ever targets critical workflows), uncontrolled expansion, and dropping the humans. "Don't eliminate your human completely, still roping him in," he said.

## Who should watch

Chaos and SRE leads wondering which parts of experiment planning an LLM can draft today. Expect prompts and generated lists rather than a running system; the autonomous pipeline is a design.

## Related Conf42 talks

- Francesco Sbaraglia and Michele Dodic on [eBPF and a GenAI chaos copilot](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf), from the same event.
- Soumen Chatterjee and Nathalie Rauschmayr on [chaos engineering in the age of AI and ML](https://www.conf42.com/Chaos_Engineering_2022_Soumen_Chatterjee_Nathalie_Rauschmayr_at_the_age_of_ai_and_ml) at Conf42 Chaos Engineering 2022.
- Gunnar Grosch on [resilience modelling for better hypotheses](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling), from the same event.

[Watch the talk on YouTube](https://youtu.be/1HapyDruZeU).

## Watch the talk

[Smart Chaos : Leveraging Generative AI in Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
