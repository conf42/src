# Why Oak9 moved its API monolith off Fargate onto EKS and Argo CD

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/oak9-fargate-monolith-to-argo-cd

In short: Ramesh Patel (Oak9) at Conf42 Cloud Native 2022 on leaving a Fargate monolith for EKS microservices, deployed by Jenkins and Argo CD

Build times are usually the first honest signal that a monolith has outgrown its home. At Conf42 Cloud Native 2022, Ramesh Patel, Director of Cloud and DevOps at Oak9, explained in a short talk why the cloud security company moved its API off an AWS Fargate cluster and onto Amazon EKS, with Argo CD deploying the new microservices, and then showed a change going from commit to cluster in about 30 seconds.

This is a lightning-length talk: a few minutes of context, an architecture before-and-after, and a demo. Watch it for the shape of the migration, not for a detailed playbook.

## Who is Oak9 and what were they running?

Oak9 is a SaaS product for cloud security, covering the path from writing code to production, with integrations into CI/CD tools and its own CLI. The stack is polyglot: Angular and Node on the front end, .NET Core for the API and Lambdas, Python for the automation behind its security blueprints, Go for the CLI binary, and most of the infrastructure on AWS.

The starting point was a typical event-driven AWS architecture, with the core API running as a monolith on a Fargate cluster.

## Why break up the monolith?

Patel gives four reasons, all familiar to anyone who has watched a .NET build crawl:

- **Build time.** Builds had grown too long, which slowed deployments and stretched the time to ship features.
- **Onboarding.** A huge API codebase made it hard for new developers to get going, and meant longer builds and test runs.
- **Coupling.** The team wanted a loosely coupled architecture.
- **Team independence.** Teams needed to ship without waiting on each other.

## What does the new architecture look like?

The Fargate cluster is replaced by an EKS cluster, and Argo CD deploys microservices into it following GitOps principles. Kustomize handles environment overlays, and Jenkins stays in the picture as the CI half.

The abstract mentions breaking the monolith apart with domain-driven design and the hurdles along the way. The talk itself does not cover those; it sticks to the before and after diagrams and the deploy flow.

## The 30-second deploy

The demo is a minimal Nginx service serving a hello world page. Patel edits the index.html, which starts a Jenkins pipeline with two stages: build the Docker image, then call the Argo CD binary to push the new image tag. In Argo CD's UI the project picks up the new image and syncs to the cluster automatically.

"So within a matter of 30 seconds we were able to tag an image, build an image and push an image to kubernetes," Ramesh Patel said at Conf42 Cloud Native 2022. It is a deliberately tiny service, so treat the number as the pipeline's overhead rather than a benchmark for a real build.

## Who should watch

Small teams on ECS or Fargate wondering when Kubernetes starts paying for itself, and anyone who wants a quick look at Jenkins handing deploys to Argo CD. If you want the gritty migration details, pair it with a longer GitOps talk.

## Related Conf42 talks

- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.
- Ismael Hommani and Clement Loiselet comparing [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.
- Jim Sheldon on [Terraform, GitOps and Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at the same event.

[Watch Ramesh Patel's talk](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices)

[Watch the talk on YouTube](https://youtu.be/2vcTtiihJvY).

## Watch the talk

[Argo CD and Kubernetes from event based to microservices](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
