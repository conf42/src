# A Kubernetes Secret is base64 in a trench coat

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/kubernetes-secret-base64-not-encryption

In short: Alex Soto (Red Hat) at Conf42 DevSecOps 2023 on securing Kubernetes secrets in git, in etcd and at runtime, and why Vault dynamic secrets win

Alex Soto, Director of Developer Experience at Red Hat, walked Conf42 DevSecOps 2023 through the three places a Kubernetes secret can leak in a GitOps setup: in git, in etcd, and inside the running pod. His answer for each is another layer, ending with HashiCorp Vault dynamic secrets, where nobody knows the password at all.

"A Kubernetes secret is not a secret at all by default," Soto said at Conf42 DevSecOps 2023, and the rest of the talk is the follow-up. He co-authored a book on Kubernetes secrets management, and the talk feels like a guided tour of it with live demos.

## Why is GitOps the trigger?

Soto's GitOps model is two repositories: source code with CI that builds an image, and a config repo of manifests watched by Argo CD (or Flux). Promoting to production is a pull request from a staging branch to a production branch. Everything is code and everything is in git, which is lovely until the to-do app needs a PostgreSQL password and someone writes a Secret manifest. Its values are base64: encoding, not encryption. Anyone with repo access decodes them in one command.

His framing for the whole talk: there is no 100% secure system, only layers, so an attacker who breaks one meets the next.

## Phase one: secrets in git

Two projects, both Kubernetes controllers:

- **Sealed Secrets.** `kubeseal` fetches the controller's public key and turns a Secret into a SealedSecret with encrypted data. You delete the original, commit the sealed one, and only the controller in the cluster can decrypt it and materialise a normal Secret. Delete the SealedSecret and the Secret goes with it.
- **External Secrets.** Nothing secret goes into git, only configuration: a store pointing at Vault, and an ExternalSecret naming the path and key, refreshed on an interval (15 seconds in his example). The controller pulls the value and creates the native Secret.

His rule of thumb: Sealed Secrets if you live on Kubernetes Secrets, External Secrets if you already run a secrets manager. The Vault operator does the same and adds rolling updates when a secret changes.

## Phase two: secrets in etcd

The harder part. By default etcd stores secrets unencrypted, so anyone with etcd access, its logs or its backups has them. Kubernetes added an encryption configuration, but the decryption key sits in etcd next to the data, which Soto compares to not encrypting at all against a serious attacker. Moving etcd outside the cluster is possible and, in his words, nobody does it. His recommendation is the KMS plugin, which hands encryption to an external system such as Vault, so an attacker needs to compromise two systems instead of one.

## Phase three: secrets at runtime

Even with encrypted git and etcd, the pod gets plaintext. Environment variables are the worst option: `export` shows them, and some monitoring tools log them. Volumes are better, an in-memory file system, but his demo execs into a pod and simply cats the password file. Reading from the Kubernetes API is safer but means a lot of YAML.

His preferred route is direct: the app talks to the secrets manager over HTTPS and keeps the value in its own memory. The costs are real: a new tool to learn and operate, and code changes. The payoff is auditing, rotation and dynamic secrets. With dynamic secrets, Vault sets the PostgreSQL password itself, rotates it on a schedule (60 minutes in his example), and gives the same value to the app, so no human, operator or developer ever knows it. In the demo a Quarkus app's datasource config names Vault as its credentials provider and contains no password.

"Remember, no secrets is the best secrets," he said, before closing with rotation and threat-detection tools like Falco, StackRox and Snyk.

## Who should watch

Platform engineers adopting GitOps who haven't yet decided where secrets live, and anyone who encrypted etcd and assumed the job was done.

Related Conf42 talks:

- Sam Gabrail on [Vault agent injection with Argo CD](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at the same event.
- Michael Levan on [Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault).
- Gianluca Mardente on [scaling secrets across Kubernetes](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes).

[Watch Alex Soto's talk](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret)

[Watch the talk on YouTube](https://youtu.be/dOVSoQmrgwE).

## Watch the talk

[Keeping Kubernetes secrets secret](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
