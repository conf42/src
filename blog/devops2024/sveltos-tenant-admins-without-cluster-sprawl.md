# Sveltos hands tenants their clusters with a label and a namespace

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/sveltos-tenant-admins-without-cluster-sprawl

In short: Gianluca Mardente (Cisco) at Conf42 DevOps 2024 on Sveltos, which lets platform admins grant tenant admins scoped add-on control from one cluster

Running one Kubernetes cluster is a job. Running forty, each needing Kyverno, Calico, a gateway and whatever the tenants want this week, is a different job. At Conf42 DevOps 2024, Gianluca Mardente, Principal Engineer at Cisco, showed how [Sveltos](https://www.conf42.com/DevOps_2024_Gianluca_Mardente_centralised_access_management) lets a platform admin drive add-ons across a fleet from a single management cluster, and then hand slices of that fleet to tenant admins without letting them step on each other.

It is a short, focused talk: a tour of the CRDs, a couple of worked examples, no detours.

## What problem is Sveltos actually solving?

The starting point is one most platform teams will nod at. "We all know that kubernetes by itself is not a complete solution," Gianluca Mardente said at Conf42 DevOps 2024. A production cluster needs a pile of add-ons around it, and multiply that by a fleet and the add-ons become the work.

Sveltos runs in a management cluster. Anything built with Cluster API is discovered automatically; other clusters (GKE, Civo, Hetzner, Rancher RKE2 are the examples on screen) can be registered by hand. The only hard requirement is network connectivity from the management cluster to each managed one.

## A ClusterProfile is a label selector plus a shopping list

The main CRD is `ClusterProfile`, and its spec has four fields:

- `clusterSelector`: a plain Kubernetes label selector over the managed clusters.
- `helmCharts`: charts to install, in his example Kyverno at a pinned version.
- `kustomizationRefs`: sources (a Git repo path, say) that Sveltos runs through Kustomize and deploys.
- `policyRefs`: ConfigMaps or Secrets holding raw resources in YAML or JSON, such as a GatewayClass, a namespace and a Gateway for Contour.

The demo is the satisfying part. Label a workload cluster `env=production` and Sveltos notices it now matches the profile and installs the add-ons. Label a second one and the same happens there. No pipeline per cluster, no loop in a shell script.

## Templates that read from the management cluster

What he pitched as the differentiator is templating. Helm values and raw YAML can be written as templates and filled in from resources in the management cluster. His example installs Calico on every production cluster, pulling the pod CIDR block from the Cluster API `Cluster` object that represents the target. By default Sveltos can see the Cluster, SveltosCluster, infrastructure provider and KubeadmControlPlane instances; with extra RBAC it can fetch anything, such as a Secret holding autoscaler settings.

## How do tenants get access without getting everything?

Two models, depending on whether tenants get whole clusters or share them.

**Dedicated clusters.** The platform admin keeps `ClusterProfile` objects, which can match clusters in any namespace. Each tenant gets a namespace, and writes `Profile` objects there. A `Profile` is the same shape as a `ClusterProfile` but namespaced, so it can only match clusters living in that tenant's namespace. In his words, "two tenants do not interfere with each other."

**Shared clusters.** Here Sveltos adds a `RoleRequest` CRD. It selects clusters by label, references ConfigMaps or Secrets holding ClusterRoles and Roles, and names the admin who gets them. Sveltos then needs to know who created each profile, which it reads from a `projectsveltos.io/admin-name` label. Rather than trust tenants to set it honestly, the platform admin can use an admission controller; Sveltos ships a Kyverno ClusterPolicy that stamps the label from the creating service account.

The closing example ties it together. The `eng` admin gets full access to clusters labelled `env=pre-release`. A profile from `eng` that deploys Kyverno to pre-release clusters goes through. The same admin aiming at `env=production` gets blocked for not having the permissions. That's the whole access model, and it fits on a whiteboard.

## Who should watch

Platform engineers with more than a handful of clusters and more than one team asking for things on them, especially anyone already on Cluster API. If you're comparing Sveltos with Argo CD or Flux for add-on delivery, this gives you the multi-tenancy side of the picture quickly. Don't expect benchmarks or a production war story; it is a feature walkthrough by one of the people building it.

## Related Conf42 talks

- Andrei Novoselov on [managing Kubernetes on OpenStack Magnum with Cluster API](https://www.conf42.com/Cloud_Native_2023_Andrei_Novoselov_managing_k8s_openstack_magnum_cluster_api) at Conf42 Cloud Native 2023.
- Graziano Casto on [policy-based RBAC and authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.
- Lahiru De Silva on [Kubernetes multi-tenancy isolation](https://www.conf42.com/DevSecOps_2026_Lahiru_De_Silva_kubernetes_multitenancy_isolation) at Conf42 DevSecOps 2026.

[Watch the talk on YouTube](https://youtu.be/n2lFfxPP6jE).

## Watch the talk

[A Centralised Solution for Access Management Across Multitude of Clusters and Tenants](https://www.conf42.com/DevOps_2024_Gianluca_Mardente_centralised_access_management) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
