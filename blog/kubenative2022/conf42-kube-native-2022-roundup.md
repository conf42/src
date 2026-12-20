# Conf42 Kube Native 2022: less YAML, more developer, real users

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/conf42-kube-native-2022-roundup

In short: The Conf42 Kube Native 2022 roundup - 13 talks on cloud dev environments, YAML as code, autoscaling, secrets, eBPF observability and data on Kubernetes.

[Conf42 Kube Native 2022](https://www.conf42.com/kubenative2022) went out on October 20, 2022 with 13 talks, and the common thread was the gap between Kubernetes as designed and Kubernetes as lived in. Developers can't run the whole system on a laptop any more, manifests outgrew the people who write them, users turn out to be certificates, and monitoring bills grow faster than clusters. Speakers from Okteto, AWS, Red Hat, StreamNative, groundcover, Kubeshop, SphereEx, Spectrum Labs and Infra each took one of those gaps and showed what they do about it.

All 13 are on the [event page](https://www.conf42.com/kubenative2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrCXmMskCiu1Pfv2NDKvM6qd).

## Did microservices make developers happier?

[Arsh Sharma](https://www.conf42.com/Kube_Native_2022_Arsh_Sharma_shifting_microservices) of Okteto, a contributor to the Kubernetes project, asked the uncomfortable question in his title. Microservices are interwoven, so bringing the application up locally no longer looks anything like production, and even after a developer spends the time configuring every service, there is no guarantee it behaves the same way in the cluster. His answer is the cloud development environment: deploy the application to a Kubernetes cluster first, then develop against the real thing.

[Megha Kadur](https://www.conf42.com/Kube_Native_2022_Megha_Kadur_become_devops_engineer), a tech YouTuber who moved into DevOps after three years in electronics and communication engineering, gave the beginner's map: cloud platforms, containers, Kubernetes, CI/CD and infrastructure as code, with the resources that helped her get there.

## Can we stop writing YAML by hand?

Two talks attacked manifests from different sides. [Abhishek Gupta](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code) of AWS toured CDK for Kubernetes (cdk8s) in Go: constructs such as deployments, services and ingresses combine into charts, the code synthesises plain YAML, and what you do with that manifest afterwards is up to you. His point was that things get verbose fast with the basic constructs, and that is where higher-level cdk8s-plus APIs earn their keep.

[Ole Lensmar](https://www.conf42.com/Kube_Native_2022_Ole_Lensmar_edit_debug__secure_k8s_anifests), CTO of Kubeshop, stayed with the YAML and taught how to live with it: what a manifest is, how API version and kind identify objects, how files bundle several resources, and the best practices for editing, validating, debugging and securing them before they reach a cluster. [Utibeabasi Umanah](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) of Matrica Labs then showed where those manifests should live: in Git, deployed by Argo CD, which gives faster and safer deployments, traceability and a way to eliminate configuration drift.

## Scaling, users and secrets

[Rob Richardson](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) of Jetpack.io explained horizontal autoscaling properly: the three metrics APIs behind it (resource, custom and external), how the metrics server, cAdvisor and the Prometheus adapter feed them, and why the right metric depends entirely on the workload. Scale to zero is possible with Knative or KEDA, though with a single microservice it may be simpler to leave it running.

[Matt Williams](https://www.conf42.com/Kube_Native_2022_Matt_Williams_homelab_sso), evangelist at Infra, made the case for single sign-on even in a homelab, a place whose limit he defines by your budget and the approval levels of your significant other. "Everything in Kubernetes is a resource, and there's no resource for users," Matt Williams said at Conf42 Kube Native 2022. Creating one by hand means keys, certificate signing requests and a kubeconfig file to distribute; Infra, which is open source, automates the lot.

[Jose Manuel Ortega](https://www.conf42.com/Kube_Native_2022_Jose_Manuel_Ortega_sharing_secret_keys_docker_containers_k8s), a security researcher, covered how to share secret keys safely in Docker and Kubernetes, from Sealed Secrets, which encrypts data only its controller can decrypt, to external managers such as HashiCorp Vault and Azure Key Vault.

## Who watches the cluster, and at what cost?

[Shahar Azulay](https://www.conf42.com/Kube_Native_2022_Shahar_Azulay_cloudnative_observability_distributed_architectures), CEO of groundcover, started from a striking adoption gap: almost 60% of teams monitor their infrastructure, but only 22% use an APM solution of any kind. His explanation is cost. Centralised architectures ship and store so much raw data that monitoring becomes unbearable, so he argued for edge observability, where an eBPF agent computes metrics like API latency on the node instead of sending every span to a vendor.

[Twinkll Sisodia](https://www.conf42.com/Kube_Native_2022_Twinkll_Sisodia_kubernetes_cluster_monitoring) of Red Hat gave the hands-on version on OpenShift: an application, the observability operator installing Prometheus and Alertmanager with alerts to Slack, then the Grafana operator and custom dashboards on top.

## Data workloads on Kubernetes

The data talks were the most concrete. [David Joyce](https://www.conf42.com/Kube_Native_2022_David_Joyce_scalable_data_pipelines_argo_workflows) of Spectrum Labs showed a framework on Argo Workflows that sizes elastic Spark clusters from a couple of lines of configuration, using how long one record takes to process. In his demo a job over a couple of hundred thousand records ran in nine minutes on five executors. [Tim Spann](https://www.conf42.com/Kube_Native_2022_Tim_Spann_realtime_pulsar_apps_k8) of StreamNative built real-time apps with Apache Pulsar and Pulsar Functions on Kubernetes, scaled with the number of messages. [Trista Pan](https://www.conf42.com/Kube_Native_2022_Trista_Pan_oltp_computing_traffic_governance_aas), co-founder and CTO of SphereEx, presented the database mesh idea with Apache ShardingSphere: sharding, read/write splitting to replicas and traffic governance between applications and databases, run on Kubernetes.

## Thanks to the sponsors

[Okteto](https://www.okteto.com/) was the gold sponsor and [groundcover](https://www.groundcover.com/) the silver sponsor, and both put a speaker on stage. Media partners included [Kube Careers](https://kube.careers/), [Kube Events](https://kube.events/), [VMBlog](https://vmblog.com), [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com) and [AWS](https://aws.amazon.com/).

The series came back as [Conf42 Kube Native 2023](https://www.conf42.com/kubenative2023), with a little less YAML every year.
