# Dev containers turned a failed hackathon into 3-hour onboarding

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/dev-containers-onboarding-in-hours

In short: Yshay Yaacobi (Livecycle) at Conf42 Python 2022 on dev containers, SOPS, Tilt and k3d for repos that build and run on day one

The company hackathon for Tweak, an open-source feature management project, produced very few features. Most developers spent the day trying to build and run it. At Conf42 Python 2022, Yshay Yaacobi, Co-Founder and CTO of Livecycle and Tweak's creator, showed how dev containers fix that: the whole development environment, runtimes, tools, IDE extensions, secrets, even a Kubernetes cluster, lives in the repo and starts with the editor.

It is a demo-heavy talk, four projects of rising complexity, and every tool in it is open source. "I'm not selling anything," he said.

## Why is a new codebase so painful?

He lists what anyone who has joined a team will recognise: the wrong OS, a missing or conflicting SDK (Python 2 or 3?), package managers throwing errors that feel random, a README full of magic scripts, a root CA to install. Then debugging will not attach, autocomplete is broken, file watching and hot reload fail, and integration tests do not run. And you do it all again in a few months because the project or your machine drifted.

His target is an environment that is consistent, reproducible, isolated and self-contained, which sounds a lot like containers. VS Code's remote containers feature gets there: the UI stays local while the extensions, language server, debugger and terminal run inside the container.

## Four demos, rising complexity

**An old Go CLI.** A devcontainer.json points at a Dockerfile that installs Go with modules disabled, the dep tool and zsh plugins, plus the right VS Code extensions. Go is not installed on his laptop, yet the terminal, autocomplete and tests all work inside the container.

**A Python Flask email sender.** New problems: secrets and a server you need to reach. Secrets live in the repo encrypted with Mozilla SOPS (here with a GPG key; it can also use AWS KMS or HashiCorp Vault). Keys stay readable, values encrypted, so diffs and history still make sense. An init script decrypts them into an env file for Flask. A committed launch.json gives everyone the same debug setup, and VS Code forwards port 5001 from the container automatically, breakpoints included.

**Tweak itself.** Several microservices in different languages, databases and messaging. The dev container runs Docker in Docker, installs .NET, Go, Node.js and Tilt, and a Docker Compose file describes the stack. Tilt adds the feedback loop: rebuild images on code change, hot reload for the editor UI. Cloud dependencies are swapped for compatible local ones, MinIO for Amazon S3 and an OpenID Connect mock server for Google sign-in.

**A Kubernetes cost-monitoring tool.** k3d creates a k3s cluster with a registry inside the dev container, Helm installs Prometheus, and Tilt builds, pushes and deploys. Delete the cluster, rerun the init, and in under a minute everything is back.

## What it buys a real team

At Livecycle, with tens of microservices in Go and TypeScript, custom Kubernetes resources and a CI engine, he reports a build-run-test loop of under 10 seconds, onboarding a new developer in under 3 hours (including provisioning an AWS machine), and adding a new tool in under five minutes. The setup works on both Apple silicon and Intel Macs.

He lists the costs too: the initial setup takes time, some tools are bleeding edge, the environment is more code to maintain, and the approach leans on VS Code, Docker and Linux. Alternatives he mentions include Gitpod, Theia and JetBrains Gateway.

## Who should watch

Tech leads tired of the onboarding wiki, maintainers who want contributors to get past the build step, and platform teams standardising developer environments. The examples and slides are on his GitHub.

## Related Conf42 talks

- Justin Dearing on [Docker and dev containers on Windows](https://www.conf42.com/Python_2025_Justin_Dearing_docker_windows_devcontainers) at Conf42 Python 2025.
- Rizel Scarlett on [developing inside containers with Codespaces](https://www.conf42.com/DevOps_2023_Rizel_Scarlett_developing_inside_containers_codespaces_containerization) at Conf42 DevOps 2023.
- Michael Schilonka on [debugging containers in Kubernetes with Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra) at Conf42 Cloud Native 2022.

[Watch Yshay Yaacobi's talk](https://www.conf42.com/Python_2022_Yshay_Yaacobi_instant_selfcontained_development_environments)

[Watch the talk on YouTube](https://youtu.be/crQAm7-dTh8).

## Watch the talk

[Using development containers for instant developer onboarding](https://www.conf42.com/Python_2022_Yshay_Yaacobi_instant_selfcontained_development_environments) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
