# Your CI/CD is designed by your org chart, so plan it there

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/ci-cd-is-an-organisation-problem

In short: Pawel Piwosz (EPAM Systems) at Conf42 DevOps 2023 on designing CI/CD at enterprise level, a mind map from Conway's law to SBOMs

Most CI/CD gets designed from three inputs: some code, a list of environments and whichever tool the team knows. Pawel Piwosz, Lead Systems Engineer at EPAM Systems, used his Conf42 DevOps 2023 talk to step back to the helicopter view and treat CI/CD as an architecture problem for the whole organisation, with a mind map that covers everything from Conway's law to software bills of materials.

There is no pipeline YAML here and no tool tutorial. That is the point.

## Why start with the organisation?

Because of Conway's law: the design of a system mirrors the communication structure of the organisation that builds it. If two components must talk to each other closely and the teams that own them do not talk, it will not work. That leads straight to Team Topologies, the book by Matthew Skelton and Manuel Pais, and its team types, including the platform team that he thinks is often misunderstood under the current hype.

His own credentials fit the theme: DevOps Institute ambassador, AWS Community Builder and CD Foundation ambassador.

## The areas you have to decide on

The core of the talk is a walk through the branches of his framework. A few of them, with the questions he asks:

- **Environments.** Who owns each one, how is it structured, who has access? You may have full control over dev and QA and none over production, where only automation deploys.
- **Branching strategy.** Trunk-based, Gitflow, per story, or per environment, which he describes as Gitflow multiplied by the number of your environments. Plus pull request design, approvers, protected branches, escalation paths and feature toggles. A small codebase may not need Gitflow; AWS CodeDeploy nudges you towards a particular strategy.
- **Delivery strategy.** Continuous delivery has a manual stop; continuous deployment has none. Any manual test means no continuous deployment. Deployment strategies matter across teams: if two tightly coupled services deploy one with canary and the other with recreate, expect trouble.
- **Artifact management.** Naming conventions, versioning, access, and whether the store is loosely integrated (CodePipeline with artifacts in S3) or built in (Azure DevOps).
- **Quality gates.** If you promise a delivery every five minutes, you cannot have a four-hour test suite in the gate.
- **Constraints.** A cat-pictures site and a space mission do not share a CI/CD, nor does a company that must keep artifacts and backward compatibility for 20 years or push software to millions of cars. No cloud allowed? Then no hosted CI services.
- **Releases and rollbacks.** Pawel Piwosz said at Conf42 DevOps 2023: "Release doesn't mean deploy, right?" A change committee in your SDLC rules out continuous deployment. Rollback can mean rolling back or rolling forward, which gets interesting when two microservices pick different ones; then add RTO, RPO, zero-downtime requirements and what happens to databases.
- **KPIs, monitoring and measurement.** SLAs, SLOs and SLIs constrained by how fast your process can restore. Monitoring of pipelines is technical; measurement is operational, with the four DORA metrics split into throughput (deployment frequency, lead time) and stability (time to recover, change failure rate).
- **Value streams and tools.** CI/CD is usually a big chunk of the value stream, so its waste and bottlenecks are the value stream's. Three teams paying for three different CI tools means fragmented knowledge and three licences where one might do.

## Security closes the map

Security is the biggest branch of the latest version of his framework. Beyond securing the tools, pipelines now have to produce SBOMs, already required for work with the US government, and to guard against injection during pipeline runs. He asks how many teams check their dependencies, and the dependencies of those dependencies, especially in the Python and JavaScript ecosystems.

## What is the mind map for?

He maps those branches against architecture quality attributes such as scalability, interoperability, usability and security, and uses it as what he calls a Rosetta Stone of CI/CD: one picture that lets business people, stakeholders, engineers, architects and security sit in the same room and agree on what is possible. Pawel Piwosz said at Conf42 DevOps 2023, "this is not about ordering all teams to use Jenkins." It is about collaboration, tooling included.

## Who should watch

Architects, DevOps leads and engineering managers about to standardise delivery across many teams, or anyone who has to explain to stakeholders why CI/CD is more than a pipeline.

## Related Conf42 talks

- Michele Dodic and Francesco Sbaraglia on [AI-driven DevOps CI/CD pipelines](https://www.conf42.com/DevOps_2023_Michele_Dodic_Francesco_Sbaraglia_aidriven_devops_cicd_pipelines) at the same event.
- Travis Gosselin on [CI/CD efficiency with templates in Azure](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure) at Conf42 DevOps 2024.
- Ricardo Castro on [CI/CD build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation) at Conf42 Cloud Native 2023.

[Watch Pawel Piwosz's talk](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level)

[Watch the talk on YouTube](https://youtu.be/Iv4QJCGDCRA).

## Watch the talk

[Plan CI/CD on the Enterprise level!](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
