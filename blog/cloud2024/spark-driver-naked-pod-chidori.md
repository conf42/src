# Your Spark driver on Kubernetes is a naked pod, and Incorta wrapped it

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/spark-driver-naked-pod-chidori

In short: Ahmed Gaber and Nadine Khaled (Incorta) at Conf42 Cloud Native 2024 on Spark-on-Kubernetes pain points and Chidori, their cluster manager for Spark jobs

Run Spark on Kubernetes in cluster mode and your driver becomes a pod that no Deployment, StatefulSet or ReplicaSet owns. If it dies, the job dies, and nothing brings it back. At Conf42 Cloud Native 2024, Ahmed Gaber, Cloud Engineering Manager at Incorta, and Nadine Khaled, Software Engineer at Incorta, walk through that and six other problems with Spark on Kubernetes, then show Chidori, the AI/ML cluster management platform Incorta built to host drivers, queue jobs and make them observable.

It is a vendor talk in the useful sense: half of it is a clear list of pitfalls that apply whether or not you ever touch Chidori.

## What does Kubernetes give Spark?

Ahmed Gaber starts with the mechanics. A client submits a job; in cluster mode the driver runs as a pod and asks Kubernetes for executor pods, which the scheduler places as capacity allows. The wins are real: cluster autoscaling so nodes aren't idling, dynamic allocation so executors scale in and out within an application, spot nodes for big savings, and fast local SSDs for Spark's scratch space.

"Also we notice most of spark bottlenecks come from the shuffling issues," Ahmed Gaber said at Conf42 Cloud Native 2024, which is why the scratch-space tip matters more than it sounds.

## Seven ways it hurts

The challenges section is the part worth bookmarking:

1. **The naked pod.** The driver is a single point of failure with no controller to restart it.
2. **Driver pod scatter.** Drivers end up spread across nodes, and those leftover pods stop the autoscaler from scaling nodes down, which eats the cost savings.
3. **Startup overhead.** Waiting for a new node, then for a driver pod to install heavy Python libraries and configuration before the job starts.
4. **The default scheduler.** kube-scheduler was designed for scale-out microservices. It lacks batch scheduling, multiple queues and gang scheduling, which distributed AI and ML workloads need.
5. **Dependency management.** Wheels, eggs, JARs and frameworks pile into ever-larger container images that deploy slowly and need constant compatibility tracking.
6. **Topology awareness.** The scheduler places pods on resource requests and affinities, but node conditions such as disk pressure or throttling also matter, so node and pod affinities have to be combined carefully.
7. **Integration and monitoring.** The Spark UI and history server see jobs, stages and tasks, but not how the cluster behaved around them, and spark-submit is a CLI that third-party tools struggle to drive.

## How does Chidori address them?

Chidori's server is itself a Kubernetes Deployment that hosts Spark drivers, so the platform's availability guarantees cover the driver. An API server exposes create, delete, list and get-logs operations to spark-submit and to third-party tools. Jobs land in a queue, with interfaces for RabbitMQ, Google Cloud Pub/Sub and Azure, and admins cap how many drivers run at once and how much memory and CPU they may consume. A scheduler pulls jobs when capacity allows and starts a goroutine for each, while a core engine tracks the lifecycle and stores metadata for monitoring and auditing.

It submits to several Spark back ends: Incorta, plain Kubernetes and Databricks. A Spark Connect layer serves clients, and it fits alongside MLflow and Kubeflow. The pitch is that data scientists focus on models while Chidori handles the infrastructure.

## What does the demo show?

Nadine Khaled installs it with Helm charts and checks the pieces: the Chidori server Deployment, a RabbitMQ StatefulSet for the queue, and the Chidori core Deployment for monitoring. Python packages such as TensorFlow are managed by the platform rather than installed per job, and driver memory is chosen per job. The monitoring UI filters jobs by status, date, schema and table, shows a job's history as a chart of load durations, downloads driver logs, opens the Spark history server, and generates signed shareable links so a colleague can see a job's history without credentials.

## Who should watch

Data platform engineers running Spark on Kubernetes, especially the ones who have watched an autoscaler refuse to drain a node because of one lonely driver. The challenge list is general; the solution is Incorta's.

## Related Conf42 talks

- Gokul Prabagaren on [enriching instead of filtering in Spark](https://www.conf42.com/Cloud_Native_2024_Gokul_Prabagaren_enriching_datasets_apache) at the same event.
- Anant Kumar on [Apache Spark clusters](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.
- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes).

[Watch Ahmed Gaber and Nadine Khaled's talk](https://www.conf42.com/Cloud_Native_2024_Ahmed_Gaber_Nadine_Khaled_chidori_ai_ml_cluster)

[Watch the talk on YouTube](https://youtu.be/vpZxngx0lwg).

## Watch the talk

[Chidori - AI/ML Cluster Management Platform](https://www.conf42.com/Cloud_Native_2024_Ahmed_Gaber_Nadine_Khaled_chidori_ai_ml_cluster) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
