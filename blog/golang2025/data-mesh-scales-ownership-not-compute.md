# A data warehouse scales compute; a data mesh scales ownership

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/data-mesh-scales-ownership-not-compute

In short: Arun Vivek Supramanian of Amazon at Conf42 Golang 2025 on data mesh principles, the tooling behind them and why the hard part is cultural.

The central data team with a backlog of 150 feature requests is not short of engineers; it is short of owners. That is the thread running through Arun Vivek Supramanian's talk at Conf42 Golang 2025, where the Senior Data Engineer at Amazon walked through data mesh as an organizational change first and an architecture second.

Honest scope up front: despite the event, this is not a Go talk. It is a well-organized introduction to data mesh, with concrete examples for each principle, aimed at engineers and leads deciding whether the model fits their company.

## Four principles, each with an example you can picture

Arun goes through the four standard principles and attaches a scenario to each, which is what makes the talk easier to follow than most data mesh explainers:

- **Domain-oriented ownership.** The payments team at a fintech owns transaction data, because it understands settlement delays, reversals and fraud patterns better than a central team ever will.
- **Self-serve data infrastructure.** A marketing team publishes campaign performance as a data product through declarative config or a pipeline UI, instead of filing a ticket with data engineering.
- **Federated governance.** Every domain follows a common metadata model, lineage tracking and access control, but enforcement is automated. He describes it as GitOps for data: policies live in code, and deviations raise alerts or block a deployment.
- **Data as a product.** A monthly sales dataset ships with metadata, freshness indicators, a named data steward and alerting, and a failing pipeline gets treated like a broken production API.

## Warehouses, lakes and the five datasets called "customer reviews"

The comparison section is the best part. In a warehouse model, a healthcare company adding real-time lab results to dashboards needs coordination across data engineers, analysts and business teams, and a schema change can ripple through dozens of downstream jobs. In a mesh, the clinical lab domain publishes a versioned data product that patient care or billing can consume directly.

Lakes get a sharper critique. They made storage cheap and flexible, but ownership and documentation went missing. His example is a data scientist looking for customer feedback and finding five similarly named datasets, none documented, none guaranteed. The mesh answer is not a better lake; it is a named owner, a catalog entry, visible lineage and someone to raise an issue with.

## The stack underneath

For the platform layer, Arun names the usual building blocks and what each contributes: Apache Iceberg for schema evolution and time travel, Delta Lake for transactional integrity over a lake, Snowflake for sharing data products across regions without copying them, Amazon S3 as the storage foundation with versioning and IAM-based access, Airflow, Dagster and Prefect for orchestration, and DataHub and OpenMetadata for lineage and discovery. He also points to Zalando, JPMorgan Chase and Netflix as public examples of mesh-style organization, noting that Netflix follows the principles without using the label.

## The hard part is people

The challenges section is refreshingly blunt. Not every team wants to own data. A mesh launched before the platform is mature pushes toil onto domains and produces schema drift and broken pipelines. Distributed ownership widens the attack surface, so role-based access, audit logging and PII tagging have to be automated rather than requested.

His adoption advice follows from that: assess whether your teams already align by domain, pick one pilot domain with a clear business case and a motivated team, build the platform as a product with golden paths for ingestion, validation and publishing, and start governance with minimal policies that grow from feedback.

## Who should watch

Data engineers and platform leads at companies where the central data team is the bottleneck, and anyone who has to explain data mesh to leadership without hand-waving. If your data fits in one well-run warehouse with a happy team behind it, this is a talk about a problem you may not have yet.

## Related talks

- [Ismael Hommani and Charles-Alban Benezech on what a data mesh actually is](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.
- [Satish Mane and Rajeev Jaiiswal on building an open-format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse) at Conf42 Cloud Native 2023.
- [Karin Wolok and Tim Spann on streaming with NiFi, Kafka, RisingWave and Iceberg](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm) at Conf42 Python 2024.

[Watch Arun Vivek Supramanian's talk](https://www.conf42.com/Golang_2025_Arun_Vivek_Supramanian_data_mesh_ai), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/VYERik-FfQk).

## Watch the talk

[Data Mesh Unleashed: Scalable Architectures for AI-Driven Enterprise Intelligence](https://www.conf42.com/Golang_2025_Arun_Vivek_Supramanian_data_mesh_ai) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
