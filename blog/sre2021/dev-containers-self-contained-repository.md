# Your laptop is the flaky dependency, so put the dev environment in the repo

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/dev-containers-self-contained-repository

In short: Yshay Yaacobi (Livecycle) at Conf42 Site Reliability Engineering 2021 on dev containers, SOPS, Tilt and k3s for self-contained repositories

The hardest part of contributing to a complex project is often getting it to run at all. At Conf42 Site Reliability Engineering 2021, Yshay Yaacobi, CTO and co-founder of Livecycle and creator of the open source feature flag service Tweak, argues for the self-contained repository: everything needed to build, run, debug and test the code lives in the repo, inside a VS Code dev container. He shows it on five open source projects of rising difficulty, all with free tools.

## Why did the hackathon fail?

His origin story is a company hackathon for Tweak (naturally, a tweakathon). Dedicated backlog, fresh docs, printed t-shirts, very few contributions. Most developers spent their time failing to run the project, and the ones who got there found debugging and code completion broken.

He then lists the onboarding ritual everyone recognises: wrong OS instructions, the wrong Python or Node version, package installs failing with errors that are not random but sure feel that way, magic scripts, a database to install, breakpoints that never hit, hot reload broken by websockets. Then you leave for a few months and do it all again. Yshay Yaacobi said at Conf42 Site Reliability Engineering 2021: "Our own machines are usually polluted and overloaded with tools, which is really terrible."

What he wants instead is development environments that are consistent, reproducible (destroy and rebuild, like servers), isolated from each other, self-contained, and hard to break. Containers already gave applications those properties; VS Code's develop-inside-a-container feature extends them to the IDE, with the UI on your machine and the backend (file editing, terminals, language servers, extensions) in the container next to the code.

## What do the demos add, one layer at a time?

- **An old Go project** (image to ASCII art, pre-Go modules) runs on a Windows host with no Go installed. The `.devcontainer` Dockerfile installs Go, turns modules off, adds the `dep` dependency manager and sets up the old GOPATH-style workspace, so every contributor gets the same shell, extensions and autocomplete.
- **A Flask app that sends mail through SendGrid** adds secrets, debugging and ports. The API key sits in the repo encrypted with Mozilla SOPS, decrypted into an env file on init. A `launch.json` gives breakpoint debugging, and port 5000 is forwarded from the container. SOPS also integrates with cloud key services such as AWS KMS and Key Vault, which turns key storage into an access-control problem.
- **Habitica**, a large gamified task manager, needs Docker Compose: MongoDB, Mongo Express for visibility, seed data imported when the container is created, and Traefik as a reverse proxy routing subdomains of localtest.me (a wildcard DNS name that resolves to localhost) to each service on one port.
- **Tweak itself** runs Docker-in-Docker, so the project has its own daemon, with .NET 5, Go, Node.js and Yarn installed and Tilt rebuilding images or hot-reloading code on every change. Cloud dependencies are mocked with wire-compatible stand-ins: MinIO for object storage, NATS for messaging, Redis, and an OIDC mock server.
- **Kubecost** needs a real Kubernetes cluster with metrics server and Prometheus. Inside the dev container he runs a k3s cluster with a local registry, and Tilt builds, pushes and swaps the image on each Go change. He deletes the cluster and has a fresh one answering in under 20 seconds.

His point on Kubernetes is practical: local distributions (minikube, Docker Desktop, MicroK8s, kind, k3s) all differ, especially if your code talks to the Kubernetes API, so pinning one distro and version in the repo removes a whole class of works-on-my-machine.

## What does it buy a real team?

Livecycle's own setup has many microservices, custom Kubernetes resources and controllers, a GraphQL engine and a CI system. He quotes a full teardown and rebuild under 15 minutes, about 10 seconds from code change to running tests, and new developer onboarding, including provisioning on AWS, under 3 hours.

He is clear about the costs: the initial setup takes work, some tools are bleeding edge, it is tempting to keep adding tools because installing is free, the definitions are coupled to VS Code, there are performance and security trade-offs, and native mobile development is a hard case he is not optimistic about.

## Who should watch

Anyone who maintains a repository other people struggle to run, platform teams thinking about developer experience, and open source maintainers who want contributors past the README. The demos are dense and practical, and the examples are on GitHub.

## Related Conf42 talks

- Justin Dearing on [Docker and Windows dev containers](https://www.conf42.com/Python_2025_Justin_Dearing_docker_windows_devcontainers) at Conf42 Python 2025.
- Anita Ihuman on [making the local machine mirror the dev environment](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment).
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap).

[Watch Yshay Yaacobi's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Yshay_Yaacobi_Selfcontained_delelopment_environments)

[Watch the talk on YouTube](https://youtu.be/_wzq6Dkv_xc).

## Watch the talk

[Instant Self-contained Development Environments for Everyone](https://www.conf42.com/Site_Reliability_Engineering_2021_Yshay_Yaacobi_Selfcontained_delelopment_environments) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
