# Conf42 Kube Native 2024: frugal clusters, VMs in pods, business dashboards

Conf42 Blog, 2024-09-27. https://www.conf42.com/blog/kubenative2024/kube-native-2024-roundup-frugal-clusters

In short: The Conf42 Kube Native 2024 roundup - 31 talks on EKS cost, KubeVirt, GitOps at scale, schema migrations, business-driven monitoring and runtime security.

[Conf42 Kube Native 2024](https://www.conf42.com/kubenative2024) went out on September 26 with 31 talks, and it was a pragmatic one. Few speakers argued about whether to run Kubernetes; most were busy making it cheaper, moving the last virtual machines onto it, deploying across many clusters without losing track, and checking that the green dashboard means the business is actually working.

Speakers came from AWS, Wix, Netflix, CircleCI, Sysdig, Kubermatic, Kasten by Veeam, WSO2, Zilliz, Amadeus, The Trevor Project and a long list of smaller teams.

## How do you run Kubernetes without burning money?

[Piyush Mattoo and Dariush Azimi](https://www.conf42.com/Kube_Native_2024_Piyush_Mattoo_Dariush_Azimi_karpenter_kubernetes_optimization) of AWS took Werner Vogels' Frugal Architect ideas to Amazon EKS: find underused resources, autoscale properly, mix Spot and Reserved Instances, and watch storage and network costs. [Chakkree Tipsupa](https://www.conf42.com/Kube_Native_2024_Chakkree_Tipsupa_karpenter_kubernetes_scaling) of AWS went deeper on Karpenter for scaling, optimisation and upgrades, and [Yuriy Bezsonov](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) of AWS showed GitOps patterns for production deployments across many clusters.

[Eddie Webbinaro and Moo Olaniyan](https://www.conf42.com/Kube_Native_2024_Eddie_Webbinaro_Moo_Olaniyan_terraform_kubernetes_enterprise_demos) of CircleCI gave the best applied example. Their field engineering team deploys a full customer reference architecture to three AWS regions from scratch with custom Terraform modules and EKS, so a tailored enterprise demo can be requested across all clusters in under 15 minutes.

## What about everything that isn't a container yet?

[Koray Oksay and Batuhan Apaydin](https://www.conf42.com/Kube_Native_2024_Koray_Oksay_Batuhan_Apaydin_kubevirt_vms_kubernetes_workloads) of Kubermatic opened with a CNCF survey figure: only 39% of respondents ran containers for most or all production applications. KubeVirt is their answer for the rest, running virtual machines alongside containers on one platform, with a getting-started path. [Daniil Fedotov](https://www.conf42.com/Kube_Native_2024_Daniil_Fedotov_cloud_native_data_protection_organization) of Kasten by Veeam used Kubernetes tools to organise data protection across the many data services modern apps accumulate, and [Victor Onyenagubom](https://www.conf42.com/Kube_Native_2024_Victor_Onyenagubom_data_security_encryption_kubernetes) covered encryption for data at rest and in transit.

[Rotem Tamir](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations) of Ariga told a developer horror story, set on a sunny day in Tel Aviv, where a product manager asks for one new status on a user entity and the ORM migration goes wrong. His fix is database schema-as-code with Atlas, which detects risky migrations before they run.

## Is the dashboard lying to you?

[Or Rozenzweig](https://www.conf42.com/Kube_Native_2024_Or_Rozenzweig_business_monitoring_pods_monitoring) of Wix argued that pod-level monitoring misses the failures users feel. "The way I see it, monitoring is the gift wrapper you put on before you ship the feature to production," Or Rozenzweig said at Conf42 Kube Native 2024. His talk builds a business-driven Grafana dashboard step by step, tracking KPIs instead of only latency and errors.

[Amir Krayden](https://www.conf42.com/Kube_Native_2024_Amir_Krayden_decoding_incidents_troubleshooting) of Senser dissected a real Kubernetes failure to show why logs mislead without application and infrastructure metrics beside them. [Erwin de Keijzer](https://www.conf42.com/Kube_Native_2024_Erwin_de_Keijzer_gitops_perses_dashboard_visualization) of TrueFullstaq demoed Perses, the GitOps-native dashboard tool for Prometheus, and [Siri Varma Vegiraju](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification) of Microsoft argued for standard schemas and open source tools in multi-cloud observability.

## Securing the runtime

[Aleksandra Drobnjak](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) of Sysdig ran a hands-on threat detection session with Falcosidekick on a pre-built Kali Purple VM. [Venukumar Chirlawar](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered) of Amazon layered encryption, next-generation firewalls, WAFs, IDPS and SIEM for cloud security, and [Ravi Theja Kambhampati](https://www.conf42.com/Kube_Native_2024_Ravi_Theja_Kambhampati_routing_switching_network_infrastructures) of Reailize covered routing and switching for resilient networks. [Pubudu Gunatilaka](https://www.conf42.com/Kube_Native_2024_Pubudu_Gunatilaka_api_governance_kubernetes_api_management) of WSO2 used the Kubernetes Gateway API for API management.

## Developer experience on Kubernetes

[Anita Ihuman](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) of MetalBear showed remocal development, running local code against a real cluster without the rebuild-and-redeploy loop. [Leigh Capili](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development) of Flox gave a Nix primer for cloud-native nerds, with live demos and what he promised would be some performance art. [Anupama Pathirage](https://www.conf42.com/Kube_Native_2024_Anupama_Pathirage_kubernetes_ballerina_deployments) of WSO2 used Ballerina to generate Dockerfiles and Kubernetes YAML from code, and [Abhinav Chunchu](https://www.conf42.com/Kube_Native_2024_Abhinav_Chunchu_golang_k8s_development) of Lowes covered why Go and Kubernetes fit together.

Streaming had two contenders: [Mohamed Moussaoui](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka) of Amadeus pitched NATS against Kafka, and [Bobur Umurzokov](https://www.conf42.com/Kube_Native_2024_Bobur_Umurzokov_jvm_kafka_streaming_data) of GlassFlow built streaming pipelines without the JVM or Kafka. [Tim Spann](https://www.conf42.com/Kube_Native_2024_Tim_Spann_cloud_native_open_source_vector_databases) of Zilliz ran open source vector databases the cloud-native way for RAG and semantic search, and [Jubin Thomas](https://www.conf42.com/Kube_Native_2024_Jubin_Thomas_order_management_scalable_microservices) of Signet Jewelers built order management from microservices.

## Kubernetes with a mission

[Paul Pham and Jesus Alfredo Pizana Espinosa](https://www.conf42.com/Kube_Native_2024_Paul_Pham_Jesus_Alfredo_Pizana_Espinosa_argocd_kubernetes_crisis_intervention) of The Trevor Project gave the talk with the highest stakes. The nonprofit runs crisis services for LGBTQ+ young people by text, SMS and web chat, and used Argo CD, Kubernetes and Redis to expand those services to Mexico. Healthcare talks came from [Deepak Talasila](https://www.conf42.com/Kube_Native_2024_Deepak_Talasila_ai_platforms_cost_transparency) of Google on cost transparency, [Shiva Kumar Chinnam](https://www.conf42.com/Kube_Native_2024_Shiva_Kumar_Chinnam_healthcare_kubernetes_data_processing) of Rialtic on data processing and [Ram Meka](https://www.conf42.com/Kube_Native_2024_Ram_Meka_artificial_intelligence_dialysis_healthcare) of Fresenius Medical Care on AI in dialysis care, with [Vishal Khadake](https://www.conf42.com/Kube_Native_2024_Vishal_Khadake_nlp_kubernetes_applications) of HYR Global Source on NLP in Kubernetes-native apps.

Two talks stepped back from the cluster entirely. [Ramneet Bhatia](https://www.conf42.com/Kube_Native_2024_Ramneet_Bhatia_engineering_launches_highimpact_leadership) of Netflix shared lessons from captaining the launch of paid sharing, and [Chris Gallivan](https://www.conf42.com/Kube_Native_2024_Chris_Gallivan_flow_process_optimization) of Planview argued that the efficiency obsession has us looking for flow in all the wrong places.

## Thanks to the partners

[StarterAI](https://www.starterai.dev/) joined as newsletter partner and [HockeyStick](https://www.hockeystick.show/) as podcast partner, with media partners including [Kube Careers](https://kube.careers/), [Kube Events](https://kube.events/), [Manning](https://www.manning.com) and [Packt](https://www.packtpub.com/).

Every talk is on the [Conf42 Kube Native 2024 page](https://www.conf42.com/kubenative2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrD2RPew0ho0JZ3_8C_VfVxs). The series returned a year later as [Conf42 Kube Native 2025](https://www.conf42.com/kubenative2025).
