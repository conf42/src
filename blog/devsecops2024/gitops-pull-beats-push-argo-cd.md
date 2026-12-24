# Stop handing everyone kubectl, let Argo CD pull instead

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/gitops-pull-beats-push-argo-cd

In short: Megha Kadur (Barracuda) at Conf42 DevSecOps 2024 on why pull-based GitOps with Argo CD decouples CI from CD and closes your cluster to the pipeline

If your CD step is a pipeline job that logs into the cluster and runs `kubectl apply`, your CI system holds the keys to production. At Conf42 DevSecOps 2024, Megha Kadur, DevOps Engineer at Barracuda, makes the case for pull-based deployment with GitOps: an agent inside the cluster watches Git and reconciles, so CI no longer needs cluster credentials, and CI and CD stop being welded together. She ends with a live demo using GitHub Actions and Argo CD on Minikube.

It is an introductory talk, and a clear one. If you have never set up Argo CD, this is a good first half hour.

## What does GitOps actually ask you to store in Git?

Kadur starts from the definition: GitOps is continuous delivery with Git as the single source of truth. Teams already keep application code in GitHub, GitLab, Bitbucket or Azure Repos. GitOps asks you to keep the configuration that describes how the app behaves in production there too: the Deployment, Service and Ingress YAML, the Dockerfile.

She walks through the four principles: declarative (you declare the desired state), versioned and immutable (it lives in Git with history), pulled automatically, and continuously reconciled. The last two are where the agent comes in.

## Why is push-based deployment the problem?

In a push pipeline, CI builds an image, pushes it to a registry, and then the same pipeline runs `kubectl apply`, `terraform apply` or an Ansible command against the target. Kadur names three problems with that.

First, CI is tightly coupled with CD. If the company migrates to a different CI tool, the deployment logic moves with it, so every change is double work. Second, the cluster has to be reachable from outside for the pipeline to apply changes. Third, people need read-write access: on a team of 10 to 15, everyone who deploys needs credentials to the environments.

Pull-based deployment keeps CI identical up to the registry, then stops. The pipeline updates a manifest and raises a pull request. Argo CD, sitting in the cluster, notices the desired state no longer matches the actual state and pulls the change. Megha Kadur said at Conf42 DevSecOps 2024: "you don't want to expose any Kubernetes clusters, secrets, or anything because The Argo CD is a tool that is representing the GitOps concept."

## What do you get besides security?

Rollbacks become reverting to an earlier version in Git. Configuration drift gets harder to hide. Her example will be familiar to anyone who has been on call: Friday evening, something breaks, the only architect still online logs into the cluster and patches a config file by hand. On Monday the app behaves differently and nobody can work out why, because the fix exists nowhere but the cluster. With GitOps, Git is where you look, and the agent will put back whatever someone changed by hand.

She also notes that one Argo CD installation can manage several clusters, and that it has a UI, a CLI, webhooks and notifications. Jenkins X and Flux are mentioned as alternatives, with Argo CD as the most popular.

## What does the demo show?

A small PHP sample app. A GitHub Actions workflow builds the image, pushes it to Docker Hub, generates a software bill of materials so the versions of third-party components are on record, and then commits an updated image tag to the config repository. Argo CD, watching that repository, briefly shows the app out of sync, then replaces the old release with the new one. She also points out that auto-sync is optional: you can require a manual approval before Argo CD applies a change, which is the setting most teams want for production.

## Who should watch?

Engineers moving from push pipelines to GitOps, and anyone who has to explain to a security team why the CI runner should not have cluster-admin. Experienced Argo CD users can skip to the push-versus-pull section.

## Related Conf42 talks

- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.
- Ismael Hommani and Clement Loiselet comparing [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.
- Sam Gabrail on [secrets management with GitOps, Argo CD and the HashiCorp Vault injector](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at Conf42 DevSecOps 2023.

[Watch Megha Kadur's talk](https://www.conf42.com/DevSecOps_2024_Megha_Kadur_gitops_devops_navigation)

[Watch the talk on YouTube](https://youtu.be/CW5SnOronGQ).

## Watch the talk

[GitOps Dynamics: Navigating the new era of DevOps](https://www.conf42.com/DevSecOps_2024_Megha_Kadur_gitops_devops_navigation) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
