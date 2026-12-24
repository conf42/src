# Microservices survived the hype cycle; use them where they fit

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/chad-green-in-defense-of-microservices

In short: Chad Green of Jasper Engines & Transmissions at Conf42 Cloud Native 2025 answers the five big critiques of microservices with patterns and managed services.

In a 2016 job interview, Chad Green was asked what he thought of microservices and answered: "I think they're overhyped and this enthusiasm will fade very soon." He did not get the job. In his next role he built microservices because they fit the project, and at Conf42 Cloud Native 2025 the Senior Software Architect at Jasper Engines & Transmissions gave a careful defence of them, critiques included.

Chad has 35 years in software, with a soft spot for event-driven design, serverless and API-first work (and a Lego city at home). The talk runs close to an hour and is the most balanced microservices session at the event: it concedes most of what the critics say, then shows what he does about each point.

## From hype to intelligent maturity

He frames the last decade as four eras. The hype years, roughly 2014 to 2018, when microservices were the silver bullet and every conference agenda was full of them. Rising skepticism from 2018 to 2022, as teams met distributed-systems pain, API gateways and service registries they now had to run. Then losing faith, with "it's time to abandon microservices" think pieces and teams moving back to modular monoliths. And now what he calls intelligent maturity: better tooling, and a clearer sense of when the style actually pays off.

## Four styles, compared honestly

Before defending anything, Chad lays out the alternatives. The monolith is a block of marble: solid, but every change means chiselling the whole thing. N-tier is a layered cake, where a problem in one layer spoils the slice. Microservices are a fleet of small boats that need constant radio contact. The modular monolith is a well-organised toolbox, where you still carry the whole box to use one screwdriver. He recommends the modular monolith for many mid-sized cases, and as a stepping stone you can later split.

## Five critiques, five answers

- **Operational overhead.** True, he says. His answer is to hand it to the cloud: Azure Container Apps, AWS Fargate or Google Cloud Run instead of running Kubernetes yourself, Azure Functions or Lambda for event handlers, and the platform's own monitoring.
- **Distributed-systems pain.** Prefer asynchronous messaging (Azure Service Bus in his shop), retries, circuit breakers and timeouts. He has often found a service mesh unnecessary for serverless, event-driven systems.
- **Data consistency.** Accept eventual consistency and use the Saga pattern with compensating transactions, plus event sourcing for an authoritative log.
- **Testing.** End-to-end tests get harder, but unit tests get easier. Build the pyramid properly, with Pact for contract tests and Playwright or Selenium at the top.
- **Skills.** His first response to this one is "boo hoo". Learning is the job, and teams that refuse to learn have a bigger problem than their architecture.

## Who should watch

Architects and tech leads deciding between a monolith, a modular monolith and services for their next system, and anyone who has read one too many microservices-are-dead posts. Azure shops get the most concrete tooling advice, though he maps each service to its AWS and GCP equivalent.

## Related Conf42 talks

- [Dmitry Khorev's introduction to the Saga pattern](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) at Conf42 Cloud Native 2023.
- [Victor Lyuboslavsky on modularising a 10-year monolith](https://www.conf42.com/Golang_2026_Victor_Lyuboslavsky_modularizing_year_monolith) at Conf42 Golang 2026.
- [Bojan Vrhovnik on Azure Container Apps in action](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps) at Conf42 Cloud Native 2023.

[Watch Chad Green's talk](https://www.conf42.com/Cloud_Native_2025_Chad_Green_microservices_architecture_defense), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/j9m2l3cDNE0).

## Watch the talk

[In Defense of Microservices](https://www.conf42.com/Cloud_Native_2025_Chad_Green_microservices_architecture_defense) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
