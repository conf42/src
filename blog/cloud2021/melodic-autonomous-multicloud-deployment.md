# A cost-only utility function says deploy nothing. Melodic does better

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/melodic-autonomous-multicloud-deployment

In short: Paweł Skrzypek and Alicja Reniewicz (7bulls.com) at Conf42 Cloud Native 2021 on Melodic, open source autonomous multi-cloud deployment and optimisation

Model your application once, declare what good looks like, and let the platform pick the clouds, size the resources and keep resizing them while it runs. At Conf42 Cloud Native 2021, [Paweł Skrzypek](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment), CTO of 7bulls.com, presented Melodic, an open source multi-cloud deployment platform he co-authors, and Full Stack Engineer Alicja Reniewicz showed it scaling a Spark genome-analysis job on AWS against a 60-minute deadline.

It is the authors presenting their own platform, and Paweł Skrzypek says so upfront. The demo is the part that earns the time.

## What is Melodic?

A single platform that deploys one cloud-agnostic application model to Azure, AWS, Google Cloud and OpenStack providers, covering virtual machines, containers, serverless functions and big data frameworks such as Spark. You don't learn each provider's tooling; you write a model, and Melodic decides which providers and how much of what to use. He calls it your smart, autonomic DevOps operator.

## How do you tell it what good looks like?

The model is written in CAMEL, the Cloud Application Modelling and Execution Language. It builds on TOSCA ideas but goes further: components, connections and security rules, plus requirements, constraints and a utility function that defines the best deployment.

The utility function is where the thinking is. Cost alone fails. "If we have only the cost as a goal or as utility function, then the best solution is just simply to not deploy anything because in that case the cost will be zero," Paweł Skrzypek said at Conf42 Cloud Native 2021. So the utility is a trade-off between cost and business metrics (average response time, workload, a deadline), fed by custom sensors rather than CPU and memory figures.

## What happens after you press the button?

Only the modelling is manual, and only once. Then the loop: Melodic fetches offers from the selected providers, generates a constraint problem from the model, solves it, deploys, and starts collecting metrics. When a metric crosses a threshold it reasons again and reconfigures the running deployment in place, adding, removing or replacing resources rather than redeploying from scratch.

Internally it is microservices orchestrated as a BPM process in Camunda, with Mule ESB for integration and ActiveMQ with Esper for monitoring. They evaluated point-to-point, queue-based and ESB integration (three ESBs and four BPM engines in total) before settling on that pair, and the comparison is documented for anyone building something similar. The upside of BPM: changing the logic is a drag-and-drop edit, not a code change.

## What did the demo show?

Alicja Reniewicz uploads the genome application's CAMEL model (converted to XMI) through the UI. AWS credentials stay out of the model as placeholders filled from a secure store. A simulation mode lets you set metric values by hand and see which solution Melodic would pick, without starting any virtual machines; she turns it off for a real run on AWS only.

Melodic resolves the constraint problem (one to ten Spark workers allowed) and starts with a single worker in Dublin. A Grafana dashboard tracks the deadline with a traffic light: time left against estimated time, and cores needed against cores running. Within minutes the light goes red, the estimate needs four to seven cores against the one available, and a reconfiguration process kicks in and adds a second worker, which shows up in the Spark master UI. The cycle continues: add workers while the job is behind, remove them near the end once finishing on time is safe.

The second use case in the talk, a serverless image classifier fed by augmented reality glasses, is described rather than demoed.

## Who should watch

Teams that run batch or bursty workloads with a business deadline and want to see constraint-solving autoscaling across clouds in practice. If you want a general multi-cloud overview, this is one specific platform. Melodic is released under the Mozilla Public License 2.0, and the team was continuing the work in the Morphemic project.

## Related Conf42 talks

- Lawrence Finn on [breaking vendor lock-in with Cloud Sidecar](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar) at the same event.
- Adrienne Tacke on [multi-cloud clusters](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters).
- Jorge Fonseca on [global active-active serverless](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless).

[Watch the talk on YouTube](https://youtu.be/VKKupHojptA).

## Watch the talk

[Autonomous Multi-Cloud serverless deployment and optimized management](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
