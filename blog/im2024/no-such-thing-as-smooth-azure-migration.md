# There is no smooth Azure migration, only a mitigated one

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/no-such-thing-as-smooth-azure-migration

In short: Mahesh Thoutam (FM Global) at Conf42 Incident Management 2024 on picking an Azure migration strategy and moving in phases to keep incidents small

Every migration plan has a slide promising a smooth migration, and every engineer who has run one knows it is fiction. At Conf42 Incident Management 2024, Mahesh Thoutam, Senior Business Intelligence Developer at FM Global, says it out loud and builds his Azure migration advice around it: choose the right strategy per workload, migrate in phases, and validate at every step so the problems you will hit stay small.

"there is no term called smooth migration. We would be facing issues while doing this, but we can mitigate them," Thoutam said at Conf42 Incident Management 2024.

It is an introductory talk, a good map for a team about to start, not a war story. The abstract promises a 50% cost cut; the talk does not back that figure, so take the abstract with a grain of salt.

## Which of the five Rs fits your workload?

Thoutam opens with a Flexera figure: 83% of enterprise workloads expected in the cloud by the end of 2024, and plenty of organisations hitting unexpected costs, performance degradation and incompatibilities between legacy systems and the cloud on the way. His frame is the familiar set of strategies, with honest trade-offs:

- **Rehosting** (lift and shift): minimal changes, quick and low risk, a fast exit from the data centre. In his experience this suits smaller organisations with less data. The catch: you skip most of what the cloud offers.
- **Refactoring**: small changes to make an app cloud-ready, picking up platform services like Azure PaaS. Medium complexity.
- **Rearchitecting**: real rework, breaking monoliths into microservices. This is where cloud advantages start, and where the time and effort go up.
- **Rebuilding**: a new app from scratch on cloud-native services. Greatest benefit, greatest cost.
- **Replacing**: swapping a legacy app for a SaaS product on Azure. Good for non-core business apps.

The choice, he says, depends on application complexity, business criticality and how mature the organisation is in the cloud. Mixing strategies across a portfolio is the normal case.

## Plan before you lift anything

His planning phase has three parts. Workload evaluation: map dependencies, assess criticality, assign a strategy per workload. Skill assessment: find the gaps in the team's Azure knowledge and train or bring in an expert. Cost analysis: compare the current infrastructure bill with projected Azure costs and estimate ROI over the short and long term, which is also how you get stakeholders to sign off.

He refuses to put a timeline on the phases (plan and assess, design and prototype, reverse engineering, migration, testing, release), because it depends entirely on the organisation and its data. That is the honest answer, even if no project manager wants to hear it.

## Where do the incidents come from?

The incident management angle lives in the best practices. Phased migration first: move workloads in waves, test and validate each one before the next, so a failure hits one wave rather than the whole estate. Then security and compliance, assessing both on-premises and cloud environments, with Azure Security Center for monitoring. Then data integrity: audit and validate data before, during and after the move, with Azure Data Box for large transfers. His deck adds Azure Migrate for mapping application dependencies, so interconnected apps move together instead of one ending up on the wrong side of a slow network link.

Beyond the technical risks, the deck lists the human ones: teams afraid of change (answer with clear talk about reskilling and job security) and skill gaps (certifications or hiring). After the move come Azure Monitor and Application Insights with dashboards and alerts, auto-scaling, rightsizing and Reserved Instances, and regular Azure Advisor reviews. His case study, a Fortune 500 company that rehosted first and refactored gradually, reports a 20% cut in infrastructure costs and 35% better application response times.

## Who should watch

Teams early in an Azure migration who want a vocabulary and a checklist, and managers who need to explain why rehosting everything is not the end of the road. Seasoned cloud architects can skip it.

## Related Conf42 talks

- Harikrishna Madathala on [migrating from on-premises to Azure](https://www.conf42.com/Python_2025_Harikrishna_Madathala_migration_onpremises_azure) at Conf42 Python 2025.
- Meenu Venkataarangam on [secure automation for enterprise migrations](https://www.conf42.com/DevSecOps_2025_Meenu_Venkataarangam_migration_cloud_auto) at Conf42 DevSecOps 2025.
- Krishna Anumula on [Oracle migrations to AWS](https://www.conf42.com/Machine_Learning_2025_Krishna_Anumula_oracle_migrations_aws) at Conf42 Machine Learning 2025.

[Watch Mahesh Thoutam's talk](https://www.conf42.com/Incident_Management_2024_Mahesh_Thoutam_23_incident_azure_cloud)

[Watch the talk on YouTube](https://youtu.be/qW7BpWvJlT8).

## Watch the talk

[Optimizing Incident Management in Azure Cloud Migrations: Best Practices and Pitfalls to Avoid](https://www.conf42.com/Incident_Management_2024_Mahesh_Thoutam_23_incident_azure_cloud) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
