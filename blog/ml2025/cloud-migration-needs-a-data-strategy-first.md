# Write the data strategy before you migrate a single table

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/cloud-migration-needs-a-data-strategy-first

In short: UK Research and Innovation's Raman Kapoor at Conf42 Machine Learning 2025 on the data strategy that makes cloud migration safe and AI-ready.

Lift and shift without a data strategy moves your duplicates, silos and mystery spreadsheets to someone else's data centre, at a monthly rate. At Conf42 Machine Learning 2025, Raman Kapoor, Head of Data, MI and Analytics at UK Research and Innovation (UKRI), set out the blueprint he uses to make cloud migrations secure, scalable and ready for AI, and it starts with an inventory of everything you're about to move.

Kapoor has 20 years in the field, including IBM, Experian and the Scottish Government, and the talk reads like it: little hype, lots of governance.

## What goes wrong without one

His list of migration risks without a clear data strategy is worth printing: data silos and inconsistencies, security vulnerabilities, compliance failures against GDPR and sector rules, multi-vendor performance problems, slower time to value, cost overruns from unknowns, and duplicate systems carrying duplicate data in different formats through your new pipelines. Without that foundation, he says, getting value from AI is close to impossible.

## Inventory the legacy before it ambushes you

The practical heart of the talk is the legacy inventory. Record every process that needs to change and has an impact on the migration: old ETLs, integrations with no monitoring, logging or resilience, manual data processes waiting to be automated, inconsistent file formats, access dependencies held by different data owners, front-end journeys built on Power Apps. Map each to lineage and to the critical systems, then act on them in the order your roadmap needs, not when they break.

## The pillars

The strategy itself rests on a familiar set of pillars, with Kapoor's emphasis on trust:

- **Governance and ownership** from day one: data stewards and owners, usage policies, data-sharing agreements for internal and third-party flows, regulatory alignment.
- **Metadata management**, with a centralised catalogue that he likens to a Google search for your data.
- **Quality and lineage**, down to column-level lineage and impact analysis so you see the ripple effect of a change.
- **Data quality checks built into pipelines** from the start, instead of fixing data after the fact.
- **Security by design**: zero trust, encryption at rest and in transit, fine-grained access, and automated compliance audits that run all the time rather than once a year.
- **Integration frameworks** and **AI and analytics enablement** planned from the beginning.

## The cloud building blocks

For the platform he points to serverless pipelines with AWS Lambda and Athena, a data lake for raw data without predefined structures, event-driven ingestion, and containerised workloads. His migration path: discovery and assessment, governance and security models, modernised ETLs and APIs with deployment pipelines, phased migration starting with critical processes, and data quality frameworks in the pipelines so AI is possible from the first day.

## A migration that landed on time

He closes with a recent project that followed this path. Legacy APIs moved to AWS API Gateway, ETLs were rebuilt as Lambda functions that kept feeding business reporting, and legacy reports were replicated in Power BI and rolled out to users, without slippage. His summary is to spend more time at discovery, which makes the rest of the journey faster.

## Who should watch

Data leaders and architects in the public sector or any regulated organisation about to start (or restart) a migration. Engineers looking for implementation detail will find the platform section brief; the value is the checklist and the order of operations.

## Related Conf42 talks

- Ismael Hommani and Charles-Alban Benezech on [what a data mesh actually is](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh).
- Shashank Reddy Beeravelly on [AI for chaos-resilient data quality](https://www.conf42.com/Chaos_Engineering_2025_Shashank_Reddy_Beeravelly_ai_data_quality).
- Arun Vivek Supramanian on [data mesh and AI](https://www.conf42.com/Golang_2025_Arun_Vivek_Supramanian_data_mesh_ai).

[Watch Raman Kapoor's talk](https://www.conf42.com/Machine_Learning_2025_Raman_Kapoor_cloud_data_strategy)

[Watch the talk on YouTube](https://youtu.be/noTD2c9f2K8).

## Watch the talk

[Blueprint for the Cloud: Building a Future-Ready Data Strategy](https://www.conf42.com/Machine_Learning_2025_Raman_Kapoor_cloud_data_strategy) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
