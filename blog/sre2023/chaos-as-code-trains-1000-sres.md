# How HCL turned chaos experiments into an SRE training path

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/chaos-as-code-trains-1000-sres

In short: Chandra Dixit (HCL Cloud Native Labs) at Conf42 Site Reliability Engineering 2023 on using chaos engineering to upskill 1,000+ SREs, from pod deletes to GitOps workflows

Teaching a thousand engineers SRE is hard to do with slides alone; breaking things in front of them works better. At Conf42 Site Reliability Engineering 2023, Chandra Dixit, SRE Architect at HCL Cloud Native Labs in London, told how his team made chaos engineering a standard part of its SRE enablement programme, growing from manual pod deletes to chaos workflows checked into Git and run by Argo.

It is an enablement story more than a technical deep end: what a large services company did to make a niche practice routine, plus one worked example of a chaos workflow.

## What does Cloud Native Labs actually do?

The labs, in Frisco, London and Noida, cover cloud native strategy, prototyping and workforce modernisation. Dixit's part is the culture side: DevOps and SRE upskilling. The SRE services come in three groups: enablement (skill assessment, custom learning journeys, certification), advisory (consulting on chaos engineering, tooling, automation strategy and operating models), and maturity assessment (third-party reviews of architecture and automation, then coaching).

The numbers on the slides: 100+ customers, 1,000+ SREs enabled through the certification programme, 20+ SRE cohorts, and chaos environments showcased in 100+ client engagements.

## How did the chaos practice grow?

The timeline is short and specific:

- **August 2021**: exploring products, concepts and installation methods.
- **October 2021**: chaos engineering added to the SRE Associate training path.
- **November 2021**: simple hands-on experiments, such as pod delete and node shutdown.
- **December 2021**: workflow-based experiments, combining several faults to get closer to what a real production failure looks like.
- **February 2022**: part of the standard Cloud Native Labs stack shown to clients, then client-specific use cases.

The progression ran from VM-based experiments in the spirit of Chaos Monkey, to Kubernetes faults (killing pods, blacking out services, dropping DNS), to workflows wired into CI/CD with Jenkins, GitHub Actions and Argo CD. The domains covered Azure, AWS, Kubernetes, and private cloud and on-prem setups, because a good share of client environments still live there.

The method behind each experiment is the classic loop: form a hypothesis, choose a blast radius, test and observe, and feed what you learn back into the service.

## What does a chaos workflow look like?

The example uses LitmusChaos with GitHub Actions, Argo Workflows, Prometheus and Grafana against the Sock Shop microservices demo app:

1. A developer writes a workflow in YAML (take one service down, watch the others, take the next one down) and checks it into the repository.
2. GitHub Actions picks up the change and submits the workflow to the Argo server.
3. Argo runs it, and Litmus creates its custom resources: ChaosExperiment definitions, a ChaosEngine as the running instance, and ChaosResult objects with the outcome.
4. Those spawn ordinary Kubernetes jobs and pods that inject the faults.
5. The impact on the golden signals shows up on Grafana dashboards.

The design goal is that chaos rides along with delivery. "The flows that are designed for chaos, they run in production after the service has been deployed," Chandra Dixit said at Conf42 Site Reliability Engineering 2023. If the service survives, the deployment goes ahead. The safety valve is just as important: if the blast radius grows too big or latency climbs too far, the experiment can be aborted and the chaos engine stopped.

## Which tools?

Dixit name-checks LitmusChaos, Chaos Mesh, Gremlin, Harness, Azure Chaos Studio and AWS Fault Injection Simulator. What he likes about the current crop: many are open source with enterprise versions available when you need support, they run on lightweight, managed and on-prem Kubernetes alike, they expose detailed APIs and CRDs for scripted scenarios, they support GitOps and Prometheus out of the box, and the documentation is good, which he notes is not a given in open source. Native tools such as Azure Chaos Studio are the easy pick for experiments inside that cloud.

## Who should watch

People building an internal SRE academy or a chaos engineering programme in a large organisation, who want a realistic timeline and a reference workflow. If you already run Litmus in production, the workflow section is familiar ground, and the rest is about enablement rather than new technique.

## Related Conf42 talks

- Akram Riahi on [chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.
- John EngelKemnetz on [Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio) at Conf42 Chaos Engineering 2022.
- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.

[Watch Chandra Dixit's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Chandra_Dixit_chaos_engineering_enablement)

[Watch the talk on YouTube](https://youtu.be/822IC_tptqE).

## Watch the talk

[Chaos Engineering for SRE Enablement](https://www.conf42.com/Site_Reliability_Engineering_2023_Chandra_Dixit_chaos_engineering_enablement) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
