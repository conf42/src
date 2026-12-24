# DevOps fixed the outer loop and made the inner loop longer

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/okteto-cloud-dev-environments-inner-loop

In short: Arsh Sharma (Okteto) at Conf42 DevOps 2023 on moving dev environments into the Kubernetes cluster so the inner loop runs against production-like infra

CI/CD pipelines and staging environments made shipping faster, but they did nothing for the minutes a developer spends between hitting save and finding out whether the code works. At Conf42 DevOps 2023, Arsh Sharma of Okteto argues that DevOps shortened the outer feedback loop while the inner one got longer, and that the fix is to run dev environments in the same cloud where everything else already lives.

It's a short talk: a quick history lesson, the problem from both sides, and a demo of the open source Okteto CLI. Expect a vendor's own tool front and centre.

## How did DevOps end up leaving developers out?

Sharma starts with the history. Containers merged application developers and application builders, packaging shifted left, and teams iterated faster because a hand-off disappeared. Ops still owned clusters and deployments, so DevOps set out to make developers self-sufficient, with ops building the processes developers rely on. In practice most organisations settled on two of them: CI/CD pipelines and staging environments.

Both help, he says, but both sit far away from the moment code is written. You commit and push before CI sees anything; you wait for access and a build before staging does. Meanwhile development happens on a laptop that looks nothing like a cluster running Kubernetes. Reproducing a production bug means asking ops for a local cluster, and minikube or kind will never quite match what production runs.

Ops doesn't win either. They configure an environment per developer, and those environments aren't reproducible. Terraform standardises the infrastructure, he notes, not the application on top of it.

## Why put the dev environment in the cluster?

"So why shouldn't your dev environments live there too?" Arsh Sharma said at Conf42 DevOps 2023, after pointing out that production, staging and CI already run in the cloud. The industry agrees development should happen in a production-like environment; he asks why we've been so slow to actually do it.

The Okteto CLI model splits the work. Ops writes an Okteto manifest once, with everything needed to stand up a dev environment, including how to deploy the application, the part that used to take synchronous calls between ops and developers. The environment is deployed into a Kubernetes cluster, and a two-way file sync connects the developer's local files to the code running there.

## What does the demo show?

He uses a movie rental app made of several microservices. After setting a context (he uses Okteto Cloud, but says any cluster works, AWS, Google Cloud or vanilla Kubernetes), a single `okteto up` builds each service from its existing Dockerfiles and deploys the lot with Helm. The manifest's dev section declares which folders sync and which ports forward.

Okteto then asks which service you want to work on. He picks the front end, the running container is replaced by a dev container, and he gets a terminal inside it plus an endpoint for the app. From there it feels local: `yarn`, `yarn start`, refresh. He uncomments a discount coupon banner, it appears on the live endpoint; comment it out again and it's gone. Every other service keeps running in the cluster, so nobody had to bring up the back end and database by hand first.

## What's the payoff?

His recap: you get to the code-writing phase without local configuration, the environment matches production, and feedback arrives on save instead of after a pipeline run. Ops moves from building environments one developer at a time to maintaining the tooling. His closing argument is about mindset more than speed: if you're shipping for the cloud, developing in it means fewer surprises when the code gets there.

## Who should watch

Platform and DevOps engineers tired of helping developers fight their local cluster, and teams whose microservice count has outgrown docker-compose on a laptop. It's a quick introduction to the idea plus one tool, not a comparison of the options; the questions about cluster cost and multi-tenancy are left for another day.

## Related Conf42 talks

- Rizel Scarlett on [developing inside containers with Codespaces](https://www.conf42.com/DevOps_2023_Rizel_Scarlett_developing_inside_containers_codespaces_containerization), also at Conf42 DevOps 2023.
- Anita Ihuman on [making the local machine mirror the dev environment](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment).
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap).

[Watch Arsh Sharma's talk](https://www.conf42.com/DevOps_2023_Arsh_Sharma_devops_friendlier_for_developers)

[Watch the talk on YouTube](https://youtu.be/kpSifbUkPiI).

## Watch the talk

[Making DevOps Friendlier for Developers](https://www.conf42.com/DevOps_2023_Arsh_Sharma_devops_friendlier_for_developers) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
