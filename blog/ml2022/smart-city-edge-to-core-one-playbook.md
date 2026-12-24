# A smart city ML stack on OpenShift, deployed by one Ansible playbook

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/smart-city-edge-to-core-one-playbook

In short: Karan Singh (Red Hat) at Conf42 Machine Learning 2022 on an edge-to-core licence plate pipeline with Kafka, Ceph and OpenShift

Karan Singh, Senior Principal Architect and Developer Evangelist at Red Hat, starts an Ansible playbook against an empty OpenShift cluster at the beginning of his Conf42 Machine Learning 2022 talk, and by the end it has stood up an entire edge-to-core smart city stack: licence plate recognition at the edge, Kafka moving events to the core, Ceph object storage, and Superset and Grafana dashboards on top. The point is the architecture, and that you can rebuild all of it with one command.

It is a live demo with simulated traffic, and an OpenShift-and-Red-Hat-tooling talk, which he does not hide. The pattern itself (edge inference, buffered event streaming, cheap object storage, federated SQL) travels to any Kubernetes.

## What is the city actually trying to do?

The business case is modelled on London's Ultra Low Emission Zone. Cameras at toll locations recognise passing vehicles and read their plates, so the city can charge an entry fee, add a dirty-vehicle charge for cars that miss emission standards, and flag wanted vehicles to officials. Each toll location is an edge site; fee calculation, business rules and analytics happen at the core.

The second half of the design is the ML loop: store vehicle images, plate images and plate strings centrally, retrain the model to improve accuracy, and push the new version back out to hundreds or thousands of edge sites. Edge sites can be a three-node OpenShift cluster or a single-node one.

## How does data get from edge to core?

At each edge site, video frames go through a licence plate detection model, which crops the plate region and passes it to an OCR model that reads the characters. The result, with a timestamp and coordinates, is produced to a local Kafka cluster.

Edge networks drop out, so the design leans on Kafka to buffer.

"We need to build this loosely coupled system that should handle the network disruptions, right?" Karan Singh said at Conf42 Machine Learning 2022.

Kafka MirrorMaker then moves events asynchronously from the edge clusters to a central Kafka cluster at the core. From there, custom consumers (Python, Go or Quarkus apps) can run business logic such as wanted-vehicle notifications, and Secor, a Kafka consumer, writes everything to Ceph object storage for long-term retention of what is, after all, government data.

## The analytics layer

On top of the object store sits Open Data Hub tooling. Starburst runs distributed SQL across heterogeneous sources, so one query can join PostgreSQL tables with data sitting in S3-compatible buckets. Apache Superset serves the reporting views for managers; Grafana handles the real-time operations dashboard, which Karan admits is his favourite.

The demo dashboards are fed by a load generator in place of real cameras, so the numbers are made up, but they show the kind of questions the stack answers: roughly £215,000 in toll fees and £100,000 in pollution fees collected from about 45,000 vehicles, one station taking 22% of the city's traffic (time for another lane?), and which car makes are most common. Kafdrop shows the raw LPR topic messages, with timestamp, event ID, plate, detection status and station, at both the edge and the core, so you do not need kafkacat to check that MirrorMaker is doing its job.

## Eight Ansible modules, 36 pods

The automation is deliberately boring. The playbook creates databases, edge and core Kafka clusters, the microservices (LPR, events, image server, load generator, Secor), Open Data Hub and the Grafana dashboards. It does that with eight modules: k8s to apply YAML for secrets, deployment configs, services, image streams and build configs; k8s_info to read objects back, for example database credentials; set_fact for state; command for the bits with no module, such as Superset data imports; copy, add_host and s3_sync to seed images into object storage; and pause to let things settle.

The finished environment runs 36 pods.

"It has taken 15 minutes to deploy the entire setup that we have shown," Karan Singh said at Conf42 Machine Learning 2022.

The code is in an open Git repository, and he invites pull requests.

## Who should watch

Platform engineers building data pipelines that start outside the data centre, and anyone who wants a worked example of Kafka MirrorMaker for edge-to-core replication. Data scientists looking for model training detail will not find much; the models are a box in the diagram.

## Related Conf42 talks

- Harika Chebrolu, also from Red Hat, on [AI for the energy industry's green transition](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition), also at Conf42 Machine Learning 2022.
- Mofizur Rahman on an [end-to-end ML platform on Kubernetes](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes) at Conf42 Machine Learning 2021.
- Tim Spann and David Kjerrumgaard on the [FLiPN stack for edge AI with Flink, NiFi and Pulsar](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) at Conf42 Internet of Things 2023.

[Watch Karan Singh's talk](https://www.conf42.com/Machine_Learning_2022_Karan_Singh_edgetocore_data_pipeline_kubernetes_smart_city)

[Watch the talk on YouTube](https://youtu.be/GoY8XV_FSPI).

## Watch the talk

[Edge-to-Core Machine Learning and Data Pipeline on Kubernetes for Smart City use case](https://www.conf42.com/Machine_Learning_2022_Karan_Singh_edgetocore_data_pipeline_kubernetes_smart_city) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
