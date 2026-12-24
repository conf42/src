# Cloud cost is a team sport - FinOps basics from Flexport

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/finops-cloud-cost-rightsizing-tagging-reviews

In short: Hari Yerramsetty of Flexport at Conf42 Chaos Engineering 2025 on right-sizing, reserved vs spot, tagging and joint FinOps reviews to cut cloud spend.

Most cloud bills don't explode because of one bad decision; they creep because nobody owns them. At Conf42 Chaos Engineering 2025, Hari Yerramsetty, software engineer at Flexport, made the case that cost efficiency is a shared habit between engineering, operations and finance, and showed the FinOps loop (optimise, govern, monitor) that turns it into routine work.

It's an introductory talk. If you already run a FinOps practice you'll recognise the framework; if your team still discovers the bill at the end of the month, this is a tidy map of where to start.

## The bill is confusing on purpose (or at least by design)

Yerramsetty opens with the pain points. Pricing options like pay-as-you-go, reserved plans and spot pricing make it hard to know what you'll actually pay. Teams buy more compute and storage than they need. Without process, each team spins up its own resources without talking to the others, which means duplicated work and missed chances to share. And without visibility, nobody can say where the money goes.

His fix is cultural before it's technical: finance, operations and engineering set joint cost targets and review spend together. When a spike happens, engineering and finance investigate it side by side while operations adds automated policies so it doesn't recur.

## Four pillars, one loop

The framework he presents starts with an assessment of current spend and usage, which gives a baseline and the quick wins. Then optimise: right-size resources to real need and buy reserved capacity for steady workloads. Then govern: set policies and tag everything so each resource maps to an engineering org or project, with a cross-functional team owning the process. Then monitor continuously with dashboards and adjust in near real time. Repeat.

## Match the instance to the workload

The practical section is the most useful. Look at CPU and memory for your containers or EC2 machines and compare idle time with busy time before resizing. Reserved instances suit things that must always run; his example is a Kafka cluster. Spot instances suit transient work such as lower-priority scheduled jobs in a distributed system. Serverless avoids paying for idle servers at all, and auto-scaling lets capacity follow demand.

Governance gets concrete too: enforce tagging and cost allocation with automation, and in AWS look at service control policies. For tooling he lists AWS Cost Explorer, Azure Cost Management and GCP cost dashboards for visibility, Cloud Custodian and Terraform for policy as code, and CloudHealth and Apptio for FinOps reporting.

## Two cases, one pattern

He shares two anonymised cases. A product team with over-provisioned VMs and a database server scaled far beyond its needs introduced right-sizing and regular FinOps reviews, and saw a 30 percent cost reduction. A business unit with resource sprawl, where teams deployed independently, centralised governance, enforced tagging and held cross-functional reviews; the talk reports significant savings and a sustainable model for managing cost, without a figure.

The roadmap that closes the talk is assessment, planning (goals, KPIs, the cross-functional team), implementation, then monitoring and iteration, with executive sponsorship to drive the culture shift. His lessons: build cost into the design phase, avoid one-size-fits-all policies because teams have different compute needs, and automate enforcement so it doesn't depend on someone remembering.

## Who should watch

Engineers and managers starting a FinOps practice, or anyone who has to explain a cloud invoice to a finance partner. Seasoned FinOps practitioners can skip to the two case studies.

## Related Conf42 talks

- [Autonomous FinOps for Cloud-Native Financial Services: Engineering Cost Governance at Scale](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous) by Manoj Kalakoti at Conf42 Kube Native 2025.
- [Mastering the Chaos: A DevOps Engineer's Journey to Cost-Effective Cloud Monitoring and Logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) by Pradeep Gaddamidi at Conf42 DevOps 2025.
- [Observability at Scale: Optimizing Multi-Cloud Data Platforms with AI Ops and FinOps](https://www.conf42.com/Observability_2025_Ganeshkumar_Palanisamy_platforms_scale_finops) by Ganeshkumar Palanisamy at Conf42 Observability 2025.

[Watch Hari Yerramsetty's talk](https://www.conf42.com/Chaos_Engineering_2025_Hari_Yerramsetty_cost_optimization_success)

[Watch the talk on YouTube](https://youtu.be/MhKm9XSnymc).

## Watch the talk

[Mastering Cloud Cost Efficiency: Strategic Optimization for Cloud-Native Success](https://www.conf42.com/Chaos_Engineering_2025_Hari_Yerramsetty_cost_optimization_success) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
