# One operator, four secret stores, and developers who never see the value

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/external-secrets-operator-vault-to-pod

In short: Jhonnatan Gil Chaves (AppGate) at Conf42 DevSecOps 2021 on syncing cloud and Vault secrets into Kubernetes with External Secrets Operator

Every cloud has its own secret store, and Kubernetes has its own Secret object, and the glue between them is where passwords end up in Git. At Conf42 DevSecOps 2021, Jhonnatan Gil Chaves, DevOps Engineer at AppGate, showed how the External Secrets Operator pulls secrets from AWS, Azure, Google Cloud or HashiCorp Vault into a cluster, and how that lets the security team own the values while developers only ever reference a name.

It is an introductory talk with a live demo, aimed at teams that have Kubernetes running and secrets scattered across providers.

## Which secret stores does it cover?

He starts with a tour of the four backends most teams will meet:

- **AWS Systems Manager Parameter Store**: hierarchical storage for configuration and secrets, stored as plain text or encrypted with a key managed in AWS, readable from Lambda, EC2 or a cluster through IAM users and roles. Read-only access for the application, write access for the security team.
- **Azure Key Vault**: vaults for software- and HSM-backed keys, secrets and certificates, plus managed HSM pools for HSM-backed keys only, with access controlled by Azure RBAC.
- **Google Cloud Secret Manager**: a central place and single source of truth for API keys, passwords and certificates, with audit across Google Cloud.
- **HashiCorp Vault**: a unified interface to any secret, encrypted before it hits storage, with an audit log, running on premises or in the cloud. He suggests a separate cluster just for Vault, owned by the security team, with dev, staging and production kept apart.

The common thread across all four is granular access: the security team updates the secret, the application reads it, and nobody in between needs to.

## Where does Kubernetes fit?

A Kubernetes Secret keeps sensitive data out of the pod spec and the container image, and reaches the container as an environment variable, a file or a mounted path, depending on how the application was built. What Kubernetes does not do is fetch that value from your cloud's store. That is the job of the External Secrets Operator: an operator, following the Kubernetes control loop, that reads from the external API and writes the value into a native Secret.

The architecture is three steps. Define the secret in your provider, describe in YAML where to fetch it from, then consume the resulting Secret in your workload.

## What does the demo show?

The live part uses Vault as the backend:

1. Create a secret in Vault.
2. Add the external-secrets Helm repository and install the chart into its own `external-secrets` namespace.
3. Create a Kubernetes Secret holding the Vault token, and a SecretStore that points at the Vault server and path and authenticates with that token.
4. Apply an ExternalSecret that references the store, fetches one property from the Vault secret and writes it into a new Kubernetes Secret.
5. Deploy an nginx pod that reads the value through `secretKeyRef` into an environment variable, then confirm with `kubectl describe` that it arrived.

He splits the YAML deliberately. The token file belongs to the security team, the SecretStore configuration to operations, and developers only reference the synced Secret in their deployment. Developers and IT never learn the database password, as Jhonnatan Gil Chaves said at Conf42 DevSecOps 2021: "Just the secure team and the application. No more."

One caveat for anyone copying the demo: the Vault token used is the root one, which is fine on a laptop and a bad idea anywhere else. In production you would give the operator a scoped auth method and policy.

## Who should watch

Platform and DevOps engineers new to Kubernetes secrets who want to see the External Secrets Operator wired up end to end in under half an hour. If you already run it across clusters, you will not find much new here.

## Related Conf42 talks

- Michael Levan on [Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault) at Conf42 Cloud Native 2023.
- Alex Soto on [Kubernetes secrets](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret) at Conf42 DevSecOps 2023.
- Gianluca Mardente on [scaling secrets in Kubernetes](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes) at Conf42 Cloud Native 2024.

[Watch Jhonnatan Gil Chaves's talk](https://www.conf42.com/DevSecOps_2021_Jhonnatan_Gil_Chaves_secrets_cloud_kuberentes)

[Watch the talk on YouTube](https://youtu.be/qfUbp7uJqWw).

## Watch the talk

[Manage secrets across cloud on Kubernetes](https://www.conf42.com/DevSecOps_2021_Jhonnatan_Gil_Chaves_secrets_cloud_kuberentes) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
