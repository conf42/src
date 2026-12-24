# StackHawk didn't need faster laptops, it needed Kubernetes to carry the deps

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/stackhawk-dev-loop-compose-to-kotlin

In short: Zachary Conger (StackHawk) at Conf42 Cloud Native 2022 on moving local microservice dependencies from Docker Compose to Kubernetes, then to Kotlin tooling

When the laptop fans start sounding like a jet engine every time you run a test, the instinct is to order bigger laptops. At Conf42 Cloud Native 2022, Zachary Conger, Senior DevOps Engineer at StackHawk, told the story of how the company kept local development on laptops while its microservice count grew: first Docker Compose overlays, then Kompose pushing the dependencies into per-developer Kubernetes namespaces, and finally a Kotlin CLI that replaced a sprawling pile of shell scripts.

It is a candid, three-iteration history with trade-offs at every step, which makes it more useful than a tool pitch.

## What was the platform?

StackHawk builds a DAST scanner on top of the open source OWASP ZAP project. The architecture, greenfield about three years before the talk, has a run-anywhere scanner, a React single-page UI, and Kotlin microservices behind REST APIs on Kubernetes. Builds run in AWS CodeBuild on GitHub webhooks, across separate build and runtime AWS accounts with production and several staging environments. Gradle builds the JVM code, and a growing bash library handled environment lookups, artifact pushes and deploys.

Developers built and tested locally, then let automation take over. That lasted a couple of weeks.

## Iteration one: Docker Compose overlays

The problem: service A does little without services B, C and D running. Each repository got its own Compose file describing how to run that service (image from ECR with the latest tag, a reserved port such as 3200, its dependencies), and a local start script pulled the Compose files of every dependency and merged them using Compose's overlay feature. The service you were working on stayed out of the mix and ran from the IDE against everything else on localhost.

It worked for another four or five weeks, until the containers grew and Docker Desktop and the IDE started fighting over memory.

## Iteration two: dependencies in Kubernetes, code on the laptop

"Well, it turns out we do not need faster laptops," Zachary Conger said at Conf42 Cloud Native 2022. The team wanted to keep local IDEs, debuggers and profilers, so it kept the merged Compose file and fed it to Kompose, which generates Kubernetes manifests from Compose files. A script applied the resulting deployments and services to a namespace named after the developer and set up kubectl port-forwards, so the dependencies looked exactly as if they were still on localhost.

Laptops cooled down, the IDE got its memory back, and UI developers, who needed the whole stack, benefited most. This setup held for about two years.

## Why did the shell scripts have to go?

Because shell scripts don't scale. The bash library had grown big, each project had its own scripts calling it, and everything depended on a list of CLI tools sensitive to versions and to whether you were on macOS, Linux or Windows. New developers had to install the AWS CLI, Terraform, Docker Compose, Kompose and more before writing a line of code.

Meanwhile Gradle had been quietly absorbing the work. StackHawk wrote its own Gradle plugins in Kotlin, which gave it the AWS, Kubernetes and GitHub APIs directly: authenticate to CodeArtifact, push and pull containers and S3 objects, look up environments, deploy workloads, even open pull requests. The team moved the remaining functions into that Kotlin library and built a new CLI on top. It is strongly typed, testable, talks to cloud APIs instead of shelling out, and is written in the language every developer on the team already knows.

## What the Kotlin version adds

The dev environment command became a subcommand of the new CLI, with its own YAML config tuned to StackHawk's services. Sensible defaults for CPU and memory requests (so the cluster can autoscale as environments come and go), common environment variables and pod permissions are baked into the library and can still be overridden. Highlights:

- **Three run modes.** Bring the dependencies up in Kubernetes, in a local Compose-like setup, or natively on the JVM, which is the lightweight choice when you need only a couple of services.
- **Snapshots.** Database state with sample users and scans can be backed up to S3 and restored the next time, so you don't rebuild test data every morning.
- **Gradle integration.** The same environments serve as ephemeral test environments, static UAT environments, or a source of manifests for Argo CD or Flux.
- **Small automations.** Pushing an image to an ECR repository that doesn't exist yet now creates the repository first.

Ideas on his list: a web UI, environments for product and support teams, CRDs and a controller that snapshot and reap environments left running too long, and self-service repos, pipelines and EKS clusters. He calls the result what it became, an internal developer platform.

## Who should watch

Platform and DevOps engineers at startups whose microservices are outgrowing laptops, and anyone deciding between remote dev environments and keeping the local loop. It is a story, not a product demo, and the lessons transfer even if you don't write Kotlin.

## Related Conf42 talks

- Matan Cohen on [local Kubernetes development with Skaffold and Helm](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.
- George Hantzaras and Dan Mckean on [a self-service DBaaS internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform) at Conf42 Cloud Native 2023.
- Jim Sheldon on [Terraform, GitOps and Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at the same event.

[Watch Zachary Conger's talk](https://www.conf42.com/Cloud_Native_2022_Zachary_Conger_local_microservice_development_remote_kubernetes_assist)

[Watch the talk on YouTube](https://youtu.be/WDFJ0zGlsSs).

## Watch the talk

[Local Microservice Development with Remote Kubernetes Assist](https://www.conf42.com/Cloud_Native_2022_Zachary_Conger_local_microservice_development_remote_kubernetes_assist) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
