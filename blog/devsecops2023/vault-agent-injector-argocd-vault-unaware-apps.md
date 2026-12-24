# Let the Vault agent fetch the secret so your app doesn't have to

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/vault-agent-injector-argocd-vault-unaware-apps

In short: Sam Gabrail (TeKanAid Solutions) at Conf42 DevSecOps 2023 on moving hard-coded MongoDB credentials into Vault with the agent injector and Argo CD

Sam Gabrail, President of TeKanAid Solutions, used his Conf42 DevSecOps 2023 talk to take a small app with hard-coded database credentials and fix it without touching the application code: deploy it with Argo CD, then let the HashiCorp Vault agent injector drop the MongoDB username and password into the pod as files. The app never learns Vault exists.

It's a hands-on demo talk. Gabrail runs a DevOps and platform engineering academy, and the demo app, the repo and the Codespaces setup come from his course material, so you can follow along step by step.

## What's the starting point?

The school app lets students enrol in courses: a Vue.js front end, a FastAPI back end and MongoDB, each a Kubernetes deployment with a ClusterIP service, installed with Helm on minikube inside GitHub Codespaces. The credentials are hard-coded, and the API logs say so. Anyone with access to the repo has the database password.

Step one is GitOps. Argo CD runs as a Kubernetes controller that compares the live state with the desired state in git and marks drift as OutOfSync; you can sync by hand or turn on auto-sync. Gabrail deletes the namespace, lets Argo CD recreate the app from a manifest pointing at the repo, and gets a real-life GitOps moment for free: a values file he forgot to change breaks the API pod, so he fixes it in git, pushes, and lets Argo CD reconcile.

## How does a pod prove who it is?

The awkward question with any secrets manager is secret zero: how do you authenticate to get the first secret? Here the answer is Vault's Kubernetes auth method. The Vault agent in the pod presents the service account's JWT, Vault checks it with the Kubernetes API, and if Kubernetes vouches for the pod, Vault returns a token with a policy attached that allows reads from specific paths only.

## What does the injector change?

The Vault agent injector is a mutating webhook. It watches pod create and update events for the annotation `vault.hashicorp.com/agent-inject: "true"` and rewrites the pod spec to add Vault agent containers and a shared in-memory volume (at `/vault/secrets` by default; the demo uses `/app/secrets`). Two flavours:

- **Init container**: fills the volume before the app starts, which suits cron jobs such as backups.
- **Sidecar**: keeps authenticating and re-rendering as the pod runs, which suits long-lived services and matters once secrets change over time.

From there you choose. A Vault-aware app can read the token file the agent writes and call Vault itself, at the cost of code changes. A Vault-unaware app gets its secrets rendered by Vault agent templates, which use the Consul Template project and Go templating, so the agent writes `schoolapp-mongodb-username` and `schoolapp-mongodb-password` files and the app reads files. You configure rendering either with annotations or with a ConfigMap, never both.

## The demo, end to end

Vault goes in with Helm in its own namespace: init, unseal, log in with the root token, enable a KV v2 secrets engine, write the MongoDB credentials, add a policy for that path, and configure Kubernetes auth bound to the app's service account and namespace. On the root token he is blunt: "the root token is only for creating authentication methods and it is to be revoked in production environments," Gabrail said at Conf42 DevSecOps 2023.

Then the GitOps payoff: flip the Helm values to the injector-with-templates mode, commit, push, and Argo CD's diff shows the new annotations before you sync. After the sync the API pod has two containers, the logs report credentials from Vault KV via the injector, and exec-ing into the pod shows the token and the two rendered files. He also points out that Vault doesn't have to run in the cluster; only the injector does.

## What's the next step?

Static KV secrets still mean long-lived credentials. Gabrail's recommendation is Vault's MongoDB dynamic secrets engine: the app gets just-in-time credentials with a TTL and asks for fresh ones when they expire, so nothing long-lived sits anywhere.

## Who should watch

Kubernetes teams with credentials in values files who can't rewrite every service to call Vault directly. If you've never set up Vault's Kubernetes auth, the walkthrough is a clear first pass.

Related Conf42 talks:

- Alex Soto on [keeping Kubernetes secrets secret](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret) at the same event.
- Alain Lompo on [managing secrets with HashiCorp Vault in Kubernetes clusters](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters).
- Ismael Hommani and Clement Loiselet on [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd).

[Watch Sam Gabrail's talk](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector)

[Watch the talk on YouTube](https://youtu.be/BLln0YLXITE).

## Watch the talk

[Effortless Secrets Management in Kubernetes: Streamlining App Deployment with GitOps and ArgoCD using the HashiCorp Vault Injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
