# Conf42 Kube Native 2023: ambient mesh, less YAML and kinder dev loops

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kube-native-2023-roundup-less-yaml-more-mesh

In short: The Conf42 Kube Native 2023 roundup - 21 talks on sidecar-less meshes, zero trust, GitOps, developer experience, cost and a £34bn card data platform.

[Conf42 Kube Native 2023](https://www.conf42.com/kubenative2023) went out on September 28 with 21 talks, and three of them were about the same thing: Istio's ambient mode, which takes the sidecar out of the service mesh. That says a lot about where Kubernetes was in 2023. The cluster itself had become the boring part; the conversation had moved to the layers around it, meshes, zero trust, GitOps, the developer's inner loop, and the bill at the end of the month.

Speakers came from Google, AWS, Teleport, JFrog, VMware, Veeam, Sonar, Globant, WSO2, Hasura, Ambassador Labs, Kubeshop, Kubefirst, HackerRank, IMESH, CVS Health, Dojo and Dojo & Co.

## Is the sidecar-less mesh ready?

[Abdel Sghiouar](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh) of Google gave the introduction to ambient mesh: why sidecars were the default, what a per-node ztunnel and HBONE tunnelling (a single mTLS connection using HTTP CONNECT) change, and why it can beat sidecars on performance while staying compatible with existing sidecar-based meshes. [Md Azmal](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) of IMESH framed the same architecture as a zero trust story with smaller cloud bills: ztunnel for the secure overlay, waypoint proxies for layer 7, and no changes to existing workloads to adopt it.

[Rob Richardson](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh) of The Church of Jesus Christ of Latter-day Saints asked the question that should come first: do you need a mesh at all? His talk compares Linkerd and Istio with live demos and gives you the vocabulary to justify, or decline, the investment.

## Trust nothing, scan everything

[Jonathan Vila](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach) of Sonar opened with more than 4,000 data breaches in 2021 exposing 22 billion records, then demoed zero trust for Quarkus microservices with Istio on a local cluster, enforcing identity validation on every service without touching a line of Java. [Jacob Beasley](https://www.conf42.com/Kube_Native_2023_Jacob_Beasley_m9sweeper_open_source_security_platform) showed M9sweeper, an open source platform that bundles CNCF-recommended tools for image scanning, cluster scanning, pen tests, policy and intrusion detection, with a blunt baseline: don't expose your API server on the internet and don't make everybody an administrator.

[Julia Furst Morgado](https://www.conf42.com/Kube_Native_2023_Julia_Furst_Morgado_kubernetes_virtualization_admin) of Veeam translated Kubernetes for people who already run virtualisation: compute, storage and networking, mapped concept by concept, for teams heading into hybrid estates.

## How much YAML does one engineer need?

Less, said [Robert Hoffmann](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) of AWS, who introduced CDK8s for describing deployments in Python, TypeScript, Java or Go, turning CRDs into classes and getting real abstractions instead of copy-pasted manifests. [Frederic Harper](https://www.conf42.com/Kube_Native_2023_Frederic_Harper_git_sht_done) of Kubefirst made the GitOps case with the repository structure that runs his own cluster, secrets in HashiCorp Vault and the pull-based CD that makes Git the source of truth. [Anuruddha Liyanarachchi](https://www.conf42.com/Kube_Native_2023_Anuruddha_Liyanarachchi_network_services_realworld_ballerina) of WSO2 pitched Ballerina, a language with network primitives built in, for services that are mostly integration, and [Akshay Bhat](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility) of Hasura showed GraphQL with Hasura as the data layer for Kubernetes workloads.

## Why is the inner loop so slow?

[Edidiong Asikpo](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) of Ambassador Labs named the gap: containers made the build, push and test cycle slower, and a slow inner dev loop hurts everyone. Telepresence bridges local machine and cluster through a two-way proxy, with global and personal intercepts. [Karan Jagtiani](https://www.conf42.com/Kube_Native_2023_Karan_Jagtiani_devops_serverless_knative) of HackerRank built serverless on his own cluster with Knative and explained when that beats the cloud provider's offering.

Testing and debugging had their own track. [Ram Mohan Rao Chukka](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing) of JFrog told how a move from waterfall to daily releases pushed his team to KUTTL for end-to-end tests developers actually run locally, so nobody has to ask who broke the build. [Maria Ashby](https://www.conf42.com/Kube_Native_2023_Maria_Ashby_troubleshooting_demystified_workflow) of Kubeshop shared five troubleshooting practices with Botkube bringing cluster alerts and commands into Slack, Teams, Discord or Mattermost, and [Jhonnatan Gil Chaves](https://www.conf42.com/Kube_Native_2023_Jhonnatan_Gil_Chaves_observability_metrics_open_source_tools) of Globant toured metrics, logs and traces with open source tools.

## What do platforms at scale look like?

Gold sponsor Teleport brought the most specific architecture of the day. [Stephen Levine](https://www.conf42.com/Kube_Native_2023_Stephen_Levine_scaling_multi_cluster) described Teleport Cloud: a dedicated Teleport instance per customer on EKS clusters in six regions, more than 100,000 ultra-long-lived reverse tunnels, and why plain GitOps wasn't enough for coordinated upgrades, so the team built a narrow tool of its own, a sync controller.

[Sandeep Mehta](https://www.conf42.com/Kube_Native_2023_Sandeep_Mehta_businesscritical_data_platform_process_card_transactions) of Dojo described the self-serve data platform behind more than £34bn in card transactions, on GKE, under PCI rules and strict SLAs, with autoscaling as a core part of the design. [Antoni Ivanov](https://www.conf42.com/Kube_Native_2023_Antoni_Ivanov_devops_data_ml_engineering) of VMware argued that data applications are applications too, and need APIs and data contracts mapped onto the DevOps cycle.

## Metrics, money and the people using it

[Michael Levan](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization) covered cost and resource optimisation, with the sensible caveat that saving money stops being a win once performance degrades. [Joel Tosi](https://www.conf42.com/Kube_Native_2023_Joel_Tosi_metrics_matter_easy_impactful) of Dojo & Co, tired of being the person who says all metrics are bad, moved organisations from simple to directional to economic metrics, with Shewhart's control charts to separate common-cause from special-cause variation. And [Erissa Duvall](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101) of CVS Health gave an accessibility testing 101 built on the W3C guidelines, a reminder that the people using what the cluster serves are the point.

## Thanks to the sponsors

[Gcore](https://gcore.com/) and [Teleport](https://goteleport.com/) were the gold sponsors, with [unpack.tech](https://www.unpack.tech/) as newsletter partner, alongside media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Kube Careers](https://kube.careers/), [Kube Events](https://kube.events/), [Infosec Conferences](https://infosec-conferences.com) and [CodeCrafters](https://codecrafters.io/?r=2qF).

Every talk is on the [Conf42 Kube Native 2023 page](https://www.conf42.com/kubenative2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAsq4jEk8yDtEYUPWqyqZa5). The series returned a year later as [Conf42 Kube Native 2024](https://www.conf42.com/kubenative2024).
