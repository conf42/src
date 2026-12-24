# Kubernetes Secrets sit in etcd as base64, so run Vault next to them

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/vault-helm-install-unseal-aks

In short: Michael Levan at Conf42 Cloud Native 2023 on why default Kubernetes Secrets aren't safe and how to install and unseal HashiCorp Vault with Helm

Anyone who can read etcd can read your Kubernetes Secrets. At Conf42 Cloud Native 2023, Kubernetes trainer and consultant [Michael Levan](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault) made the short case for moving secrets to a third-party store, picked HashiCorp Vault for a reason more teams should use (it's the boring, heavily supported option), and installed and unsealed it live on a managed cluster.

Set expectations: this is a short, hands-on session, and it stops once Vault is running and unsealed. The title promises secret management the right way; what you get is the first step, done cleanly. Injecting secrets into pods is left for another day.

## What's actually wrong with Kubernetes Secrets?

Levan starts with a broader definition than usual. Secrets aren't only passwords and API keys; "secrets are really anything that you don't want in plain text," Levan said at Conf42 Cloud Native 2023, even a username you'd rather keep paired with its password.

Kubernetes has a Secret resource in its core API group, but by default those values are stored unencrypted in etcd, the cluster's data store, as plain base64. So a service account, an engineer or an attacker with access to etcd has your secrets. For production, he recommends a third-party secrets provider, and points out that the Kubernetes documentation itself says much the same.

## Why Vault, of all the options?

Not because it's new. You can deploy it without paying anything, and there's a deep pile of documentation, getting-started guides, production write-ups, videos and courses. "I'm always thinking about not what the latest and greatest is, but what's actually supported heavily," he said of his consulting work. A tool with that much community knowledge behind it is easier to run well, and easier to hand over.

## The install, step by step

He uses Helm rather than raw manifests, so the release can be versioned, upgraded and rolled back.

1. Add the HashiCorp Helm repo.
2. Install the vault chart as a release named vault, with the UI enabled, the UI service type set to LoadBalancer, into a vault namespace created on the fly.
3. Watch the namespace with kubectl. The pod reaches Running but shows 0/1 ready, which is the first thing that confuses newcomers.

He's on AKS, but notes any managed Kubernetes service works the same way. Opening the load balancer IP on port 8200 shows the Vault UI, up but sealed, which explains the 0/1.

## Unsealing, from outside the pod

Instead of shelling into the container, he runs `vault operator init` through kubectl exec. That prints the unseal keys and the initial root token. Then he runs the unseal command three times with three different keys, and the status ticks from one of three to two of three to unsealed. Back in the UI, the root token logs him in, and the pod finally reports ready.

It's the part of Vault that trips people up the first time, the idea that a running Vault server is not yet a usable one, and seeing it on a real cluster makes it click. In production you'd keep those keys and that root token far away from a terminal recording.

## Who should watch

Kubernetes users who have never deployed Vault and want to see the minimum path to a working, unsealed instance. If you need the next steps, Kubernetes auth, policies and the agent injector, watch the companion talk below.

## Related Conf42 talks

- Alain Lompo on [HashiCorp Vault internals and the agent injector in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters) at the same event.
- Sam Gabrail on [secrets management in GitOps with Argo CD and the Vault injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at Conf42 DevSecOps 2023.
- Bojan Vrhovnik on [secrets, revisions and Dapr in Azure Container Apps](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/uar5n0HsU-s).

## Watch the talk

[Kubernetes Secret Management The Right Way With Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
