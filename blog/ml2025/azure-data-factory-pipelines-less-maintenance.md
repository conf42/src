# An eight-hour ETL job cut to 45 minutes with Azure Data Factory

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/azure-data-factory-pipelines-less-maintenance

In short: Lokeshkumar Madabathula of Webilent Technology explains Azure Data Factory components, reusable pipelines, triggers and retries at Conf42 Machine Learning 2025.

An ETL job that runs for eight hours is a job that fails at hour seven. At Conf42 Machine Learning 2025, Lokeshkumar Madabathula, Lead Data Scientist and Data Engineer at Webilent Technology, gave a short introduction to Azure Data Factory (ADF) and how its reusable pipelines, event triggers and retry handling cut processing time and maintenance work, including a financial services case where a legacy pipeline dropped from eight hours to 45 minutes.

This is a brief talk, about seven minutes, and an introduction rather than an advanced tuning session. If you have never opened ADF, it is a quick way to learn its vocabulary.

## The problem is many sources that do not talk to each other

Madabathula's starting point is familiar to anyone who runs data pipelines: data arrives from streaming systems, files, relational and NoSQL databases and APIs, and none of those systems know about each other. Stitching them together by hand delays processing, slows decisions and drives up maintenance cost. ADF is Azure's cloud data integration service for connecting those sources and loading them into the destination you choose.

## Four building blocks

The talk explains ADF's core components clearly:

- **Linked services**: the connections, for example from ADF to Salesforce on one side and your data lake on the other.
- **Datasets**: the data structures you read and write, the tables, files and columns the target needs.
- **Activities**: the configurable steps where transformations and business rules live.
- **Pipelines**: the end-to-end orchestration that sequences linked services, datasets and activities into one solution.

If you know Airflow, the mental mapping is roughly connections, assets, tasks and DAGs.

## Where the maintenance savings come from

Madabathula highlights three features that reduce hand work:

1. **Reusable pipeline templates**: build a pipeline once for sales data and reuse it, with small tweaks, for HR or CRM data.
2. **Event-triggered execution**: when source data is added or updated, the pipeline runs on its own, so nobody logs in to rerun it.
3. **Error handling**: retries that resume from a checkpoint instead of starting over, with alerts through email, messages or Teams channels.

He quotes improvements of 78% faster processing, 63% cost reduction, 42% better resource efficiency and up to 90% automation. The case study is the concrete one: the financial services ETL pipeline that took eight hours on legacy tools ran in 45 minutes on ADF with the same transformations and business logic, a 91% improvement, and maintenance cost fell by 70%.

## Best practices, briefly

His checklist is short: organise pipelines by domain (sales, HR, CRM), commit code to Git regularly, use integration runtimes appropriately, and turn on Azure Monitor so failures get a prompt response. His advice to teams is to look at existing pipelines first, find out what makes them slow and expensive, and migrate those.

## Who should watch

Data engineers and analysts evaluating ADF or inheriting an estate of hand-built ETL scripts on Azure. Experienced ADF users will not find new techniques here, and the talk does not cover machine learning workloads, but it is a fast orientation for newcomers.

## Related Conf42 talks

- Sruthi Erra Hareram on [optimising PySpark and Airflow ETL in cloud-native environments](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization).
- Sudhakar Kandhikonda on [machine learning for scalable, intelligent data pipelines](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines).

[Watch Lokeshkumar Madabathula's talk](https://www.conf42.com/Machine_Learning_2025_Lokeshkumar_Madabathula_maintenance_azure_efficiency)

[Watch the talk on YouTube](https://youtu.be/T4GaIhpzNtw).

## Watch the talk

[Optimizing Data Pipelines with Azure Data Factory: Enhancing Efficiency and Reducing Maintenance Costs](https://www.conf42.com/Machine_Learning_2025_Lokeshkumar_Madabathula_maintenance_azure_efficiency) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
