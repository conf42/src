# Publish the container images that fail your scans (with a different key)

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/container-security-four-phases

In short: Adrian Gonzalez (Microsoft) at Conf42 DevSecOps 2022 on securing containers across four phases, from Dockerfile to registry, CI pipeline and production

Container security isn't one scanner in one pipeline step; it lives in four places, and most teams only cover one or two. At Conf42 DevSecOps 2022, Adrian Gonzalez, Principal Software Engineering Lead at Microsoft, walks through all four - building images, securing the registry, the CI pipeline and production - with the Dockerfiles, Docker commands and Azure DevOps tasks he actually uses.

His closing advice frames the whole thing. "Decisions are all about ratios between convenience and security," Gonzalez said at Conf42 DevSecOps 2022, and his rule is to start weighted towards security, because shifting towards convenience later is cheaper than recovering from a breach.

## What goes into a secure image?

Four habits for the Dockerfile:

- **Stay current.** Recent OS and container tooling versions, installed the boring way: remove old versions, add the GPG key, set up the repository, pin the Docker Engine and Compose versions you want.
- **Run as a non-root user.** Create the user and group, switch to root only for the steps that need it (his Golang example installs dependencies as root), then switch back before the image is done. A few non-root users with sudo is acceptable, but keep them few and segmented.
- **Pull from trusted registries**, on-prem or in a public cloud such as Azure, AWS, Google or JFrog Artifactory.
- **Keep it lean with multi-stage builds.** His Node example builds with Yarn and all its npm packages, then copies only the build output into an `nginx:alpine` image. Fewer dependencies, fewer CVEs.

## How do you lock down the registry?

A private registry, he points out, is just a registry with stronger network policy around it: firewalls, source IP ranges, port policies. Security partly by nobody knowing it exists. On top of that, sign images with Docker Content Trust (`docker trust key generate`, add the signer, `docker trust sign`), so consumers get a chain of custody and know who to call when an image turns out to be bad.

Access control is where he gets granular. In Azure Container Registry an account is an ID plus roles, and a role is permissions on an asset. The least privileged key can only pull one image; a contributor key covers a couple of repositories; the most dangerous key is anything scoped to the whole registry, even if it can only pull.

## What does the pipeline actually do?

His CI agents get the same treatment: a pull-only key for most pipelines, a contributor plus image signer key for pipelines that push (so consumers know which pipeline produced an image), and an owner key that only a DevSecOps automation provisioning new repositories should ever hold.

The pipeline itself has four steps on every container code change:

1. **Build** with `docker build`.
2. **Test** the container like code, with tox driving pytest and the testinfra package: files exist, environment variables and ports are right, the process user is correct. He catches his own sample test asserting the user *is* root and suggests asserting it is not.
3. **Scan** with Trivy, twice: once that passes on low and medium findings, once that fails the build on anything high or critical. He also lists Aqua, the Dependency-Check plugin for SonarQube and WhiteSource as alternatives.
4. **Version and publish.**

## Why publish images that failed?

This is the least obvious idea in the talk. In his experience "it's worthwhile to publish even the images that failed previous tests" - tagged with a failed suffix, pushed by a separate key into a separate repository - so the people fixing them can pull the exact broken image and troubleshoot it. Passing images get a specific version (semver or the CI build ID) plus `latest`. He's wary of `latest`: it's convenient, which is exactly why a vulnerability pushed there reaches far more consumers than one pushed to a pinned version.

## What about production?

Three controls: network segmentation down to individual containers (he calls it nano-segmentation), resource quotas because a container has no CPU or memory limits by default and a hijacked one can starve its neighbours, and continuous monitoring. For the last he uses Microsoft Defender for Containers, which covers environment hardening, ongoing vulnerability assessment (new CVEs keep appearing for images that passed CI months ago) and runtime threat protection mapped to the ATT&CK for Containers matrix.

His team-level takeaways: make everyone aware of the practices, use RBAC so nobody can switch off pipeline control gates in a hurry, and hold each other accountable.

## Who should watch

Developers and DevOps engineers shipping Docker images, especially on Azure. The pipeline examples are Azure DevOps and Azure Container Registry, but the Docker, Trivy and testinfra parts transfer anywhere. A solid end-to-end checklist rather than an exhaustive treatment of any one phase.

## Related Conf42 talks

- Anais Urlichs on [cloud native security in the SRE culture](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture), with more on running Trivy in-cluster.
- Mathieu Tortuyaux and Sayan Chowdhury on [securing and hardening containers and hosts](https://www.conf42.com/DevSecOps_2021_Mathieu_Tortuyaux_Sayan_Chowdhury_securing_hardening_containers_hosts) at Conf42 DevSecOps 2021.
- Deepu K Sasidharan on [Kubernetes and container security](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers).

[Watch Adrian Gonzalez's talk](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers)

[Watch the talk on YouTube](https://youtu.be/743kj-xCoQI).

## Watch the talk

[How to Contain Security in your Containers](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
