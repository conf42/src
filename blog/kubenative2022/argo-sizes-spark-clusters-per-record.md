# Let the pipeline size its own Spark cluster, one millisecond per record

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/argo-sizes-spark-clusters-per-record

In short: David Joyce (Spectrum Labs) at Conf42 Kube Native 2022 on Argo Workflows that size elastic Spark clusters from a per-record cost estimate

Most data scientists do not want to know how many Spark executors their job needs; they want the job to finish. At Conf42 Kube Native 2022, David Joyce, Principal Data Engineer at Spectrum Labs, showed how his team built a framework on Argo Workflows where a developer declares one number - how long a single record takes to process - and the pipeline works out the cluster size, partition count and node type at runtime.

It is a practical, demo-heavy talk: three live demos, real YAML, and an honest list of what hurts.

## Why does a trust and safety company need big batch pipelines?

Spectrum Labs builds B2B trust and safety technology. Gaming apps, dating apps and social platforms send text conversations, and deep learning models flag toxic behaviour such as bullying, hate speech or threats, triggering either a human moderator or an automated action. Training those models means preprocessing, training and validation runs over large labelled datasets, and data scientists need to kick off, monitor and troubleshoot those runs themselves.

The team was already on Kubernetes, which made Argo Workflows the obvious pick. Joyce's pitch for it is short: it is container-native, open source, installs via a Helm chart, and every task runs in its own pod, so tasks can be sized independently. Tasks pass data either as string parameters or as file artifacts, which Argo stores in its artifact repository and drops onto whichever pod needs them.

## How do you go from Argo basics to a Spark job?

The first demo is the hello world: a DAG packaged as a Helm chart, where one task downloads a file from S3 with the S3 CLI and registers it as an artifact, and the next prints the first lines of it. Helm templating plugs in values from the values file, which is the hook everything later builds on. The workflow is kicked off with a plain curl against Argo's web server, then watched in the read-only Argo UI.

The real workload is Iroh, a pipeline that feeds model training. It runs preprocessing, in-house language detection, cleaning and tokenisation, then downloads embeddings for every token. Inputs can be tens of millions of human-labelled records and the output can pass 100 GB once embeddings are attached, so it runs on Apache Spark, deployed through the Kubernetes Spark operator as a custom resource.

The team wrapped all of the Spark operator manifest - image, main class, driver and executor settings, the standard config nobody wants to retype - into reusable workflow templates. "You can configure a spark job or spark pipeline with a couple of lines of Yaml", Joyce said at Conf42 Kube Native 2022, and the deployed result is a fully scalable Spark pipeline.

## Where does the elastic sizing come from?

The key value in the config is the time to process one record, in milliseconds (100 ms in his example). Before the Spark task runs, preprocessing steps count the records: first by asking the internal catalog whether the file has been seen before, otherwise by opening it, and for files above a size threshold by estimating. Records times per-record cost gives total work, and the framework sizes the cluster, picks the partition count, and chooses between spot and on-demand node types to match.

In the demo nobody set executor counts in the values file, yet the job ran with five executors of 15 cores each and finished a dataset of a couple of hundred thousand records in nine minutes.

## What else is in the framework?

Spectrum Labs is mostly a Scala shop, and the surrounding tooling shows it:

- **Argonaut CLI**: data scientists write instructions in YAML or JSON; the CLI turns them into a protobuf message, serialises it as a hex string and passes it as the workflow's string parameter. The first task converts it back and hands it down as a file artifact.
- **Shared libraries** for converting between protobuf messages and Argo file artifacts in any task.
- **Cron cleanup jobs** for headless Spark applications and long-running workflows.
- **A Datadog agent** on each pod, so metrics and logs land in one place.
- **Minikube** to run the whole thing locally.

The third demo adds Argo Events: a file dropped into an S3 bucket starts the Iroh workflow. One gotcha worth knowing - Argo Events would not listen to S3 directly, so the S3 event publishes to SQS and the sensor listens there. Kafka is another source they use.

## What hurts?

Joyce closes with four honest pain points. The Spark operator is not a native Argo component, so killing a workflow does not always kill the Spark job - hence those cleanup cron jobs. YAML is easy to typo, which is why local Minikube matters: "we can get feedback on these kind of errors in seconds rather than minutes." Argo is newer than Apache Airflow, with good docs for Workflows 3.x but far fewer Stack Overflow answers. And running Spark on your own Kubernetes instead of EMR means a lot of platform tuning, including custom Spark configuration so jobs survive spot instances.

## Who should watch

Data and platform engineers choosing a batch orchestrator on Kubernetes, and anyone tired of hand-tuning executor counts. If you already run Airflow, the challenges section is the fair comparison.

## Related Conf42 talks

- Anant Kumar on [Apache Spark clusters](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.
- Tamara Janina Fingerlin on [orchestrating workflows with Apache Airflow](https://www.conf42.com/Machine_Learning_2023_Tamara_Janina_Fingerlin_orchestrating_workflows_apache_airflow).
- Marcin Szymaniuk on [Apache Spark SQL](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql).

[Watch David Joyce's talk](https://www.conf42.com/Kube_Native_2022_David_Joyce_scalable_data_pipelines_argo_workflows)

[Watch the talk on YouTube](https://youtu.be/TD9q_7j1ok0).

## Watch the talk

[Building Scalable Data Pipelines With Argo Workflows](https://www.conf42.com/Kube_Native_2022_David_Joyce_scalable_data_pipelines_argo_workflows) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
