# Observability starts with the business process, not the tool config

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/observability-as-business-architecture

In short: Aswin Kumar (Infosys Limited) at Conf42 Observability 2023 on a business-architecture blueprint for end-to-end, persona-based observability

Most observability programmes start as a tool rollout: pick a vendor, install the agents, build some dashboards. At Conf42 Observability 2023, Aswin Kumar, Senior Director at Infosys Limited, argued for the opposite order: start from the business processes (procure-to-pay and friends), work out which applications, events and teams sit under them, and only then wire up monitoring, so that a slow API can be traced to the business function it is hurting.

It is a short, high-level talk, closer to an architecture briefing for leads and architects than a hands-on session. No code, no demo, no numbers.

## What changed in observability?

Aswin lists four shifts. SRE as a function is maturing, with processes and engineering teams working together on the ground. System health is now being correlated with business metrics such as sales, manufacturing output and customer experience. Generative AIOps (his term) promises insights from large language models and deep learning over the flood of operational data. And enterprise architecture has started to treat observability as a design input rather than an afterthought. "Observability is key in the design stage and that's how enterprise architects are working," Aswin Kumar said at Conf42 Observability 2023.

## Why one layer of monitoring isn't enough

The picture he paints is familiar to anyone in a large enterprise: online, cloud, SaaS, partner and B2B applications (payments, supply, logistics) all feeding systems of record in the data layer, with cloud scale multiplying the transactions. His answer is multilayer observability, covering front-end applications, the integrations between them and the cloud underneath, with end-to-end visibility of each transaction and the business function it serves.

## The three-level blueprint

The reference architecture has three levels:

- **Environments and teams**: dev, QA and production, with DevOps, QA and SRE teams working in them.
- **Events**: application logs, traces, network events, security threats, incidents, problems, storage data and user experience data, all of which need capturing and correlating. He notes that tools such as OpenTelemetry already do much of the collection.
- **End-to-end business observability**: end-user experience, application performance, infrastructure, security monitoring, ITSM process performance and cloud monitoring, correlated together.

The gap he points at sits at the top. "But these applications do not have end to end business observability," Aswin Kumar said at Conf42 Observability 2023. The applications running under a business process are each monitored on their own, so no one can tell which process is hurting when one of them degrades.

## Personas and planned self-healing

Two things make the approach distinctive in his framing. First, the views are persona-based: the head of DevOps, ITSM, SRE, network operations and cloud monitoring teams each get the slice of end-to-end observability they need. Second, once the architecture is in place, the patterns it reveals feed automation planning, from partial automation to self-healing, or runbooks SREs execute when an anomaly fires.

The claimed payoffs: AI/ML is easier to apply because logs, traces and metrics are collected together; incidents, whether security, application or cloud, get deeper correlation; and business process automation can find value-stream improvements, tie KPIs and SLAs to applications, and give teams a shared view of which business process is impacted and what to fix first.

## Who should watch

Enterprise architects and observability leads who have to sell observability to the business, or who inherited a tool-first rollout and want a framework for reorganising it. Engineers looking for implementation detail won't find it here; the talk stays at the blueprint level.

## Related Conf42 talks

- Sameer Paradkar on [going beyond monitoring](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring) at the same event.
- Or Rozenzweig on [business monitoring versus pods monitoring](https://www.conf42.com/Kube_Native_2024_Or_Rozenzweig_business_monitoring_pods_monitoring) at Conf42 Kube Native 2024.
- Birol Yildiz on [AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.

[Watch Aswin Kumar's talk](https://www.conf42.com/Observability_2023_Aswin_Kumar_intelligent_business_architecture_approach)

[Watch the talk on YouTube](https://youtu.be/fomtRk2I3kc).

## Watch the talk

[Setting up Intelligent Observability: A Business Architecture approach](https://www.conf42.com/Observability_2023_Aswin_Kumar_intelligent_business_architecture_approach) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
