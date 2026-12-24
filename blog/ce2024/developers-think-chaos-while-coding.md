# Chaos engineering starts at the module, not the game day

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/developers-think-chaos-while-coding

In short: Dhiraj Kumar Jain (AWS) at Conf42 Chaos Engineering 2024 on why developers should build failure models and chaos tests while they write the code

The usual order is: build the whole thing, then run a game day before launch and fix what breaks. At Conf42 Chaos Engineering 2024, Dhiraj Kumar Jain, Software Engineer at AWS, argues for the reverse. Developers should think chaos while designing and coding even small modules: inject failures as each piece is built, so that resilience accumulates bottom-up into more nines for the whole system.

He works on the storage layer of Aurora, a multi-tenant, distributed, auto-scaling storage platform, and maintains tooling for running OpenSearch on Kubernetes, so the advice comes from someone who builds distributed systems for a living.

## What separates chaos engineering from chaos testing?

His distinction: chaos testing is injecting failures. Add observability (a hypothesis, proactive monitoring, and fixing what you find) and it becomes chaos engineering. The cycle starts from the steady state, makes hypotheses about how the system behaves after, say, a power, cloud service or database outage, runs the experiment, validates the hypotheses and improves the system.

One detail matters: "There should be some randomness in your experiments," Dhiraj Kumar Jain said at Conf42 Chaos Engineering 2024. Without it, a chaos experiment is just another integration test asserting known outcomes, when the point is to observe and find unknowns. His example is a data-centre fire: it does not take everything down at once, it spreads rack by rack until the whole availability zone is gone. Intermittent, uneven failure injection is closer to reality than a clean 30-minute shutdown.

## Why should developers care?

He leads with a Gremlin survey of companies that practise chaos engineering as a habit: 47% saw increased availability, MTTR fell by 45% and MTTD by 41%. His reading is that those organisation-wide results only come when chaos is plugged into every part of the software development lifecycle.

The obstacles, from the same survey: lack of awareness and experience first, closely followed by other priorities, and more than 10% of engineers saying they fear something might go wrong. His answer to the last is that nobody should start in production. Begin in pre-prod, move to a prod-like environment and the beta stage, and get to production later in the journey.

## How do you run a controlled experiment on your own code?

He gives five steps that work for a module, a service or a whole product, with the boundary widening each time:

1. Identify the boundary and scope of the experiment.
2. Build the failure model: if service A depends on service B and database D, what happens when either fails, or both, simultaneously or in sequence?
3. Think through dependency failures, external (a managed cloud service, a self-hosted MongoDB) and internal (sister systems).
4. Inject failures and monitor.
5. Validate the results.

His worked example is a microservice doing CRUD operations and some computation on a VM with a SQL database. Thinking chaos at design time leads to replicating the database across availability zones and regions; then a cache so that, if even that fails, users get stale data instead of errors. For the compute, surviving AZ+1 (a whole availability zone down plus one more instance) means at least three instances, one per AZ. Then the experiments: shut the database down, add network latency until you find the point where the customer experience degrades, and kill two of the three instances to see if the last can carry the load.

## How does this become routine?

Manual experiments (ad hoc runs and game days, such as taking a database down for six to eight hours) are the start. The goal is automated experiments in CI/CD, canary releases and continuous experimentation, so every check-in produces a resilience score. His example: alarms generated from CloudFormation or Terraform templates, with a pipeline step that injects a failure and checks the alarms fire, which catches a bug in the alarm-creation code before release.

His best practices: know the steady state, build a failure model, control the blast radius, add randomness, test in real-world conditions, monitor and log extensively, run a post-incident analysis after every experiment, and start today. He quotes Jesse Robbins, Amazon's former Master of Disaster, to the effect that every dollar spent on failure buys a dollar's worth of lessons.

## What does the ecosystem look like?

Numbers he cites: 63% of 400+ IT professionals have performed chaos experiments and 30% run them in production; GitHub has over 200 chaos engineering projects with 16k+ stars; and teams that experiment frequently are more likely to exceed 99.9% availability. The open source tools he names include LitmusChaos, Chaos Monkey, ChaosBlade, Chaos Mesh (strong for Kubernetes) and Chaos Toolkit, with managed services from the major clouds. No single tool suits everyone, because every service has its own failure model and success metrics.

## Who should watch?

Application developers who think chaos is the SRE team's job, and tech leads looking for a lightweight way to put failure thinking into design reviews and tests. It is a clear introduction with one worked design example, not a tool demo.

## Related Conf42 talks

- Gunnar Grosch (AWS) on [resilience modeling for hypothesis development](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling), at the same event.
- Saranya Jena and Sarthak Jain (Harness) on [a chaos step in CD pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines), at the same event.
- Olumide Akinremi (Sabi) on [chaos engineering for the frontend](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development), at the same event.

[Watch Dhiraj Kumar Jain's talk](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems)

[Watch the talk on YouTube](https://youtu.be/v_jSTMcoWvU).

## Watch the talk

[Chaos Engineering for Developers: Breaking Systems for Resilience](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
