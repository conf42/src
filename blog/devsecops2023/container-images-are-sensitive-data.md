# Treat your container images like secrets, because they are

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/container-images-are-sensitive-data

In short: Fouad Mulla at Conf42 DevSecOps 2023 on why containers are not secure by default, and the images, runtime and network fixes that make them so

Containers can make an application more secure, but only if you stop trusting the defaults. That is Fouad Mulla's message at Conf42 DevSecOps 2023. Mulla, a multi-cloud security architect, opens with two figures from an Aqua Security report: in 2021 about 40% of container images were pulled from public sources, and only 12% of containers ran as a non-root user.

Put those together and you get a lot of unvetted code running with more privilege than it needs. The rest of the talk is a checklist for fixing that, from the image to the network.

## Do you need containers to be secure?

No, and Mulla says so up front. Containers are not a prerequisite for application security. Used well, they help: runtime separation, a smaller attack surface because you only deploy what you need, a predefined setup that is easy to patch and consistent, and isolation that helps contain a breach. Used carelessly, they are the opposite. "Using containers without thinking about security is a recipe for a disaster," Fouad Mulla said at Conf42 DevSecOps 2023.

## Where containers bite

His list of challenges is worth pinning to a wall:

- **The daemon attack surface.** Only trusted users should reach the API, it shouldn't be exposed unless needed, and the host needs patching.
- **Secrets management**, where images themselves count as sensitive material, not just passwords and keys.
- **Untrusted content**: compromised or vulnerable images from public registries.
- **Sprawl and ephemeral runtimes.** Containers spin up and die fast and share CPU and other host resources, which makes monitoring and forensics hard.
- **Lightweight isolation.** Containers separate workloads less strongly than VMs, so breakout scenarios matter.

The ephemeral point deserves a moment. An immutable, short-lived container may be replaced before anyone starts the investigation, so the incident plan has to account for logs and records being kept somewhere that outlives the container.

## Images are sensitive data

The takeaway he repeats most: treat container images as sensitive data. Apply strict access control, review them, scan their contents. Start from official, minimal base images, avoid unnecessary packages and tools, and scan regularly as part of the pipeline. Never hard-code secrets into an image.

For the AWS flavour of a secure pipeline, he walks through CodeCommit, CodeGuru to catch credentials embedded in code, AWS Secrets Manager, IAM and CloudWatch, and stresses that Azure or Google Cloud work just as well. For linting Dockerfiles he names Red Hat's dockerfile_lint and Hadolint, and for scanning images two open source tools: Anchore Engine, which plugs into CI/CD so only compliant images reach production, and Clair from CoreOS, which ranks findings by CVE. Cloud registry scanners, such as the one in AWS private registries, cover the same ground.

## Going beyond the defaults

"Docker is not secure by default" is on his takeaways slide, and the fixes are concrete:

- Least privilege, and isolation for sensitive workloads, with gVisor, Kata Containers or hypervisor-based containers where the data justifies it.
- Immutable containers: never patch a running one, replace it. Read-only filesystems cut down the places an attacker can persist.
- Resource limits so a single container can't exhaust the host or be used for a DoS.
- Kubernetes security contexts and pod security policies, or the equivalent in your orchestrator.
- Infrastructure as code to keep environments consistent while the team races to ship.

He frames all of this as a balance between developer flexibility and robust security, not as a gate.

## The network: default deny, then open up

On network segmentation Mulla is direct. Use micro-segmentation and Kubernetes namespaces as boundaries, apply network policies that block everything by default, and add only what each service needs. Isolate sensitive workloads first, which also helps with compliance. Encrypt container traffic with TLS, audit regularly, and consider a service mesh such as Istio or Linkerd for finer traffic control, feeding its logs into whatever WAF, IDS or IPS you already run.

## Who should watch?

Teams moving workloads into containers who want a structured checklist, and security folks who need the vocabulary to talk to platform teams. It is a survey of practices and tools rather than a hands-on demo.

## Related Conf42 talks

- Gufran Mirza on [securing Kubernetes workloads with Istio](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh), also at Conf42 DevSecOps 2023.
- Rob Richardson on [container scanning that runs fast and stays safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) at Conf42 DevSecOps 2021.
- Adrian Gonzalez on [container security](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers) at Conf42 DevSecOps 2022.

[Watch Fouad Mulla's talk](https://www.conf42.com/DevSecOps_2023_Fouad_Mulla_cloud_security_containers_infra_workloads)

[Watch the talk on YouTube](https://youtu.be/UonbyILnlSo).

## Watch the talk

[Cracking the Code of Cloud Security: Protecting Containers Infrastructure and Workloads](https://www.conf42.com/DevSecOps_2023_Fouad_Mulla_cloud_security_containers_infra_workloads) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
