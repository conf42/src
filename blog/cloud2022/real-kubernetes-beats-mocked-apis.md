# Stop mocking the backend and run the real cluster locally

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/real-kubernetes-beats-mocked-apis

In short: Robert Stein (Blueshoe) at Conf42 Cloud Native 2022 on replacing mocked APIs with a local copy of the production Kubernetes setup

A mocked API is a second implementation of your backend that nobody owns. At Conf42 Cloud Native 2022, Robert Stein, Managing Director at Blueshoe, a Munich cloud-native development agency, argued that front-end developers should work against a local replica of the real Kubernetes setup, and demoed it with Keycloak, a federated GraphQL gateway and Blueshoe's own open source tool, Unikube.

Stein is the front-end person at Blueshoe, which moved from monoliths to microservices around 2018 and ended up on Kubernetes. (He also bakes sourdough and will talk to you about it on LinkedIn.)

## What's actually wrong with mocks?

He lists the options a front-end developer has: read the docs and hope CI catches it (nobody really does this), mock the API, or run a development backend on a VM, Docker Compose, or a local or shared cluster. Blueshoe started with mocks like everyone else, because they're quick and many frameworks have mocking built in.

The bill arrived later. Every change to a real response has to be mirrored in the mock, and it's never clear who does that: the front-end developer who uses it, the back-end developer who owns the API, or QA. When the two drift, teams lose time working out which response is the right one. Stein said at Conf42 Cloud Native 2022: "mocking APIs is fairly simple, it's quick to set up, and still it's pretty hard to keep your code and your mocking service, the result of it in sync."

And a good mock is more than a JSON body. CORS, timing, and SSL certificates behave differently in production, and a static response won't show you any of it.

## Environment parity, beyond the container

Docker made the runtime reproducible, but a service-oriented system is more than its containers: caches, OAuth, S3 storage, external services. If your laptop has a volume where production has S3, your code has to behave differently, and that difference is where bugs live. Blueshoe's goal is environment parity: development, integration and production should look alike not just in the runtime but in orchestration and in the services themselves.

The pragmatic bit: your DevOps colleagues already wrote the Kubernetes manifests and Helm charts. Reuse them for development instead of maintaining a parallel fake world.

## The demo: production, minus the secrets

Their platform runs the same Kubernetes setup in development and production; only the secrets differ. Requests hit a gateway backed by Keycloak for authentication with JSON Web Tokens, then Apollo, which federates the GraphQL interfaces of the back-end services into one schema. A front-end developer can ask for an organization and all its projects in a single query across services.

Unikube, which Stein describes as a thin layer around k3d, takes the charts, values and development secrets that the DevOps team registered in its platform and builds the environment locally. He authenticates the CLI through the browser, brings up the project with a command that feels like Docker Compose, lists the exposed ingress paths (front end, gateway, Keycloak), logs in through the real Keycloak, and runs queries and mutations against the real GraphQL API in the cluster on his machine. Then he starts the webpack dev server and works against it.

He admits the demo was sluggish with OBS recording and a full cluster running on one laptop. That's the honest trade-off: parity costs RAM.

## Who should watch

Front-end developers in microservice teams tired of mocks drifting from reality, and platform teams wondering how to give them a production-like environment without making them Kubernetes experts. It's a short talk, and Stein is upfront that this flow works for Blueshoe and might not for you. It also names k3d and Minikube as alternatives.

## Related Conf42 talks

- Zachary Conger on [local microservice development with remote Kubernetes assist](https://www.conf42.com/Cloud_Native_2022_Zachary_Conger_local_microservice_development_remote_kubernetes_assist), from the same event.
- Matan Cohen on [Skaffold and Helm for local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.
- Anita Ihuman on [a local machine that mirrors the dev environment](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) at Conf42 Kube Native 2024.

[Watch Robert Stein's talk](https://www.conf42.com/Cloud_Native_2022_Robert_Stein_develop_frontends_k8s)

[Watch the talk on YouTube](https://youtu.be/EtOCTuwYdE4).

## Watch the talk

[Stop mocking - develop frontends with real K8s setups](https://www.conf42.com/Cloud_Native_2022_Robert_Stein_develop_frontends_k8s) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
