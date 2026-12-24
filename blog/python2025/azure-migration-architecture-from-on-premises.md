# A checklist architecture for moving on-premises workloads to Azure

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/azure-migration-architecture-from-on-premises

In short: At Conf42 Python 2025, Microsoft's Harikrishna Madathala walks through planning, tools and SAP-specific HA choices for on-premises to Azure migrations.

Harikrishna Madathala, Senior Customer Engineer at Microsoft, spent his Conf42 Python 2025 talk on the unglamorous part of cloud migration: deciding what you're moving, why, and with which Azure tool, before anything moves. His thread throughout is the Cloud Adoption Framework (CAF), with a strong SAP flavour, since SAP HANA workloads are where migrations get hardest.

It is an overview talk, delivered from slides, with no Python on screen. Treat it as a structured checklist from someone who does this with customers.

## Assess first, and pick goals that change the plan

Before migrating, take stock of hardware, software, network and applications, and find what is outdated or will need re-platforming. Then set objectives, because they change which tools you lead with. His example: if disaster recovery is the goal, you prioritise Azure Site Recovery to keep downtime minimal.

SAP workloads, especially SAP HANA and S/4HANA, get their own category. High availability, performance tuning and storage management all need more care than a typical web app.

## Three migration approaches, many tools

He uses the standard three: rehost (lift and shift, minimal changes), re-platform (adjust some components to suit Azure) and re-architect (redesign for cloud-native services such as Azure Kubernetes Service).

The tool list maps to the stages:

- Azure Migrate as the central hub for discovering and moving workloads.
- Azure Site Recovery for disaster recovery and failover during the move.
- Azure Database Migration Service for databases with minimal downtime, and Azure Data Box, a physical appliance, for very large data sets.
- Azure Data Factory to keep data synchronised across environments while both sides run.
- Azure Automation and Azure DevOps for repeatable, infrastructure-as-code deployments, plus Logic Apps to stitch workflows together.

After cutover, Azure Monitor, Azure Security Center and Azure Backup cover the operate phase. SAP systems need ongoing performance tuning and HANA storage optimisation even then.

## CAF gives the order of operations

The Cloud Adoption Framework phases are strategy (align with business goals), plan (readiness assessment), ready (governance and security baselines), adopt (execute while limiting disruption), govern (compliance and cost) and manage (monitoring, optimisation, scaling). On top sits the Azure Well-Architected Framework with its five pillars: cost optimisation, operational excellence, performance efficiency, reliability and security.

## High availability for SAP is a two-sided problem

The most concrete section is on SAP failover. On the Azure side, he cites availability zones with a 99.99% SLA and availability sets with 99.95%. On the SAP side, clustering tools such as Pacemaker, SIOS and Veritas InfoScale automate failover of the HANA database or application servers, so users don't notice when a primary system goes down.

## Who should watch

Engineers or architects about to plan their first Azure migration, particularly with SAP in the estate, get a tidy map of phases and tool names. If you have already run a CAF-led migration, you'll recognise everything here.

## Related Conf42 talks

- [Srinivasarao Thumala: Azure Landing Zone: Accelerating Your Cloud Transformation](https://www.conf42.com/Cloud_Native_2025_Srinivasarao_Thumala_azure_cloud_transformation), the foundation CAF's ready phase builds.
- [Atif Siddiqui: Enterprise flight off Azure Landing Zone](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure), an enterprise view of the same groundwork.
- [Gopikrishna Yeturi on a chaos-resilient migration framework for SAP SRM](https://www.conf42.com/Chaos_Engineering_2025_Gopikrishna_Yeturi_performance_migration_framework), testing an SAP migration under failure.

[Watch Harikrishna Madathala's talk](https://www.conf42.com/Python_2025_Harikrishna_Madathala_migration_onpremises_azure)

[Watch the talk on YouTube](https://youtu.be/WZeYOj9cerA).

## Watch the talk

[Designing a Robust Architecture for Seamless and Efficient Migration from On-Premises Infrastructure to Azure Cloud](https://www.conf42.com/Python_2025_Harikrishna_Madathala_migration_onpremises_azure) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
