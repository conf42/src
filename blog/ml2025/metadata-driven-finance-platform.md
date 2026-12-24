# Change metadata, not code: modernizing enterprise finance systems

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/metadata-driven-finance-platform

In short: Srinivasa Rao Akyana at Conf42 Machine Learning 2025 on consolidating enterprise finance systems on Azure, adding AI, and making metadata the design principle.

Quarter close is when you find out how many spreadsheets your finance stack really runs on. At Conf42 Machine Learning 2025, [Srinivasa Rao Akyana](https://www.conf42.com/Machine_Learning_2025_Srinivasa_Rao_Akyana_metadata_financial_reduction), who leads engineering efforts in a large enterprise finance organization, tells how his team consolidated a patchwork of legacy financial systems, moved them to Azure, layered AI on top, and made metadata the thing you change instead of code.

It's a transformation story with clear steps and specific before-and-after figures, told by someone who clearly sat through the painful closes.

## Patches, silos and quarter-close anxiety

The starting point: decades-old reporting tools on ageing servers, hard-coded logic that couldn't take new use cases, data warehouses that didn't talk to each other, and finance teams spending hours reconciling numbers between them. The cost wasn't only technical. It showed up as missed deadlines, poor insights and anxiety during quarter close.

## Clean the attic before you move house

The first move was consolidation, which Srinivasa compares to clearing out a cluttered attic: five tools doing similar things, spreadsheets with conflicting formulas, pipelines running on legacy jobs. The four steps:

- **Audit** every financial application, report and integration, mapped to business value, with telemetry to find underused tools.
- **Map** a unified architecture with clear integration points.
- **Consolidate** redundant tools and standardize pipelines on reusable components.
- **Validate** every rebuilt feature for performance, security and compliance.

His example: three separate systems all producing headcount reports, merged into one, cutting the effort by 60% and ending the argument about whose number is right.

## Then the cloud, then the models

Only after consolidation did the platform move to Azure. Reported results: 50% faster time to market, with forecasting models that took months to deploy now going live in weeks, 35% cost optimization from retiring redundant storage and legacy VMs, and 99.9% availability. The anecdote that sticks: a year-end close reporting environment that took nearly 12 hours to prepare became ready in under 20 minutes.

AI came third, aimed at real pain points rather than demos. Forecasting models built on time series and historical signals reached 85% accuracy for predicting operating expense trends, hiring spikes and vendor spend. Automating invoice matching, report scheduling and cost reconciliation cut manual effort by 75%. Real-time anomaly detection flags duplicate payments, cost spikes and misclassified expenses with 30% better precision than the old rule-based checks.

## Metadata as the hidden superpower

The idea that gives the talk its title is that the platform is metadata-driven. Every data set, transformation and business rule is described and governed by metadata. That buys three things: systems that document themselves so new engineers ramp up faster, dynamic data models where a regulatory change means editing metadata rather than shipping code, and full lineage so a change to report logic can be traced everywhere it propagates. Compliance audits get easier as a side effect.

The end-to-end figures he shares: report generation from 24 hours to three, data errors from 12% to 3%, operational costs down 25%, and time to insight from 48 hours to 12. The CFO's office now treats the platform as the source of truth for executive dashboards, which in finance engineering is about as high as praise goes.

## Lessons, including the boring ones

Start small and scale fast. Put finance experts inside the development process, because engineers alone can't solve financial systems. Prioritize data quality, since the best model in the world still obeys garbage in, garbage out. Don't skip governance.

## Who should watch

Engineers and leads in finance IT, FP&A platforms or any internal data platform where reconciliation eats the calendar. It's especially useful if you are trying to sequence consolidation, cloud and AI and keep getting asked to do all three at once.

## Related Conf42 talks

- [Terance Joseph Paulraj on self-healing data infrastructure with metadata](https://www.conf42.com/Platform_Engineering_2025_Terance_Joseph_Paulraj_hell_metadata_paradise) takes metadata-driven design to the platform team.
- [Bharath Gaddam on modern data warehousing in banking](https://www.conf42.com/DevOps_2025_Bharath_Gaddam_data_banking_analytics) is another finance-sector warehouse rebuild.
- [Naveen Gowda on AI-driven financial reconciliation](https://www.conf42.com/Large_Language_Models_LLMs_2025_Naveen_Gowda_financial_reconciliation_compliance) goes deeper on the reconciliation pain this talk starts from.

[Watch Srinivasa Rao Akyana's talk](https://www.conf42.com/Machine_Learning_2025_Srinivasa_Rao_Akyana_metadata_financial_reduction) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/wShJg3MX2Yc).

## Watch the talk

[Revolutionizing Financial Systems: Using Cloud, AI, and Metadata for Scalable Cost Reduction](https://www.conf42.com/Machine_Learning_2025_Srinivasa_Rao_Akyana_metadata_financial_reduction) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
