# One External Secrets Operator for the whole cluster fleet, not one per cluster

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/external-secrets-sveltos-cluster-fleet

In short: Gianluca Mardente (Cisco Systems) at Conf42 Cloud Native 2024 on syncing secrets once into a management cluster and fanning them out to a fleet with Sveltos

The External Secrets Operator works beautifully on one Kubernetes cluster. Install it on fifty and you have fifty copies of the credentials it uses to reach your secrets manager, and fifty places to update when they rotate. At Conf42 Cloud Native 2024, Gianluca Mardente, Principal Engineer at Cisco Systems, shows a tidier pattern: run the operator once in a management cluster, and let Sveltos, a Kubernetes add-on controller, distribute the resulting secrets to every managed cluster.

It is a short, focused talk: one problem, two open source tools, one architecture. Good value if you run a fleet.

## Why use a secrets manager at all?

He covers the basics quickly. A secret is anything you want kept confidential: API keys, passwords, certificates, SSH keys. A secrets management system gives you strong encryption (never plaintext, authorised users only), one place to create, rotate and delete secrets, and audit logs of who accessed what and when. That last one matters for compliance and is where any incident investigation starts.

The catch is that the secrets manager does not live in your cluster, so something inside the cluster has to bridge the gap.

## How does External Secrets Operator do it?

The External Secrets Operator is an open source operator that integrates with AWS Secrets Manager, HashiCorp Vault, Google Secret Manager, Azure Key Vault, IBM Cloud Secrets Manager and more. Given credentials for, say, Google Cloud Secret Manager, it creates a native Kubernetes Secret with matching content, and when you update the value in the secrets manager (the only place you should edit it) it notices the drift and updates the Kubernetes Secret.

## What breaks with a fleet?

The obvious move is one operator per cluster. "But that is the wrong approach. It's not scalable and error prone," Gianluca Mardente said at Conf42 Cloud Native 2024. You configure it N times, and a credential change means N updates.

## Sveltos does the fan-out

Sveltos runs in a management cluster. It has built-in support for Cluster API clusters, which it discovers on its own, and other clusters (GKE, Civo, Rancher and more) can be registered. Its only requirement is network connectivity from the management cluster to the managed ones.

What gets deployed where is declared in a ClusterProfile custom resource:

- **clusterSelector**, a label selector picking target clusters, for example every cluster carrying a given environment label.
- **helmCharts**, deployed to every matching cluster (his example installs Kyverno 2.6.0).
- **kustomizationRefs**, directories of Kustomize files that Sveltos renders and applies.
- **policyRefs**, ConfigMaps or Secrets whose data holds Kubernetes resources in YAML or JSON.

Anything can also be a template, instantiated at deploy time from resources in the management cluster. The slides note that Sveltos needs the right RBAC to fetch those resources.

## The combined flow

Put both tools in the management cluster. External Secrets Operator syncs a secret from Google Cloud Secret Manager into the management cluster; Sveltos watches that Secret and copies it into every managed cluster, in his demo a GKE cluster and a Cluster API one. Update the value in Secret Manager and the change ripples through: the operator updates the management copy, Sveltos sees the change and updates every managed cluster.

One source of truth, one set of credentials for the secrets manager, and a fleet that stays in sync. The trade-off, which the talk doesn't dwell on, is that the management cluster now holds every secret the fleet needs, so it deserves the strictest protection you have.

## Who should watch

Platform engineers running more than a handful of clusters, especially with Cluster API. If you have one cluster, the External Secrets Operator half is a fine primer and you can stop there.

## Related Conf42 talks

- Alain Lompo on [managing secrets with HashiCorp Vault in Kubernetes clusters](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters) at Conf42 Cloud Native 2023.
- Alex Soto on [Kubernetes secrets](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret) at Conf42 DevSecOps 2023.
- Sam Gabrail on [secrets management with GitOps, Argo CD and the Vault injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector).

[Watch Gianluca Mardente's talk](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes)

[Watch the talk on YouTube](https://youtu.be/CrwG62X27fA).

## Watch the talk

[Scaling Secrets in Kubernetes: A Secure Multi-Cluster Approach](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
