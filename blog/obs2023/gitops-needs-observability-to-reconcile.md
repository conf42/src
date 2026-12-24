# GitOps is a reconciliation loop, and the loop is blind without observability

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/gitops-needs-observability-to-reconcile

In short: Alejandro Mercado (KMMX) at Conf42 Observability 2023 on why GitOps needs observability, with an Argo CD demo of desired vs actual state.

GitOps keeps two versions of the truth, and only one of them lives in Git. Alejandro Mercado, Sales & DevOps Engineer at KMMX, argued in [his Conf42 Observability 2023 talk](https://www.conf42.com/Observability_2023_Alejandro_Mercado_unlocking_gitops) that Git holds the system's intended state while observability holds its actual state, so a GitOps controller that can't observe is a controller that can't reconcile. He backed it with a short Argo CD demo of a cluster drifting out of sync.

He warns up front that this is a big-picture talk: the forest rather than one tree. If you want deep internals of a GitOps controller, this isn't it. If you want a clear mental model of where observability plugs into GitOps, it is.

## Why does GitOps depend on observability at all?

The core image of the talk is the reconciliation loop. On one side sits the desired state, declared in manifests in a Git repository (GitHub, GitLab, any repo, it doesn't matter). On the other side sits the current state of the cluster. In the middle, a control plane added to Kubernetes compares the two and adjusts when they differ.

That comparison is observation. Mercado calls the loop the keystone of GitOps: you observe, and if the two states differ, you adjust. His four closing takeaways spell it out. You can't do GitOps without observability. Git is the single source of truth for intended state, observability for actual state. Internal observability lets the GitOps controller spot configuration drift. External observability lets operations staff and other systems see changes in the cluster.

## Monitoring looks back, observability looks ahead

Before GitOps, he spends some time on the difference between monitoring and observability. Monitoring, in his framing, is mostly post-mortem: diving into an ocean of log lines after something broke, passively gathering data that turns out to be mostly noise. Observability actively gathers what is relevant, from the three pillars of metrics, traces and logs, so the team knows about a problem before a user reports it. Noise, he points out, drowns operations people and AI tools alike.

## The four OpenGitOps principles

Mercado recommends opengitops.dev, the vendor-neutral set of open standards and best practices, and walks through its principles:

- **Declarative**: the desired state lives in manifests, not imperative commands.
- **Versioned and immutable**: the state is stored with full history, so rollbacks work like reverting a commit.
- **Pulled automatically**: software agents pull the desired state from the source rather than having it pushed at them.
- **Continuously reconciled**: agents keep observing the actual state and apply the desired one when they drift apart.

He lists the payoff companies are chasing: better security and compliance, more collaboration, less manual oversight, faster deployments and higher reliability.

## What does drift look like in Argo CD?

The demo uses Argo CD on a ready-made environment from the Codefresh GitOps training at learning.codefresh.io, which saves you from building a cluster first. He forks an example repository, creates an application pointing at a simple Go web app with one replica and a service on port 8080, and the UI immediately shows it as out of sync, in yellow. A click on Sync brings the actual state in line with Git.

The point he makes along the way: change the replica count in the manifest to two, five or twelve and the cluster is out of sync again until the loop catches up. In real life you don't sync by hand. As he put it, the idea is that you are not going to wake up every morning to sync every cluster; you let the controller do it. Health status turns red when a pod fails, and rollbacks work from the UI or the CLI. He also mentions Flux, Harness, Jenkins and Codefresh among the tools that apply the same pattern, and Helm as an easy way to install Argo CD.

## Does GitOps replace DevOps?

No, and he is firm about it. After a tour of the ever-growing list of Ops (DevSecOps, DataOps, AIOps, NoOps, and the Triceratops joke), he lands on the relationship. GitOps, he says, is a companion to DevOps. "Gitops without DevOps does not have a future," Alejandro Mercado said at Conf42 Observability 2023. GitOps is a way of doing releases and managing clusters inside a DevOps culture, not a successor to it.

## Who should watch

DevOps engineers and platform teams who have heard GitOps pitched as a deployment tool and want the observability angle, and anyone who needs a gentle first look at Argo CD's sync and health views. Experienced Argo CD users won't learn new mechanics here, but the desired-versus-actual framing is a handy way to explain GitOps to the rest of the team.

## Related Conf42 talks

- JJ Asghar on [using GitOps to wrangle clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects).
- Leonardo Murillo on [multi-cloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2).
- Ramesh Patel on [Argo CD for event-based microservices on Kubernetes](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices).

[Watch Alejandro Mercado's talk](https://www.conf42.com/Observability_2023_Alejandro_Mercado_unlocking_gitops)

[Watch the talk on YouTube](https://youtu.be/yjpbdhiDVRE).

## Watch the talk

[Observability: the Key to Unlocking GitOps](https://www.conf42.com/Observability_2023_Alejandro_Mercado_unlocking_gitops) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
