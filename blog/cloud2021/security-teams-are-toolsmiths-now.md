# Security teams can't be gatekeepers in a pipeline that ships hourly

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/security-teams-are-toolsmiths-now

In short: Matt Jarvis (Snyk) at Conf42 Cloud Native 2021 on building security into every pipeline stage, from IDE to admission control, for code, containers and IaC

Most of the vulnerable code in your application was written by someone you have never heard of, two dependencies removed from anything you chose. At Conf42 Cloud Native 2021, [Matt Jarvis](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines), Senior Developer Advocate at Snyk, argued that a security review at the end of the deploy process cannot keep up with continuous delivery, and mapped where security checks belong instead.

His starting point is that application, container and infrastructure are now one thing, declared as code and owned by the same team. Security, in many organisations, still behaves as if it were an external step after deployment.

## What exactly are we securing?

Three classes of thing, and he gives each a number or an example:

- **Open source dependencies.** Modern apps are a small core of homegrown code on top of a huge tree of third-party modules. Matt Jarvis said at Conf42 Cloud Native 2021 that "typically over 70% of all security vulnerabilities are found in these indirect dependencies," the ones you have least control over. His example is an npm package from 2018 that claimed to parse HTTP headers and was actually about 40 lines of remote code execution, hidden behind other dependencies until it ended up under a widely downloaded mail parser.
- **Container images.** Upstream images and full-OS base images bring large numbers of vulnerabilities, and images that were clean at build time pick up new CVEs in production. The fixes are usually cheap: over 40% of Docker image vulnerabilities can be fixed by upgrading the base image, and around 20% just by rebuilding.
- **Infrastructure as code.** Kubernetes YAML, Helm charts and Terraform, often copied from public repos by people who don't fully know what each line does. Big breaches tend to combine an application bug with an infrastructure misconfiguration that widens the blast radius.

On Kubernetes he is blunt: "kubernetes really doesn't give you any guardrails. It's insecure by default." No resource limits by default, so one pod can starve a node. Containers allowed to run as root, with many public images built to do so. Writable root filesystems and the runtime's full set of Linux capabilities, most of which your app never needs.

## Where do the checks go?

He walks the pipeline from left to right:

1. **The developer's machine.** CLI tools and IDE integrations that report severity, exploitability and a fix, not just a list of CVEs, before code reaches a repo.
2. **Git.** Two-factor auth, key hygiene, keeping git updated, no unencrypted config in repos (even local ones), gitignore, strong reviews, pre-commit hooks.
3. **Pull requests and repos.** Automated scans on every PR, plus ongoing monitoring, because a dependency that was clean at commit time may not be today.
4. **Registries.** Use built-in scanning, and keep scanning images you haven't changed, since their base images have.
5. **CI/CD.** Scan in the build, catching upstream changes on every rebuild.
6. **Production.** Scan running containers, enforce policy at admission with Open Policy Agent (for example, refuse unscanned images), and watch the emerging runtime anomaly-detection tools.

## The new job description for security teams

The organisational point is the one worth the half hour. With deployment in developers' hands, Matt Jarvis said at Conf42 Cloud Native 2021, "security teams aren't gatekeepers anymore." Their role becomes advisor and toolsmith: pick tools that fit developer workflows with as little friction as possible, automate the checks at every stage, and let teams keep their velocity.

## Who should watch

Platform and security engineers designing a DevSecOps pipeline, and developers who want the reasoning behind the scanners they are asked to run. It is a vendor talk, and Snyk gets a mention at the developer stage and at the end, but most of the advice is tool-agnostic.

## Related Conf42 talks

- Brian Vermeer on [breaking into containers](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in), at the same event.
- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper), the admission control stage in practice.
- Mofizur Rahman's [Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart), also at Conf42 Cloud Native 2021.

[Watch Matt Jarvis's talk](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines)

[Watch the talk on YouTube](https://youtu.be/VhUYRuhm5pA).

## Watch the talk

[Continuous Security - Building Security into your Pipelines](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
