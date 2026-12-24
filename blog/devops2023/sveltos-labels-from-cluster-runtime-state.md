# Let the cluster's Kubernetes version pick its add-ons, not a human with kubectl label

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/sveltos-labels-from-cluster-runtime-state

In short: Gianluca Mardente (Cisco Systems) at Conf42 DevOps 2023 on Sveltos, which deploys add-ons across many clusters and relabels them from runtime state

Running ten or a hundred Kubernetes clusters is easy now; keeping the same CNI, policy engine and other add-ons consistent across all of them is not. Gianluca Mardente, Principal Engineer at Cisco Systems, used his Conf42 DevOps 2023 talk to introduce Sveltos, his open-source project that deploys add-ons from one management cluster to every cluster matching a label selector, and that can set those labels itself based on what each cluster is actually running.

It is a short, focused tour of the project's core objects, illustrated with a Kyverno, Calico and Gatekeeper example.

## Where does Sveltos run?

Sveltos is installed in a management cluster and manages add-ons in the clusters it can reach. It has built-in support for Cluster API, so any Cluster API-provisioned cluster is picked up with no extra steps. Other clusters, such as GKE or EKS, are registered with Sveltos and get their own SveltosCluster resource in the management cluster.

## One ClusterProfile, many clusters

The main object is the ClusterProfile. Its spec has two parts: a cluster selector, which is a plain Kubernetes label selector, and a list of Helm charts. His example selects clusters labelled environment production and deploys the Kyverno chart, version 2.5.0. Label two workload clusters, and Sveltos notices the match and installs Kyverno on both.

Per-cluster values come from the management cluster at deploy time. For Calico, the profile tells Sveltos to read the pod CIDR from the Cluster instance's spec (the clusterNetwork pod CIDR blocks) at the moment it installs Calico. Besides the Cluster object, Sveltos can read from the infrastructure provider instance, the KubeadmControlPlane and Secrets.

## What happens when someone kubectl-deletes an add-on?

Sveltos installs an agent in each managed cluster with one job: watch every resource Sveltos deployed and report changes. In the demo an admin runs kubectl delete on the Kyverno deployment. The agent flags the drift, the management cluster reconciles, and Kyverno comes back. In Mardente's words, "there is absolutely no admin intervention that is needed."

## Classifiers: labels from runtime state

The part that sets Sveltos apart is the Classifier. With hundreds of clusters, he argued, "we cannot expect those management cluster admin to be the only one in charge of setting the labels on each clusters." A Classifier describes a runtime condition and the labels a matching cluster should get.

His example: one Classifier matches Kubernetes versions from 1.24 up to (but not including) 1.25 and adds the label gatekeeper=v3-9; a ClusterProfile for that label installs Gatekeeper 3.9.0. A second Classifier matches 1.25 and above and sets gatekeeper=v3-10, tied to a profile with Gatekeeper 3.10.0. Upgrade one cluster from 1.24.2 to 1.25.2 and the chain runs on its own: the cluster stops matching the first Classifier, gets the new label, matches the other profile, and Gatekeeper is upgraded. Nobody has to remember to relabel a cluster after an upgrade, which is exactly the step people forget. Classifiers can also match on any Kubernetes resource present in the cluster, not only the version.

## Snapshots and rollback

A Snapshot resource tells Sveltos to record the deployed configuration on a schedule (hourly in his example). With sveltosctl, the CLI he wrote for the project, you can diff two snapshots and roll the configuration back to an earlier one. The abstract also describes a DryRun mode that previews which charts and resources would change in which clusters; the talk itself doesn't demo it.

## Who should watch

Platform teams running Cluster API or a fleet of managed clusters who are tired of per-cluster add-on scripts. If you already run Argo CD ApplicationSets or Flux, the Classifier idea is the part worth stealing. Docs and examples live at projectsveltos.io and github.com/projectsveltos.

## Related Conf42 talks

- Gianluca Mardente on [scaling secrets in Kubernetes](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes) at Conf42 Cloud Native 2024.
- Ismael Hommani and Clement Loiselet on [Flux or Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd), from the same event.
- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.

[Watch Gianluca Mardente's talk](https://www.conf42.com/DevOps_2023_Gianluca_Mardente_kubernetes_addons_multiple_cluster_runtime_state)

[Watch the talk on YouTube](https://youtu.be/Xi2HvRfaNYI).

## Watch the talk

[Manage Kubernetes addons for multiple cluster using runtime state](https://www.conf42.com/DevOps_2023_Gianluca_Mardente_kubernetes_addons_multiple_cluster_runtime_state) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
