# Base64 is not encryption - secrets in Docker and Kubernetes

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/docker-swarm-k8s-sealed-secrets-vault

In short: Jose Manuel Ortega at Conf42 Kube Native 2022 on keeping secrets out of images and repos with Docker secrets, Sealed Secrets and Vault

A Kubernetes Secret manifest stores your password as base64, which anyone with a terminal can reverse in one command. At Conf42 Kube Native 2022, security researcher Jose Manuel Ortega surveys how to keep credentials out of Docker images and source repositories: Docker secrets in Swarm, Kubernetes secrets mounted as volumes, Bitnami's Sealed Secrets for anything you want to commit to Git, and dedicated managers from HashiCorp Vault to the cloud providers' own.

It is a survey talk, a map of the options with the commands for each, rather than a single deep build.

## Why secrets at all?

Ortega starts from the twelve-factor rule that configuration lives in the environment, separate from code. The example is the database connection every app has: hostname, username, password, and a different server for development, testing and production. With secrets, each environment hands the app its own values and the code never needs to know where it is running.

Jose Manuel Ortega said at Conf42 Kube Native 2022 that "secrets play a critical role in security when storing sensitive data separately from application code."

He compares a secrets manager to a personal password manager, working at the application level instead of for a person.

## What do Docker secrets actually do?

Docker's secrets are created and managed separately from applications, follow least privilege and need-to-know access, and hold anything that fits in a string or a binary blob: credentials, SSH keys, TLS certificates. The catch is that they only exist in Swarm mode. A standalone docker run container cannot use them, so the flow is docker swarm init, docker secret create from a file, then a service granted access to it.

Under the hood the managers replicate secrets with Raft, encrypted, and send them over mutual TLS. A service sees the secret as a file in an in-memory filesystem, by default under /run/secrets/ with the secret's name; when the task stops, the decrypted secret is unmounted and flushed from the node's memory. Nodes only get secrets they are managers for or that their running tasks were granted.

His best practices from this part:

- Remove secrets you no longer need with docker secret rm, after stopping the services that use them; Docker refuses to delete a secret a running service holds.
- Rotate rather than delete-and-hope when a live service needs a new value.
- Change the mount target and file mode per service if the app expects the secret at a specific path.
- In Docker Compose, prefer external secrets; a file-based secret bypasses most of the benefits and leaves you protecting that file on every host yourself.

## Kubernetes: volumes and Sealed Secrets

In Kubernetes, kubectl sends the Secret to the API server and it lands in etcd. Mounting it as a volume makes each key appear as a file in the container. The problem is the manifest: base64 values are trivially reversible, so it cannot go into Git as is.

Sealed Secrets is the fix he walks through. A controller in the cluster holds a private key; kubeseal encrypts the Secret with the cluster's public certificate into a SealedSecret resource that only that controller can decrypt. You apply it with kubectl, and the encrypted manifest is safe to push to a repository.

## The heavier tools

For more than Kubernetes-native secrets, Ortega tours the dedicated managers:

- **HashiCorp Vault**: encryption as a service through its transit engine, secrets generated on demand (for example AWS or SQL database credentials), replication across data centres, built-in revocation and access control. On first start it generates an encryption key protected by a master key, split by default into five key shares, any three of which unseal it.
- **Keywhiz**: infrastructure secrets, GPG keyrings, database credentials and TLS keys, with a JSON API, a CLI and an automation API, holding all secrets in memory only.
- **AWS Secrets Manager** with client-side caching libraries and VPC endpoints to keep traffic inside the AWS network, and **Azure Key Vault** for apps on Azure.
- **Akeyless Vault**, adding zero-trust application access and FIPS 140-2 certified app-level encryption.

The conclusion is the one to tape to the monitor: never store secrets in environment variables of the system, in the application or in source control, and pick a manager, because leaked credentials make the whole application vulnerable.

## Who should watch

Developers moving from docker run to an orchestrator who have not yet decided where credentials live, and teams adopting GitOps who need a story for secrets in Git. It is an overview: if you already run Vault in production, the related talks below go further.

## Related Conf42 talks

- Michael Levan on [Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault).
- Alain Lompo on [managing secrets with HashiCorp Vault in Kubernetes clusters](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters).
- Sam Gabrail on [secrets management for GitOps with Argo CD and the Vault injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector).

[Watch Jose Manuel Ortega's talk](https://www.conf42.com/Kube_Native_2022_Jose_Manuel_Ortega_sharing_secret_keys_docker_containers_k8s)

[Watch the talk on YouTube](https://youtu.be/nXyqxE2UJ1g).

## Watch the talk

[Sharing secret keys in Docker containers and K8s](https://www.conf42.com/Kube_Native_2022_Jose_Manuel_Ortega_sharing_secret_keys_docker_containers_k8s) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
