# Helm, Linkerd, KEDA, Flux, KUDO, Meshery - a CNCF tour in one sitting

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/six-cncf-projects-in-one-tour

In short: Annie Talvasto (CAST AI) at Conf42 Site Reliability Engineering 2021 on six CNCF projects worth knowing, with live Helm and Linkerd demos

The CNCF project map is the cloud native equivalent of a restaurant menu with hundreds of dishes. At Conf42 Site Reliability Engineering 2021, Annie Talvasto, CNCF ambassador and product marketing manager at CAST AI, picks six projects off it (Helm, Linkerd, KEDA, Flux, KUDO and Meshery), explains what each is for in a few minutes, and demos two of them live on an Azure Kubernetes cluster.

Expectation management, in her words: it is a wide overview, not a deep look at any single project, and she is picking by excitement and community size rather than science.

> "I don't have a PhD on how to select CNCF projects, nor is it fortune telling."

Annie Talvasto said that at Conf42 Site Reliability Engineering 2021. Project maturity levels below are as of the talk; several have moved on since.

## How does a CNCF project grow up?

Three stages: sandbox (innovators and techies), incubating (early adopters), graduated (early and late majority, production ready). At the time she counted roughly 40 to 50 sandbox projects, 20 to 30 incubating and around 14 graduated, compared with one or two graduated projects (Kubernetes, maybe Prometheus) when she started talking about CNCF a few years earlier. The CNCF 2020 survey she quotes put containers in production at 92%, up from 84% the year before, and Kubernetes in production at 83%, up from 78%.

## Helm: package management for Kubernetes

Helm is Homebrew or Chocolatey for Kubernetes: charts describe complex apps, give repeatable installs, in-place upgrades and easy rollbacks. It was already graduated and passed a million downloads a month in 2019. She adds a nod to Artifact Hub, a sandbox project that replaced the per-project hubs (Helm Hub among them) with one place to find charts.

The demo: start from an empty cluster, add the Bitnami repo, `helm install` WordPress, and shortly after there is WordPress plus MariaDB with admin credentials stored as Kubernetes secrets. The demo effect made one command slow, and she narrated through it.

## Linkerd: the service mesh that tries to stay out of your way

Linkerd had graduated about a month before the talk. Its pitch is reducing the mental overhead of a mesh: install in seconds into one namespace, add services one at a time, and get success rates, request volume and latency per service without configuration. It uses its own purpose-built proxy, linkerd2-proxy, rather than Envoy.

> "security is not an extra, it's a default"

The demo runs the Emojivoto sample app, where bots vote for emojis in the background, then uses `linkerd top`, `linkerd tap` and the Linkerd dashboard, with Prometheus-backed charts of success rates and request volume, to watch the traffic live.

## KEDA: scale on events, not CPU

Kubernetes' default autoscaling reacts to CPU and memory, which is late for event-driven work. KEDA, freshly promoted to incubating, watches event sources through pluggable scalers and scales before CPU even moves. Its principles: rebuild nothing Kubernetes already offers, stay single-purpose and non-intrusive, work with any container. Public case studies at the time: Alibaba Cloud and CAST AI, her own employer.

## Flux: git push as the only deploy command

Flux replaces `kubectl apply`, `kubectl set image` and `helm upgrade` with commits. Git holds the desired state, which doubles as a save point: lose a cluster, point a new one at the repo, and everything that lived in Kubernetes comes back (stateful data not included). The practices she lists: declarative descriptions, configuration in source control, agents that reconcile and alert on drift.

## KUDO and Meshery: operators and many meshes

KUDO, the Kubernetes Universal Declarative Operator, attacks stateful apps. Writing a custom operator for Kafka or Cassandra can take thousands of lines of code; KUDO lets you define lifecycle plans declaratively and manage them with kubectl. Meshery, accepted into the sandbox weeks before the talk, is a management plane for teams that ended up running more than one service mesh in the same cluster: it supports over ten meshes and already had 15 maintainers and 300+ contributors.

## Who should watch

Engineers new to the cloud native ecosystem who want a guided shortlist, and SREs who know Kubernetes but have not looked past it in a while. Seasoned CNCF watchers will know most of it; the demos are the fun part.

To go deeper on two of these, see [Leonardo Murillo on multi-cloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) and [Rosemary Wang's introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh). From the same conference, [Ricardo Castro weighs GitOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps).

[Watch Annie Talvasto's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Annie_Talvasto_new_CNCG_projects)

[Watch the talk on YouTube](https://youtu.be/5WuA0C4UxkI).

## Watch the talk

[Top new CNCF projects to look out for](https://www.conf42.com/Site_Reliability_Engineering_2021_Annie_Talvasto_new_CNCG_projects) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
