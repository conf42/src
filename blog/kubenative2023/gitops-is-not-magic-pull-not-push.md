# GitOps flips the pipeline from push to pull, and it is still not magic

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/gitops-is-not-magic-pull-not-push

In short: Frederic Harper (Kubefirst) at Conf42 Kube Native 2023 on GitOps as pull-based CD with Git as the only source of truth, pros and cons included

The one change that makes GitOps different from the DevOps you already run: the CD side stops pushing and starts pulling. At Conf42 Kube Native 2023, Frederic Harper, Principal Developer Advocate at Kubefirst, gives a 30-minute, deliberately honest intro to GitOps: the four OpenGitOps principles, a real repository layout, a live Argo CD demo with a live-demo hiccup, and a list of cons that most GitOps talks politely skip.

It is a first talk on GitOps, and it says so. If you already run Argo CD or Flux in production, this one is a refresher; if you are about to, it is a good evening.

## What actually changes when you go from DevOps to GitOps?

In the familiar setup, application code sits in Git and a CI/CD pipeline validates it and pushes it somewhere. Infrastructure as code (Terraform is his example) joins it in the repository. GitOps splits CI from CD: CI keeps doing whatever it did, but the CD part now lives inside the cluster and pulls the desired state from Git, which becomes the source of truth instead of the server.

That has a side effect security people like. Your CD pipeline no longer needs credentials to the cluster, because nothing reaches in from outside. As he puts it, the agents run inside the cluster, so there is "no need for the CD to have access to the server."

## What does a GitOps repo look like in practice?

He opens the repository the Kubefirst CLI generated for his own cluster, as one example rather than a sales pitch. A registry folder holds the Kubernetes YAML that Argo CD reads, using the app-of-apps pattern. A Terraform folder manages three things: the Git repositories tied to the cluster (via a Terraform provider), the users (add a developer by committing a file), and secrets in HashiCorp Vault wired to the preinstalled apps. Users managed by commit sounds odd at first; he admits it, then explains why it is the point.

## The four principles, and why the fourth one matters

He walks through the OpenGitOps principles: declarative, versioned and immutable, pulled automatically, and continuously reconciled. The last one does the heavy lifting. Agents compare the cluster's actual state with what Git declares and keep applying the declared state, which kills cluster drift.

His description of drift is painfully familiar: something breaks in a pod, you SSH into prod, fix it, "it's going to be beautiful and you're going to forget about it." That fix now lives only on one server. With GitOps, there is nothing on the server that Git does not know about.

The listed benefits follow from that: familiar Git workflows, change history and easy reverts, pull requests as code review for infrastructure, reproducible environments, simpler access control, and a stateless disaster-recovery story because there is no server state to recover.

## So what are the cons?

This is where the talk earns its keep. The learning curve is steep if Git, infrastructure as code or DevOps practice are new to you. Every change goes through a PR, which is more approval layers (a feature to him, friction to some teams). Customising the process is harder, the model is Kubernetes-centric, and things can still go wrong between Git and the CD agent depending on your tooling. And the closing caveat, which belongs on a sticker: "it's not magic. It doesn't fix bad practices."

## The demo, hiccup included

In Argo CD on a local k3d cluster, he adds a Flappy Bird Helm chart as a single YAML file, commits straight to main ("the unthinkable", strictly for the demo), and syncs. Argo CD briefly shows the app out of sync, a page-not-found appears, a chart version gets fixed, and then it deploys. It is a fair picture of what reconciliation feels like on a real afternoon.

## Who should watch

Engineers moving onto Kubernetes who keep hearing GitOps and want the model, the trade-offs and one concrete repository layout in half an hour. He points to the OpenGitOps project, Weaveworks' awesome-gitops list and the open-source Kubefirst repo as next steps.

## Related Conf42 talks

- Ismael Hommani and Clement Loiselet compare [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes).
- Sam Gabrail on [secrets management with Argo CD and HashiCorp Vault](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector).

[Watch Frederic Harper's talk](https://www.conf42.com/Kube_Native_2023_Frederic_Harper_git_sht_done)

[Watch the talk on YouTube](https://youtu.be/u8AaNr4HKWk).

## Watch the talk

[Git Sh*t Done, the GitOps Way](https://www.conf42.com/Kube_Native_2023_Frederic_Harper_git_sht_done) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
