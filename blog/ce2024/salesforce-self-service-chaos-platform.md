# When SREs lose shell access, chaos becomes a self-service platform

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/salesforce-self-service-chaos-platform

In short: Jay Hankins (Salesforce) at Conf42 Chaos Engineering 2024 on moving chaos from central game days to a self-service platform for service owners

In 2015, a Salesforce game day meant an SRE with privileged shell access logging into a server and killing processes while someone wrote down what happened. At Conf42 Chaos Engineering 2024, Jay Hankins, Lead Member of Technical Staff and a chaos engineer on Salesforce's chaos platform team, explains why that model died when Salesforce moved to the public cloud, and what replaced it: a platform that lets service owners run their own chaos experiments safely, whenever they like.

It is a short, dense talk and one of the clearest descriptions around of what self-service chaos needs at enterprise scale.

## What broke the old game day model?

Back then, Salesforce ran its own data centres, SRE owned the availability of pretty much everything, and SREs had wide shell access. Chaos meant rebooting hosts, killing processes, or asking network and data-centre engineers to switch off ports or pull power.

Then came Hyperforce, the public cloud infrastructure. It brought shared foundational services (PKI, secrets, ingress and egress proxies) and removed most interactive shell access. Salesforce also fully embraced service ownership: service owners became responsible for the end-to-end operational health of their services, with no more throwing it over the fence to SRE.

Three problems followed. SRE was less central; a central game day team could not learn the architecture and edge cases of every new or redesigned service; and the old shell-based approach was ruled out by the new privileged-access constraints.

## Why hand chaos to service owners?

The reframe is simple. "Service owners know their service better than anybody else," Jay Hankins said at Conf42 Chaos Engineering 2024, so they are best placed to name failure points and fixes. Shifting chaos left in the development cycle shortens the time from finding a problem to fixing it, instead of waiting for a customer to find it in production.

## What does a self-service chaos platform need?

Hankins lists four scale challenges, each turned into a requirement:

- **The AWS footprint.** The core CRM product is hundreds of services across 78 AWS accounts, and one service might keep its containers in one account and its database, cache and S3 buckets in others. Humans logging into each account is infeasible, so the platform must attack many accounts at once.
- **Multi-tenant Kubernetes.** Services spread over many namespaces times many clusters. Owners must be able to attack their own service everywhere it runs, but never shared services or the worker nodes, and without knowing much about Kubernetes or deploying workflows and configmaps themselves.
- **Inventory and access.** The platform has to discover and group every resource type a team owns (deployments, S3 buckets, RDS databases), tie into SSO to match owners to services, and lean on Hyperforce's opinionated tagging and labelling to keep the blast radius to what you own.
- **Safety and outcomes.** It integrates with the change and incident management database and refuses to attack during an incident or maintenance. Owners measure experiments with the same SLOs and monitors they use in production.

That last point creates a feedback loop. Any disagreement between a chaos experiment's outcome and the SLO, he says, is a chance to improve the SLO's definition.

## What should you look for in tooling?

His five recommendations: pick tooling that is multi-substrate (Hyperforce is designed for other clouds too, and acquisitions bring surprises); use RBAC plus tags and labels so it is never unclear who can attack what; prioritise extensibility such as webhooks and custom integrations; get a toolbox that covers both large game-day-style experiments and precise attacks on one service; and put SLOs in your hypotheses.

## So are game days dead?

No. They get optimised for purpose and expertise. Service owners take the concrete technical fixes. Game day teams, with their wide view of the infrastructure, take compliance exercises such as SOC 2 and data RPO/RTO, people and process chaos (page the incident response chain while the first responder is unavailable), shared IT service chaos (what if the wiki with all the runbooks is down?), and tabletop sessions that help owners scope attacks using what has hurt other services before.

## Who should watch?

Platform and SRE teams in large organisations moving from a central chaos team to service ownership, and anyone designing guardrails for multi-account AWS or shared Kubernetes clusters. It is architecture and requirements rather than a product demo.

## Related Conf42 talks

- Joey Parsons on [organizational chaos and recipes for service ownership](https://www.conf42.com/Chaos_Engineering_2021_Joey_Parsons_service_ownership_organizational_chaos) at Conf42 Chaos Engineering 2021.
- Mandi Walls on [game days and chaos engineering for unplanned work](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.
- Charles Akl on [chaos engineering at Citi Bank](https://www.conf42.com/Chaos_Engineering_2024_Charles_Akl_citi_bank), at the same event.

[Watch Jay Hankins's talk](https://www.conf42.com/Chaos_Engineering_2024_Jay_Hankins_service_ownership_enterprise)

[Watch the talk on YouTube](https://youtu.be/susRzj7wwYE).

## Watch the talk

[Chaos Engineering and Service Ownership at Enterprise Scale](https://www.conf42.com/Chaos_Engineering_2024_Jay_Hankins_service_ownership_enterprise) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
