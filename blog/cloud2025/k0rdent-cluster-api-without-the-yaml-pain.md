# k0rdent wraps Cluster API so one manifest builds a cluster anywhere

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/k0rdent-cluster-api-without-the-yaml-pain

In short: Mirantis engineer Bharath Nallapeta at Conf42 Cloud Native 2025 demos k0rdent, open source multi-cloud Kubernetes provisioning on Cluster API and Sveltos.

Cluster API is the right abstraction for provisioning Kubernetes everywhere, and also a lot of YAML. At Conf42 Cloud Native 2025, Bharath Nallapeta, Senior Software Engineer in the open source program office at Mirantis, introduced k0rdent, an open source project from Mirantis that packages Cluster API, provider controllers, Sveltos and an observability stack so a platform team can describe a cluster in one resource and get it on AWS, Azure, OpenStack or vSphere.

To be clear about scope: this is a project introduction plus a live demo, given by one of the people building it. It's a good look at how the pieces fit, not a neutral comparison with other tools.

## Platform teams need self-service, not a bigger DevOps team

Bharath's framing is platform engineering. Kubernetes started simple, the ecosystem grew, and now even experienced people find it complex. Enterprises want developer self-service, operational simplicity, customisation without changing the core model, visibility and control for admins, and security and compliance. A DevOps team as big as the development team doesn't scale, so the platform has to do the work.

He then lays out the usual options: do nothing and watch the cloud bill grow, assemble open source tools yourself and pay the integration learning curve, or buy a proprietary product and discover the lock-in a few years later. k0rdent is pitched as the enterprise-grade open source fourth option.

## Three jobs, mostly upstream parts

The architecture has three parts:

- **Cluster management** uses upstream Cluster API controllers plus the cloud-specific providers (CAPA for AWS, CAPZ for Azure, CAPV for VMware and so on), with k0s and k0smotron at the core of the management cluster.
- **State management** uses Sveltos, which deploys applications and add-ons across clusters. Want cert-manager on every cluster? Add it to the configuration and Sveltos puts it there, with an agent in each child cluster talking back to the management cluster.
- **Observability** ships in the package, so you don't have to wire up a monitoring stack per cluster.

Three custom resources tie it together. A ClusterDeployment describes one cluster and references a ClusterTemplate (per cloud: AWS, EKS, Azure, AKS, OpenStack, vSphere) and any ServiceTemplates for the add-ons you want installed.

## The demo: four clouds, one shape of manifest

Installation is a Helm chart into any management cluster; Bharath uses kind on a laptop. After `helm install`, the controllers, k0smotron and the rest are running, and listing cluster templates shows the pre-packaged options.

He then walks through what you supply per provider: a secret with credentials, a credential object, and a cluster identity (an Azure service principal, AWS keys, OpenStack variables). The ClusterDeployments themselves are short: template, credential, and a config block for control plane and workers. One of his Azure clusters uses a GPU instance type and comes up with an NVIDIA Tesla T4 worker; changing that is a matter of picking a different instance size.

Underneath, ordinary Cluster API objects appear (AWSCluster, AzureCluster, OpenStackCluster and their machines), which is reassuring if you already know CAPI. Kubeconfigs for each child cluster land as secrets in the `kcm-system` namespace; export one and you're in.

## Who should watch

Platform engineers who have looked at Cluster API and winced at the setup, and teams running Kubernetes across more than one cloud or on-prem. If you need a single cluster on one provider, a managed service is still the simpler answer.

## Related Conf42 talks

- [Gianluca Mardente on managing Kubernetes add-ons across clusters](https://www.conf42.com/DevOps_2023_Gianluca_Mardente_kubernetes_addons_multiple_cluster_runtime_state), from the author of Sveltos, the state layer k0rdent uses.
- [Andrei Novoselov on managing Kubernetes on OpenStack Magnum with Cluster API](https://www.conf42.com/Cloud_Native_2023_Andrei_Novoselov_managing_k8s_openstack_magnum_cluster_api), CAPI on a private cloud.
- [Steve Judd on going from zero to hero as a platform engineer](https://www.conf42.com/Cloud_Native_2023_Steve_Judd_zero_to_hero_platform_engineers), the role this tooling is built for.

[Watch Bharath Nallapeta's talk](https://www.conf42.com/Cloud_Native_2025_Bharath_Nallapeta_cluster_provisioning_scale)

[Watch the talk on YouTube](https://youtu.be/Cc1ztDpyim0).

## Watch the talk

[Simplifying Cluster Provisioning at Scale: A Cloud-Native Tool for the mass, k0rdent](https://www.conf42.com/Cloud_Native_2025_Bharath_Nallapeta_cluster_provisioning_scale) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
