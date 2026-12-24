# An environment is more than a VM, so ship it as a product

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/environment-as-a-service-beyond-vm-requests

In short: Caio Medeiros Pinto of Citi at Conf42 DevOps 2025 on environment as a service: infra, secrets, rights, docs and costs delivered in minutes, not months.

Your CI/CD pipeline can be beautiful and your team can still wait three months to deploy its first proof of concept. At Conf42 DevOps 2025, [Caio Medeiros Pinto](https://www.conf42.com/DevOps_2025_Caio_Medeiros_Pinto_environment_products_innovation), DevOps Human and Evangelist at Citi, argued that the gap sits before the first commit: getting an environment at all. His fix is environment as a service, run by a platform team as an internal product.

It's a framing talk built on years of working with teams, not a step-by-step build. The value is in the definition and the checklist.

## The holes your DORA dashboard can't see

Pinto walks through the three "endless adoption journeys" he sees in companies: Agile for customer focus, DevOps for throughput and reliability, and platform engineering for the experience of the engineers doing both. Each brings its metrics (cycle time, the DORA four, onboarding time), and each can look green while developers burn out.

The reason, in his telling, is that most automation starts after commit and push. Before that, a team migrating to the cloud may get compute from one group, then file a ticket with another for network configuration and a third for certificates. He lists the root causes plainly: lack of knowledge, capacity and budget, "if it works, don't touch it" habits, standards nobody has read, and bureaucracy. From his own experience, teams took 3 to 24 months to really adopt a new technology, and some waited three to six months for an environment to start a small POC. His verdict on that: "It's crazy."

## Define the environment, then productise it

The useful move in the talk is a definition. An environment, for Pinto, is everything a team needs to put its software somewhere and make it run. That means far more than a virtual machine or a Kubernetes namespace:

- resources: infrastructure and configuration
- secrets and credentials for databases, brokers and third parties
- processes and standards for promoting to production, including authentication, authorization and non-functional requirements
- rights and permissions for the team and support groups
- reusable assets so nobody reinvents the wheel
- documentation, which he calls the Achilles heel of platform teams

Because every organisation's list differs, he wants the platform team to treat environment delivery as a product exposed through APIs, with a clear SLA and delivery lead time as the cornerstone metric.

## Costs, training and trial plans

Three takeaways make the idea survivable. Make costs visible so teams share responsibility for the money. Offer trial plans, so a team can grab an environment for a day or two to try a technology. And invest in training plus observability, so the people consuming the platform can understand its logs and messages without opening a ticket.

## Crossplane, Testkube and OpenCost

For tooling he picks three CNCF projects. Crossplane as the control plane that defines environments as APIs and orchestrates providers. Testkube to run tests on demand across the lifecycle, including continuous testing after production deploys. OpenCost for real-time cost visibility across vendors. His proposed shape: a platform team owning an "environment as a service platform" that hands out certificates, network configuration and the rest along with the namespace, not after it.

He closes with three habits for platform teams: know your customer, use your own platform so you feel the same pains, and grow a T-shaped team of champions instead of one person who knows everything.

## Who should watch

Platform engineers drafting a roadmap, and engineering managers whose teams complain about ticket queues more than about code. If you already run golden-path templates, the checklist of what an environment contains is still a good audit.

## Related Conf42 talks

- [Natalie Lunbeck on ephemeral environments 101](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) at Conf42 Cloud Native 2024
- [Adarsh Shah on going from infrastructure as code to environment as code](https://www.conf42.com/DevSecOps_2021_Adarsh_Shah_From_IaC_to_Environment_as_Code) at Conf42 DevSecOps 2021
- [George Hantzaras and Dan McKean on a self-service DBaaS for an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform) at Conf42 Cloud Native 2023

[Watch Caio Medeiros Pinto's talk](https://www.conf42.com/DevOps_2025_Caio_Medeiros_Pinto_environment_products_innovation)

[Watch the talk on YouTube](https://youtu.be/KzYuZFfvtwQ).

## Watch the talk

[Environment as a service: unlock innovation and speed up products development](https://www.conf42.com/DevOps_2025_Caio_Medeiros_Pinto_environment_products_innovation) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
