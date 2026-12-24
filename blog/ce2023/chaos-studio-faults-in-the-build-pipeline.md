# 60 bugs found before production by putting chaos in the build

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-studio-faults-in-the-build-pipeline

In short: Ravi Bellam, Chris Ashton and Rohith Gundreddy at Conf42 Chaos Engineering 2023 on nominal and disaster chaos scenarios in CI/CD with Azure Chaos Studio

Fifty-five services onboarded, 60 previously undetected bugs found and 22 critical issues kept out of production: those are the numbers behind this three-speaker talk at Conf42 Chaos Engineering 2023. Chris Ashton, Ravi Bellam and Rohith Gundreddy explain how they moved chaos engineering out of the occasional game day and into the CI/CD pipeline, using Azure Chaos Studio, and how they split their scenarios so the pipeline runs the cheap ones on every build.

## Why shift chaos left at all?

Chris Ashton opens with the case for doing chaos early. Injecting faults in production can be fun and is valuable, but it can also cause the outage you were trying to prevent. His advice is blunt: "Add chaos engineering to your CI CD pipeline, test in a pre production environment." Most teams he describes do it in the integration stage, layered on top of the stress or performance benchmarks they already run, so they can compare the baseline with and without chaos.

He then tours Azure Chaos Studio, at the time of the talk in public preview: a managed service with an Azure portal UI and Azure Resource Manager APIs, role-based access control both on which resources can be targeted and on who can run which faults, and two kinds of faults. Agent-based faults run on Windows or Linux VMs (CPU, memory and disk I/O pressure, network delay, blocked IP addresses). Service-direct faults need no agent: shutting down VMs, a Cosmos DB failover, a Redis reboot, Chaos Mesh faults on AKS, and network security group rules. The neat trick is combining NSG rule faults with Azure service tags, which have a regional component, so you can cut off Cosmos DB in a single region and rehearse a regional failover.

## Nominal scenarios for every build, disaster scenarios on a schedule

Ravi Bellam covers how to scale adoption across hundreds of services, starting with the economics. Ravi said at Conf42 Chaos Engineering 2023: "Our data suggests the cost of problem skyrockets as the software engineering progresses." The organisational answer is one shared platform instead of every team building its own fault tooling, and a split of scenarios by risk:

- **Nominal scenarios** are quick and low-risk: CPU, memory and disk I/O pressure, dependency disruption. They run in CI/CD as part of build qualification.
- **Disaster scenarios** are the big ones: Azure Active Directory or DNS outages, load balancer failures, Availability Zone and data centre loss, and load-driven cascading failures. They run in staging or a sandbox, and only move towards production once teams have repeated them and recovered with confidence.

The pilot picked critical services that together covered the compute, networking, storage and authentication stacks, so the standards would generalise. Telemetry before, during and after each experiment tracks whether resilience holds over time. The team also fed features back into the product, including faults for Cosmos DB failover, network security groups, Key Vault access denial and certificate rotation. At the time of the talk: 55 services onboarded and 65 more in progress, six using nominal scenarios for build qualification and two running monthly disaster validation.

## What the experiments actually caught

Rohith Gundreddy, an engineering manager on a key management platform, brings the concrete results. The service has a data plane on VMs, control and management planes on Service Fabric-backed VM scale sets, Cosmos DB and Azure Storage for data, a DNS-managed load balancer in front, and Azure Active Directory for auth. Each stack gets its own nominal and disaster standards, and the team also combines them, for instance load plus faults, because some failures only show under pressure.

Two findings stand out. Replicating 99% CPU pressure across the fleet in pre-production surfaced operation failures: higher latency was expected because hardware constraints prevented auto-scaling, outright failures were not. And slow packet transmission between compute and storage under heavy traffic crashed the services, which then failed to recover on their own. Rohith said at Conf42 Chaos Engineering 2023 that "these type of bugs are difficult to detect unless a real world event occurs", and now that scenario runs continuously in CI/CD.

To make it routine, the team built and released internally an Azure DevOps extension for Chaos Studio. Official builds run load, performance and nominal chaos scenarios in pre-production before they can ship, and disaster scenarios run automatically every two weeks.

## Who should watch

Platform and SRE leads who need to sell chaos engineering to many teams at once, and anyone on Azure wondering what Chaos Studio can disrupt. The first third is a product tour; the payoff is the nominal-versus-disaster split and the pipeline numbers.

## Related Conf42 talks

- John EngelKemnetz on [Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio) at Conf42 Chaos Engineering 2022.
- Akram Riahi on [chaos engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins).
- Vishnu Vardhan Chikoti on [utilising results from chaos experiments](https://www.conf42.com/Chaos_Engineering_2022_Vishnu_Vardhan_Chikoti_utilising_results_from_chaos_experiments).

[Watch the talk](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist)

[Watch the talk on YouTube](https://youtu.be/4ZClzWwNbhM).

## Watch the talk

[How Microsoft Shift left using Chaos Engineering practices to prevent outages and improve services quality?](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
