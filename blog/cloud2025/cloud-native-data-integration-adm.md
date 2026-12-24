# From on-prem ETL to cloud-native data integration

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/cloud-native-data-integration-adm

In short: Srujan Reddy Anugu of ADM at Conf42 Cloud Native 2025 on how data integration moved from on-prem ETL to cloud-native platforms, and what to get right.

Every enterprise has a pipeline that started as a nightly ETL job and is now load-bearing. At Conf42 Cloud Native 2025, Srujan Reddy Anugu, a technology manager at ADM with 20 years across SAP, cloud and integration work, traced how data integration moved from on-premises ETL to hybrid and then cloud-native platforms, and which practices make the move pay off.

The talk is a short, statistics-dense overview. Its value is the map: which tools belong to which era, what the cloud platforms changed, and where governance and real-time processing fit.

## Three eras, with names attached

Srujan anchors each stage in real products, which helps.

- **On-premises.** SAP Data Services, Informatica ETL, Dell Boomi and SnapLogic on your own hardware: reliable, but expensive up front and capped by the boxes you bought.
- **Hybrid.** A mix of local and cloud, which he says about 89.3% of Fortune 500 companies run, with tools such as Apache NiFi and AWS Glue supporting hybrid scenarios.
- **Cloud-native.** AWS Glue, Azure Data Factory, Google Cloud Dataflow, SAP Datasphere and SAP's BTP integration tooling.

He then sketches the market: AWS, Azure and Google Cloud together holding close to 80% of cloud integration, with Azure growing fastest over the last five years and Google Cloud strongest in AI and ML.

## What actually changes in the cloud

Three benefits carry the argument. Elastic scaling: on-premises, scaling up is a project with downtime, whereas in the cloud it can happen automatically under load. Global reach: provider regions put data closer to users and improve reliability. And cost, where he highlights security spend in particular, citing reductions of nearly 60% against on-premises equivalents.

The rest of the talk is about practice. Containerisation, orchestration and automated testing in the deployment pipeline, he says, cut deployment failures sharply and speed up recovery through automated rollback. Microservices break monolithic integration apps into independently scalable services.

## Governance is part of the architecture

Srujan treats data quality as a design concern, not an afterthought: automated validation to catch bad data before it spreads, compliance tooling to shorten audits, and metadata management to speed up discovery and lineage. The specific percentages he cites are from his slides and should be read as indicative, but the order is right. If you cannot say where a field came from, you cannot trust the dashboard built on it.

For real-time processing, he points to low-latency event processing, high-throughput streaming and edge processing as the reason OLTP and OLAP-capable systems are now built together.

## Common problems, named

The challenges section is short and useful: data silos (addressed with schema matching and mapping), performance (query optimisation frameworks), and security and compliance (multi-layer security frameworks). His look ahead covers AI-assisted integration development, automated metadata matching that turns weeks of mapping work into hours, and real-time data quality monitoring.

## Who should watch

Architects and integration leads, especially in SAP-heavy enterprises, planning a move from on-premises ETL to cloud services. Engineers wanting pipeline code or a reference architecture will need a more hands-on follow-up.

## Related Conf42 talks

- [Sudhakar Kandhikonda (Lord Abbett) on AI-driven ETL pipelines](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines) at Conf42 Golang 2025.
- [Sruthi Erra Hareram (TELUS Digital) on Kube-native ETL with PySpark and Airflow](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization) at Conf42 Kube Native 2025.
- [Sudhakar Guduri on tool proficiency in modern data engineering](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Guduri_data_integration_mastery) at Conf42 Machine Learning 2025.

[Watch Srujan Reddy Anugu's talk](https://www.conf42.com/Cloud_Native_2025_Srujan_Reddy_Anugu_data_security_architecture), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/yNSddSuIzd0).

## Watch the talk

[Cloud-Native Data Integration: Architecting Scalable, Secure, and AI-Driven Solutions](https://www.conf42.com/Cloud_Native_2025_Srujan_Reddy_Anugu_data_security_architecture) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
