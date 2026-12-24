# Base64 is not encryption, so put Vault in front of your pods

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/hashicorp-vault-kubernetes-architecture-agent-injector

In short: Alain Lompo (ISO-GRUPPE) at Conf42 Cloud Native 2023 on HashiCorp Vault internals and injecting secrets into Kubernetes pods with the agent injector

A Kubernetes Secret is a base64 string with good intentions. At Conf42 Cloud Native 2023, [Alain Lompo](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters), Software Developer at ISO-GRUPPE, walked through how HashiCorp Vault works inside, from the seal to the expiration manager, and then the commands to get a secret from Vault into a running pod through the Vault agent injector, with Kubernetes service accounts doing the authentication.

It's a structured guide rather than a war story. Lompo, who works in the public sector and has 20 years of software development, training and consulting behind him, runs the demo as annotated command slides instead of a live terminal, which makes it easy to follow and easy to copy.

## What's wrong with Kubernetes Secrets?

They're the natural default because every distribution ships them, but the protection is thin. The values are not encrypted, "they are simply base 64 encoded, which means that anybody that can access them can also decode them," Lompo said at Conf42 Cloud Native 2023. Before picking a tool he suggests four questions: what are you storing (passwords, API keys, TLS certificates, GPG keys, runtime arguments), what storage options exist, how will the asset be used, and how does your application framework accept external configuration?

## How does Vault protect data at rest?

The architecture section is the part people usually skip in the docs and shouldn't. Vault treats its storage backend as untrusted, so everything passes through an encryption layer, the barrier, before it's written. A compromised backend gives an attacker ciphertext.

A Vault server starts sealed. At initialisation it generates an encryption key that protects all data; that key is protected by a root key stored alongside the data, and the root key is in turn encrypted by the unseal key. The unseal key is split with Shamir's secret sharing into shards, and a quorum of shards is needed to rebuild it. Once unsealed, Vault loads its audit devices, auth methods and secret engines, all of which are themselves stored in Vault, guarded by ACLs and tracked in audit logs.

## Tokens, policies and leases

Requests flow through the core, which enforces ACLs and makes sure audit logging happens. Auth methods are pluggable: username and password, GitHub, AppRole, LDAP and more. Policies are named ACL rules over paths, and Vault denies by default: no explicit policy, no access. The built-in root policy is the exception that permits everything.

A successful login returns a client token, used like an auth cookie on later requests, possibly with a lease that needs renewing. Secrets work the same way: when a secret engine returns a secret, the core registers it with the expiration manager and attaches a lease ID. Let the lease lapse and the secret is revoked for you.

## Getting a secret into a pod

Containers are ephemeral and a bad place to keep their own secrets. Lompo covers Vault as a KMS plugin for Kubernetes, CRD-and-operator approaches, and the most common path, the agent injector, which mutates pods to add a sidecar that fetches secrets. The nice consequence: a legacy app can get its secrets from Vault without knowing Vault exists.

The demo sequence is the useful bit to bookmark:

1. Enable a KV v2 secret engine at the path `internal` and put a database username and password at `internal/database/config`.
2. Enable the Kubernetes auth method and point it at the cluster's API host.
3. Write an `internal-app` policy granting only `read` on `internal/data/database/config`.
4. Create a Kubernetes auth role bound to the `internal-app` service account in the `default` namespace, with that policy and a 24-hour TTL.
5. Create the service account, deploy the app with it, then patch the deployment with `vault.hashicorp.com` annotations (agent-inject, role, and the secret path).

After the patch, the secret appears as a file under `/vault/secrets/` in the app container. The Kubernetes auth backend's main benefit, in his summary, is the end of manual token distribution: pods authenticate with their own identity, and tokens renew automatically.

He closes with a GitOps pipeline: Sealed Secrets encrypts values before they reach Git, Argo CD picks up the change, secrets land in Vault, and a CSI driver mounts them into pods.

## Who should watch

Engineers who know Vault exists but have never read past the quick start, and teams still committing base64-encoded Secrets. Vault operators will know the architecture already; the injector walkthrough is a decent refresher.

## Related Conf42 talks

- Michael Levan on [Kubernetes secret management the right way with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault) at the same event.
- Sam Gabrail on [secrets management in GitOps with Argo CD and the Vault injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at Conf42 DevSecOps 2023.
- Mofizur Rahman on [a Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at Conf42 Cloud Native 2021.

[Watch the talk on YouTube](https://youtu.be/K1IDN5J-qsM).

## Watch the talk

[Managing Secrets with Confidence: A Comprehensive Guide to Using Hashicorp Vault in Kubernetes Clusters](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
