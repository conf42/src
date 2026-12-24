# A slimmer image is not a safer image, as PetClinic proves

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/container-security-petclinic-scans

In short: Jhonnatan Gil Chaves (Globant) at Conf42 DevSecOps 2023 on scanning container images and hosts in the pipeline, with a Spring PetClinic demo

Shrinking a Docker image with a multi-stage build makes it lighter, not safer, if both versions sit on the same base. At Conf42 DevSecOps 2023, [Jhonnatan Gil Chaves](https://www.conf42.com/DevSecOps_2023_Jhonnatan_Gil_Chaves_security_development_continuous_delivery), DevOps Engineer at Globant, walks through the four security problems of containerised apps and then scans Spring PetClinic twice to show it: two images of very different sizes, the same 40 issues.

## What goes wrong with containers?

Gil Chaves starts from the CNCF glossary definition of a container and the usual benefits: portability, isolation, resource efficiency, and teams moving faster from a laptop to lower environments to production. Then he lists the four challenges, mapped against the OWASP Docker Top 10:

- **Image vulnerabilities**: flaws in the three layers of any image, the operating system, the runtime and the application itself.
- **Misconfigurations**: exposed ports such as 22 for SSH, secrets left in the image, insecure files, and container registries with leaked credentials where an attacker can swap an image for an evil one under the same tag.
- **Supply chain attacks**: code modified somewhere in the lifecycle so the product you ship to customers carries a malicious package. The impact list is data breaches, disruption, privilege escalation and reputation damage.
- **Identity and access management**: what the container can reach, with access control lists, attribute-based access control and, on Kubernetes, RBAC.

For each one the answer sits in the pipeline: vulnerability detection, misconfiguration detection, supply chain checks and IAM enforcement, with the security and compliance section of the CNCF tool catalogue as the menu.

## The demo: two PetClinics, one base image

The repo (jthan24/conf42-2023devsecops on GitHub, with a sensible warning not to run it in production) builds Spring PetClinic two ways. The first Dockerfile compiles with Maven and keeps the whole source tree in the image. The second is multi-stage: build in one stage, copy only the JAR into the production stage. The mini image is clearly smaller.

He then runs Docker Bench for Security against his own Arch Linux host, mounting /etc, the Docker socket and friends read-only. It catches that his Docker daemon was listening on a port without TLS, which he admits he had opened for other proofs of concept.

Next come image scans. A misconfiguration and CVE scan flags the same low and medium findings on both images, because both build on Eclipse Temurin, which is based on Ubuntu. Snyk agrees: 40 issues on PetClinic, 40 on PetClinic mini. Multi-stage builds cut weight and attack surface from the source code, but the base image's vulnerabilities come along for the ride. Pick the base carefully, then scan it anyway.

## The tools are the easy part

The talk closes on people rather than scanners. Selling a DevSecOps culture inside a company is hard, he says, and "it's not easy to sell something like that." Tools are where you start, but the job is getting teams into security training and making security their habit too, "because not all dev teams are open to start for this journey."

## Who should watch

Developers and DevOps engineers taking their first steps with container security who want a concrete demo they can clone and rerun. It is an introductory talk: the scanning is the payoff, and experienced platform teams will know most of the material.

## Related Conf42 talks

- Rob Richardson on [container scanning that runs fast and stays safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) at Conf42 DevSecOps 2021.
- Adrian Gonzalez on [container security](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers) at Conf42 DevSecOps 2022.
- Jhonnatan Gil Chaves's earlier talk on [secrets in cloud and Kubernetes](https://www.conf42.com/DevSecOps_2021_Jhonnatan_Gil_Chaves_secrets_cloud_kuberentes).

[Watch the talk on YouTube](https://youtu.be/MF-tEAaAC4c).

## Watch the talk

[DevSecOps: Adding security to development for reliable continuous delivery](https://www.conf42.com/DevSecOps_2023_Jhonnatan_Gil_Chaves_security_development_continuous_delivery) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
