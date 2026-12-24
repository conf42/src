# Zero trust for containers, mapped from build to runtime

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/zero-trust-containers-build-to-runtime

In short: Ammar Khan (Auxin) at Conf42 JavaScript 2024 on zero trust for containers - image scanning, microsegmentation, least-privilege IAM, mTLS and runtime policy

Inside the cluster is not the same as trusted. At Conf42 JavaScript 2024, Ammar Khan, DevOps Engineer at Auxin, applies zero trust to containerised environments: five principles (segmentation, runtime security, network security, IAM and image security), mapped onto the build, test, staging and production stages of a pipeline, with before-and-after examples for each.

A note for the JavaScript crowd: there's no JavaScript in this one. It's a platform security talk, useful to anyone whose Node.js services end up in containers, which is most of them.

## What does zero trust actually change?

The old model trusted anything inside the corporate network. That stopped matching reality once workloads spread across microservices, clouds and regions, people started working from home and coffee shops, and every application grew a web of internal and external integrations, plus an open source supply chain where one vulnerable library can hit countless applications.

His one-line summary: "trust is neither binary nor permanent," Ammar Khan said at Conf42 JavaScript 2024. It has to be continuously earned and verified. The process has four steps: establish trust through authentication and authorization, enforce policy across the environment, continuously verify whether that trust still holds, and respond to threats in real time with automated incident response.

For containers specifically, the threats he lists are a compromised host taking its containers with it, vulnerable images sitting in the registry, attacks on running containers, and flaws arriving through third-party images. Zero trust answers with fine-grained access control, least privilege, blocked lateral movement and real-time monitoring, and it also helps with standards such as SOC 2 and GDPR.

## Five principles, five fixes

- **Image security.** Before: images deployed without consistent verification. After: every application, whatever its version, is scanned before deployment, images are signed and checked for tampering, and verification happens at deploy time as an ongoing step in the pipeline.
- **Segmentation.** Before: every container can talk to every other one, which is ideal for lateral movement. After: microsegmentation into isolated groups with their own policies. His example isolates backend containers and allows ingress only from a namespace selector matching backend services.
- **IAM.** Before: containers with broad access. After: least privilege per container, with access revoked when it's no longer needed. In his Harness pipeline example, an IAM role is what allows pulling the image from AWS Elastic Container Registry, so only authorised users and processes get to it.
- **Network security.** All service-to-service traffic encrypted and authenticated, whether containers share a host or not. He shows mutual TLS enforced across a namespace as part of a service mesh.
- **Runtime security.** Containers must behave as designed once deployed. Policies as code replace manual enforcement: if a shell starts as root inside a container, an alert fires for immediate action.

## Where does each control sit in the pipeline?

His lifecycle map is the slide worth screenshotting:

1. **Build**: vulnerability scanning on every build, security policies as code from the start.
2. **Test**: registry scanning, security automation, and admission controls so only trusted components get through.
3. **Staging**: compliance against CIS benchmarks and a container firewall as an extra layer.
4. **Production**: compliance with frameworks such as PCI and NIST, workload protection, runtime scanning and real-time alerts.

The thread through all four is the same idea as the definition: security is a continuous activity in the pipeline, not a one-time gate.

## Who should watch

Developers and DevOps engineers who ship containers and want a vocabulary and a checklist for zero trust, and teams preparing a security roadmap who need the controls laid out by stage. It's a concise overview; the examples are short manifests and pipeline snippets rather than a full lab.

## Related Conf42 talks

- Manpreet Singh Sachdeva on [Kubernetes best practices and security](https://www.conf42.com/JavaScript_2024_Manpreet_Singh_Sachdeva_37_kubernetes_bestpractices_security) at Conf42 JavaScript 2024.
- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Allon Mureinik on [preventing DoS attacks in Node.js](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) at Conf42 JavaScript 2024.

[Watch Ammar Khan's talk](https://www.conf42.com/JavaScript_2024_Ammar_Khan_zero_trust_security)

[Watch the talk on YouTube](https://youtu.be/r9IGCL3xckU).

## Watch the talk

[Real Zero Trust Security for Containerized Environments](https://www.conf42.com/JavaScript_2024_Ammar_Khan_zero_trust_security) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
