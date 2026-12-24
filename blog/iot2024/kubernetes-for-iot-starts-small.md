# Containers and Kubernetes for IoT, explained from the sealed box up

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/kubernetes-for-iot-starts-small

In short: MK Sirajuddin (Five9) at Conf42 Internet of Things (IoT) 2024 on why containers and Kubernetes suit IoT fleets, and what they cost you

IoT fleets have the same problem as any distributed system, only with more devices and worse network links. At Conf42 Internet of Things (IoT) 2024, MK Sirajuddin, Senior Cloud Engineer at Five9, makes the case that containers and Kubernetes are the foundation for managing that sprawl, from the gateway at the edge to the analytics in the cloud, and he is just as clear about the bill: complexity, observability, security and cost.

This is an introductory talk. If you already run k3s on a rack of gateways, you know most of it. If you are an IoT team still deploying firmware-adjacent services by hand, it is a compact map of why the cloud-native crowd keeps telling you to containerise.

## What does a container buy an IoT team?

Sirajuddin starts with the basics. A container packages the application code, its libraries and every dependency, so it behaves the same in development, testing and production. "Think of container as a sealed box that includes everything your app needs to function," MK Sirajuddin said at Conf42 Internet of Things (IoT) 2024.

For IoT, that means software for an edge device or a gateway can be built and tested on a laptop and then shipped to the field without the classic library mismatch that makes something work on one machine and nowhere else. He names Docker, Podman and CRI-O as the usual tools, and lists four benefits: portability (on-premises to cloud to edge), consistency, a light footprint (a typical container starts in milliseconds, far faster than a virtual machine boots) and scalability, as in spinning up more containers when sensor traffic spikes during a festival or a sporting event in a smart city.

## Why Kubernetes once the containers multiply

More applications means more containers, and at some point somebody has to manage them. "Imagine trying to manage thousands of containers by hand. It's error prone and time consuming," he said. Kubernetes is his answer: it schedules containers across servers, restarts failed ones, scales horizontally on CPU, memory or custom metrics, and handles service discovery and load balancing.

The IoT angle is coordination. Kubernetes can run the whole chain, from data ingestion at the edge to centralised analytics, and replace a component when it dies. Because it runs on AWS, Google Cloud, Azure and on-premises, the same IoT data pipeline can run analytics in different regions or clouds, which he pitches as protection against vendor lock-in once deployments go global.

## Microservices, rolling updates and the edge

The architecture he recommends splits a monolith into small services: one for ingestion, one for pre-processing, one for machine-learning inference. Several services share the same hardware without conflicts, which matters on resource-constrained edge boxes, and CI/CD pipelines keep the software patched. New features such as anomaly detection on sensor data can be tested and shipped without hand-building an environment each time.

For IoT deployments specifically, he lists what Kubernetes brings: autoscaling as device counts grow, processing pushed closer to the edge for latency-sensitive jobs like traffic control, rolling updates across thousands of devices at once, and hybrid or multi-cloud placement so data is processed where it makes most sense. His case study is Spotify, which moved from a monolith to microservices on Kubernetes to handle peak streaming load, with faster deployments and lower infrastructure costs. He says himself that it is not strictly IoT; the point is that the same scaling story applies when device counts climb.

## The bill: four things that will hurt

The most useful part for a team weighing the move is the challenges list:

- **Complexity**: Kubernetes has a steep learning curve and engineers need training.
- **Monitoring and debugging**: seeing what is happening across edge devices and cloud needs real tooling; he names Prometheus and Grafana.
- **Security**: containers, clusters and APIs need constant patching and hardening.
- **Cost**: scaling too aggressively or leaving unused containers running inflates the cloud bill.

His advice is to start small: pick one modest IoT application, containerise it, scale gradually, train the team, bring in experts if Kubernetes is new to you, and build in security hardening, monitoring and cost optimisation from the start.

## Who should watch

IoT engineers and engineering managers who haven't containerised yet and want the argument in one sitting. Kubernetes veterans can skip to the challenges section, or watch the talk this one pairs with, where the hard parts get very concrete.

## Related Conf42 talks

- Guillermo Ruiz (AWS) on [building a 63-node Raspberry Pi Kubernetes PostgreSQL cluster](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql), the hands-on version of every challenge listed above.
- Chris Engelbert (simplyblock) on [PostgreSQL on Kubernetes: dos and don'ts](https://www.conf42.com/Internet_of_Things_IoT_2024_Chris_Engelbert_kubernetes_postgresql_cluster).
- Vamsi Anumolu (iCrossing) on [fleet management with AI, IoT and Kubernetes](https://www.conf42.com/Cloud_Native_2025_Vamsi_Anumolu_fleet_iot_optimization) at Conf42 Cloud Native 2025.

[Watch MK Sirajuddin's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_MK_Sirajuddin_kubernetes_container)

[Watch the talk on YouTube](https://youtu.be/KqbnP0-sgAw).

## Watch the talk

[Revolutionizing IoT Deployment and Management with Containerization and Kubernetes](https://www.conf42.com/Internet_of_Things_IoT_2024_MK_Sirajuddin_kubernetes_container) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
