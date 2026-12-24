# Dojo scales card-scheme file processing on queue depth divided by four

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/dojo-file-platform-hpa-pubsub-queue

In short: Sandeep Mehta (Dojo) at Conf42 Kube Native 2023 on a self-serve, PCI-compliant file platform on GKE that scales pods on Pub/Sub backlog

Card payments look instant at the till, but settling them runs on files: Visa, Mastercard, Amex and Diners send XML, CSV, fixed-width and proprietary formats, from 2 KB to multiple gigabytes, often all at once. At Conf42 Kube Native 2023, Sandeep Mehta, Engineering Manager for Data Platforms at Dojo, explains how his team built a self-serve file processing platform on GKE for over £50bn in card transactions. The core trick fits on one line: unacknowledged Pub/Sub messages divided by four equals the number of pods to run.

## Why is this data problem hard?

Dojo powers face-to-face payments for around 15% of UK card transactions, he says, mostly bars, pubs, restaurants and corner shops. The constraints stack up:

- **Regulation.** An e-money licence from the FCA means customer funds must be safeguarded at all times; owning the full payment stack means PCI DSS Level 1, raw card numbers (PANs) in the data, and a yearly audit.
- **Complexity.** More than 1,000 schemas, many of them fragile proprietary formats that change often. One reconciliation, checking a merchant's net settlement against authorised transactions, alone needs a pile of CSV, XLS and XML files.
- **Scale.** Around 500,000 files a day, and source SLAs overlap so they arrive in bursts.
- **Criticality.** Internally they call it building a nuclear power station: it cannot fail.

Every format gets parsed into one: chunked Avro, picked for schema evolution, sized evenly so you don't end up with a 2 GB file next to a few-KB one. Downstream jobs then load it into the warehouse, Kafka, Snowflake or an MLOps platform.

## Why not a central data team?

He walks the three generations: enterprise warehouses, the Hadoop era, and today's centralised platforms on Kafka, Apache Beam and managed services. Centralised works for simple domains. With rich domains and many sources and consumers, the central team becomes the bottleneck for access, new sources and schema changes, owns data it doesn't understand, and ends up in a blame game. Engineering applied domain-driven design years ago; data mostly forgot to.

So Dojo moved to data mesh: domain ownership, data as a product, federated computational governance (payments sets encryption standards, marketing sets 28-day retention for GDPR) and a self-serve platform. "If you successfully build this, which means self serve data platform, you've got 80% things right," he said at Conf42 Kube Native 2023.

## How do files get in and get masked?

Source connectors pull from storage buckets, external APIs, webhooks, SFTP servers and, yes, Gmail attachments. Rclone, running as a Kubernetes CronJob, does most of the moving. Webhook events are batched into files to keep one shape. A serverless function parses one provider's data out of an email body, because of course there is one.

Encrypted files land in the PCI platform. There they are decrypted in memory on confidential computing nodes, re-encrypted with Dojo's own key and archived, unzipped on disk if needed, and any PANs are masked. Only masked files go on to the non-PCI platform, which takes them out of PCI scope.

## Scaling on queue depth

Each file landing in GCS emits an event into Pub/Sub. A Horizontal Pod Autoscaler on an external metric sets pods to unacked messages divided by four, capped at a few hundred, since one file takes about a second. Cluster autoscaler adds nodes when pods go pending. At peak that is around 300 pods across 40 nodes working through a couple of hundred thousand files in about 30 minutes.

Two lessons cost them sleep. Getting requests and limits right took production trial and error (the slides show 200m/500m CPU and 128Mi/256Mi memory), and he mentions they "started hating pagerduty" along the way. And cluster autoscaler only reacts to pending pods: if a pod requested too little and then starves on a busy node, nothing scales. They misread the docs and lost a couple of days to slow processing before working that out.

## What makes it self-serve?

The non-PCI translate pods parse every file according to a schema registry, and each pipeline belongs to one domain. Through a web UI, a domain team adds a column or a new feed without filing a ticket with the data team. The registry doubles as a data contract and an SLA monitor: say your file must reach BigQuery by 09:00 and you get alerted if it doesn't.

A state store tracks each file through FILE_CREATED, TRANSLATE_TODO, TRANSLATE_STARTED, success, skip or error, and Avro upload. Pods check it before taking a file, which prevents duplicate processing from repeated queue events, and transient errors go back to TODO for another pod. The same events feed a file monitoring service, Slack alerts per stage with playbooks, and Grafana dashboards next to Prometheus infrastructure metrics. DataHub for the catalog was in progress.

## Who should watch

Data platform engineers in regulated industries, and anyone autoscaling batch work on Kubernetes from a queue. The autoscaling section and the state machine are the reusable parts; the data mesh section is a clear argument for why the platform is shaped that way.

## Related Conf42 talks

- Ismael Hommani and Charles-Alban Benezech on [data mesh](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.
- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.
- Chris Nesbitt-Smith on [proactive cluster autoscaling](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes).

[Watch Sandeep Mehta's talk](https://www.conf42.com/Kube_Native_2023_Sandeep_Mehta_businesscritical_data_platform_process_card_transactions)

[Watch the talk on YouTube](https://youtu.be/wjcWbRczujw).

## Watch the talk

[Building a business-critical data platform to process over £34bn in card transactions](https://www.conf42.com/Kube_Native_2023_Sandeep_Mehta_businesscritical_data_platform_process_card_transactions) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
