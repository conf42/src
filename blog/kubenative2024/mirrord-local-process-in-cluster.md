# Run one service on your laptop and let the cluster think it is home

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/mirrord-local-process-in-cluster

In short: Anita Ihuman (MetalBear) at Conf42 Kube Native 2024 on remote-to-local Kubernetes development with mirrord, cutting the build-push-deploy loop

The slowest part of Kubernetes development is usually not the code but the containerise, push, deploy and wait that follows every one-line change. At Conf42 Kube Native 2024, Anita Ihuman, Developer Advocate at MetalBear, makes the case for remote-to-local development, which she calls remocal, where the one service you are editing runs on your laptop while everything it depends on stays in the cluster, and demos it with MetalBear's open source mirrord.

It is a vendor talk in the sense that MetalBear builds mirrord, but the tool is open source and the first half is a fair comparison of the development setups most teams already use.

## Why is the inner loop so long?

"We all know that developers hate bugs, right? But there is something developers hate more than bugs, and that is slow development cycles," Anita Ihuman said at Conf42 Kube Native 2024. For a cloud application, a change has to be built, containerised, run in a cluster, checked against every other component and then deployed, with the risk of breaking production at the end. With tens to hundreds of microservices, many dependencies and several developers working in parallel, that loop repeats across services until the errors stop.

She lists the costs: lengthy rebuilds and redeployments, suboptimal testing with mocks that only approximate production and miss compatibility, performance and security problems, and growing dependence on DevOps teams, who end up fixing a shared staging environment that everyone deploys untested code to.

## What is wrong with all-local or all-remote?

Fully local environments are fast and keep your favourite debugging tools, but they run on limited laptop resources, need constant upkeep of API scripts and mock data, and bring the classic works-on-my-machine problem when libraries depend on a specific processor architecture.

Fully remote development environments take load off laptops and push workflow logic into CI/CD, but every change still means containerising, pushing to a registry and deploying to the cluster before you see the effect. Debugging gets frustrating, and a cloud environment per developer drives up cloud costs.

Remocal is the hybrid: run the microservice you are working on locally, keep services, databases and dependencies remote. You get production-like conditions, your own IDE and fast feedback, and the team can share one environment instead of paying for one each.

## How does mirrord pull it off?

mirrord comes as a CLI and as an IDE plugin, and has two parts. The mirrord agent runs as a pod in the cluster, in the same network namespace as the pod you target, so it can reach that pod's network, file system and databases. The mirrord layer sits in the memory of your local process, intercepts low-level functions and redirects them to the agent. Your local code behaves as if it were running in the cluster, against real data.

The practical claims she makes: no root access needed on your machine, the agent only lives for the session and removes itself afterwards, startup takes a couple of seconds, you can run several local processes each attached to a different remote pod, and it does not care whether the cluster uses a service mesh or a VPN.

## The demo: a weather app, edited live

The demo is a small Python weather app that calls an API for the city you type. Ihuman changes the page title to Anita's weather application and the prompt text, then opens a `mirrord.json` that targets the weather-app deployment and sets mirrord to steal its traffic rather than mirror it. She starts a debug session from the IDE, mirrord creates the agent, and a fresh browser tab on the cluster's address shows the new title, still fetching real weather for Texas and a city in Nigeria. Nothing was built or pushed, and anyone hitting that URL sees the local change.

`kubectl get pods` shows the mirrord agent running next to the deployment; stopping the debugger makes the agent terminate itself. Her proposed loop: code and test on staging with mirrord, open a PR once it looks good, then let automated tests, staging and end-to-end checks take over, with less time spent on mocks and a lower chance of failure late.

One thing worth thinking through before you copy it: stealing traffic on a shared environment means everyone on that URL sees your work in progress, which is great for a demo and a team conversation in real life.

## Who should watch

Developers on microservice teams whose inner loop runs through a CI pipeline, platform teams building golden paths and arguing about per-developer environments, and anyone who has spent a lunch break waiting for an image push. Teams already using a similar tool will get a clear comparison of the trade-offs.

## Related Conf42 talks

- Natalie Lunbeck on [ephemeral environments](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) at Conf42 Cloud Native 2024.
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) at Conf42 Kube Native 2023.
- Matan Cohen on [Skaffold and Helm for local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.

[Watch Anita Ihuman's talk](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment)

[Watch the talk on YouTube](https://youtu.be/7JyQsPXh-uU).

## Watch the talk

[Mirror Mirror on My local machine](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
