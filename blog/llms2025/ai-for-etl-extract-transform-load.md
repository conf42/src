# Where AI earns its keep in an ETL pipeline

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/ai-for-etl-extract-transform-load

In short: Gaurav Mittal of Nordstrom at Conf42 LLMs 2025 on using AI in each ETL step, from extracting unstructured data to predicting failures and right-sizing infrastructure.

ETL scripts are written once and fixed forever, usually at night after a source system changed a field. At Conf42 Large Language Models 2025, Gaurav Mittal, a software engineer at Nordstrom, walked through where AI helps in a classic extract-transform-load pipeline: in each of the three steps, and in running the pipeline itself.

It's an introductory overview, a good map for data engineers starting to think about AI in their stack, with tools named but no code.

## Why traditional ETL keeps needing people

Mittal's diagnosis is familiar. Extraction pulls from scattered sources in shapes that aren't readily usable, often via hand-written scripts or visual tools that still need someone who understands both the tech and the business. Unstructured data has no efficient non-AI path at all, which means humans tagging it. Source schemas evolve, so scripts drift and break. And infrastructure needs move with data volume, which nobody predicts well in advance. All of it adds up to ongoing manual work.

## AI in each of the three letters

**Extract.** AI is a natural fit for unstructured and semi-structured data: pulling entities from documents, and working out the structure of a web page or PDF whose layout changes over time.

**Transform.** Build a model of what the data should look like, then let it flag values out of range, missing fields that are normally present, and data in non-standard formats it can map to the expected one. When something is too far outside the norm, the pipeline pulls in a human instead of guessing.

**Load.** AI can size the infrastructure for the load step, scaling up for a spike and down for a lull, and handle common errors such as a number stored as a string. Again, a human gets called when the load is going badly in ways it can't handle.

## Running the pipeline, not just building it

The second half covers operations. Feed logs, time-series and sensor data into a model of past failures, and the system can flag a likely failure before it happens instead of after. The same signals help find bottlenecks and right-size compute and storage, which is where the cost savings come from: neither over- nor under-provisioned. Proactive is the theme; traditional pipelines mostly learn about trouble retroactively.

For tooling, he points to AWS Glue if you are on AWS, and Airbyte for an open-source route that can also process unstructured data.

## Low-hanging fruit

His starter list is pragmatic: tag incoming unstructured or semi-structured data with sentiment so later steps can use it, fill gaps in incomplete records, and run anomaly detection for fraud, the familiar case of your card provider blocking a purchase that doesn't fit your pattern.

The caveats are the right ones. Don't just throw data at a model: build access controls so the right users see the right data. Teams need new skills. And he sees most future workflows as a hybrid of human steps, AI steps and plain imperative code, with AI also enabling real-time analytics that need far less pre-processing than a warehouse-and-report cycle.

## Who should watch

Data engineers and analytics leads who want a structured way to think about AI across their pipelines. If you already run ML-based data quality checks in production, this is a summary of what you know.

## Related Conf42 talks

- [AI-Driven ETL Evolution: Harnessing Machine Learning for Scalable, Intelligent Data Pipelines](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines) by Sudhakar Kandhikonda (Lord Abbett) at Conf42 Golang 2025.
- [Kube-Native ETL at Scale: Optimizing PySpark + Airflow Workflows in Cloud-Native Environments](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization) by Sruthi Erra Hareram (TELUS Digital) at Conf42 Kube Native 2025.
- [Beyond Automation: How AI is Transforming Enterprise Data Pipelines with 85% Gains](https://www.conf42.com/Machine_Learning_2025_Gopinath_Govindarajan_pipelines_data_enterprise) by Gopinath Govindarajan (Deloitte Consulting) at Conf42 Machine Learning 2025.

[Watch Gaurav Mittal's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Gaurav_Mittal_etl_pieplines)

[Watch the talk on YouTube](https://youtu.be/_Wx1W-gLzOc).

## Watch the talk

[Leveraging AI to Optimize ETL Pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2025_Gaurav_Mittal_etl_pieplines) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
