# A checklist for running Apache Spark on Kubernetes for ML

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/spark-on-kubernetes-for-ml-workloads

In short: Anant Kumar of Salesforce at Conf42 Cloud Native 2025 on Spark on Kubernetes for ML, covering the Spark Operator, autoscaling, Iceberg and spot instances.

Spark wants to own the cluster and Kubernetes wants to own the cluster, and ML teams have to make them share. At Conf42 Cloud Native 2025, [Anant Kumar](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters), Tech Lead at Salesforce, walked through how to build production-grade Apache Spark clusters on Kubernetes for AI and ML workloads, covering resource management, scaling, storage, observability, security, cost and delivery.

It's a broad, well-organised checklist rather than a long look at one problem: about 25 minutes of slides, no live demo, with the occasional production detail that makes it worth the time.

## Spark's driver and executors become pods

Kumar's mental model is simple: the Spark driver is the master, the executors are workers, and each runs in its own pod. Persistent volumes keep data available when pods are rescheduled, which matters because pods in Kubernetes are ephemeral and can be evicted at any time. StatefulSets cover components that need stable identity and storage.

The glue is the Spark Operator, installed with a Helm chart. Once it's in, Spark jobs become custom resources, so you create, read, update and delete Spark applications declaratively like any other Kubernetes object, and they can go through GitOps like the rest of your manifests.

## Requests, quotas and taints keep the cluster fair

Resource management is where most Spark-on-Kubernetes pain lives, and he covers the three knobs. Requests and limits set the minimum and maximum each Spark pod gets. Resource quotas per namespace stop one application from eating the cluster. Node affinity and taints put GPU-hungry tasks on GPU nodes and keep everything else off them.

For scaling, dynamic resource allocation monitors consumption and scales up for peaks and bursty traffic, then back down. He prefers horizontal scaling where it fits, because many general-purpose instances are cheaper than a few big ones, and suggests triggering both horizontal and vertical scaling from thresholds on CPU, memory or application metrics.

## Performance: partition, shuffle, push down

The performance section has the most Spark-specific advice. Partition data to reduce movement between workers. Use an external shuffle service to make shuffles more efficient across the cluster. Cache hot data in memory. And lean on the optimiser: predicate pushdown sends filters down to the source, his example being a query over Avro files where Spark pushes the filter into the Avro reader instead of reading every record. Broadcast joins and the Catalyst optimiser, which turns a logical plan into an optimised one, round it out.

## Observability, security and cost, briefly

The rest of the checklist moves quickly:

- **Observability**: Prometheus and Grafana for metrics, with a sidecar exporting in Prometheus format; Fluentd and Elasticsearch for logs; Jaeger or Zipkin for tracing; PagerDuty alerts on top.
- **Security**: network policies, encryption at rest and in transit, Kubernetes RBAC with least privilege, OAuth with an external identity provider, certificates and mTLS between internal services.
- **Cost**: spot instances for non-critical work (pick the zone and time of day when they're cheapest, and expect them to be taken away), right-sized allocations, and scaling idle resources down. He mentions the familiar story of EC2 instances left running far longer than anyone intended.
- **Availability**: multiple control-plane nodes for a highly available API server, and redundant workers so an evicted executor's retried task usually succeeds.

## The case study: a lakehouse on S3

His real-world example is a pipeline processing terabytes of data: Spark on Kubernetes for distributed processing, Hive Metastore as the catalog, and Apache Iceberg as the table format over S3. That combination gives schema evolution when business needs change, and Iceberg's time travel for compliance queries. For CI/CD he notes Maven as the usual build tool and Bazel gaining ground in monorepos.

His closing advice: start with a minimal cluster, automate deployment, scaling and monitoring, and benchmark regularly as workloads change.

## Who should watch

Data and platform engineers moving Spark from YARN or a managed service onto Kubernetes, and ML platform teams sharing GPU nodes with data jobs. If you already run the Spark Operator in production, skim to the performance and Iceberg sections.

## Related Conf42 talks

- [Optimising Apache Spark and SQL for improved performance](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql) by Marcin Szymaniuk at Conf42 Machine Learning 2024.
- [Running vLLM Inference on Kubernetes Across Clouds: A Production-Ready GPU Blueprint](https://www.conf42.com/MLOps_2026_Kosseila_Haddalene_vllm_kubernetes_gpu) by Kosseila Haddalene at Conf42 MLOps 2026.
- [Instant KAI Sandboxes with vCluster: Multi-Tenant, Multi-Scheduler GPU Sharing](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) by Piotr Zaniewski at Conf42 Kube Native 2025.

[Watch Anant Kumar's talk](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) or the [YouTube recording](https://youtu.be/h3tRcHW5g3Y).

## Watch the talk

[Cloud-Native ML Infrastructure: Building Resilient Apache Spark Clusters on Kubernetes for AI Workloads](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
