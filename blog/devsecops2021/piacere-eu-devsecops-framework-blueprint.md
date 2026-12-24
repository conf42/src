# PIACERE, an EU-funded plan to make DevSecOps one pipeline

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/piacere-eu-devsecops-framework-blueprint

In short: Radoslaw Piliszek (7bulls.com) at Conf42 DevSecOps 2021 on PIACERE, a Horizon 2020 framework that models, verifies, sandboxes and deploys IaC

DevSecOps has no complete standard, so a consortium of twelve European organisations decided to build one. At Conf42 DevSecOps 2021, Radoslaw Piliszek, IT systems architect at 7bulls.com, presented PIACERE, a Horizon 2020 research project that wants to take infrastructure from a cloud-agnostic model to verified, sandbox-tested, monitored deployments in a single framework.

Be clear on the scope: this is an architecture tour of a project one year into a three-year run, not a demo. He says so himself. "So we are presenting how we are thinking about it, but not how it works already," Radoslaw Piliszek said at Conf42 DevSecOps 2021.

## What is PIACERE?

The name stands for Programming trustworthy Infrastructure As Code in a sEcuRE framework. The consortium spans academia, business and government, is led by Tecnalia from Spain, and runs from December 2020 to November 2023. 7bulls.com, a certified research and development centre in Poland and France, owns the integration work and the Canary Sandbox Environment. The talk was prepared with his colleague Paweł Skrzypek.

The case for it is the usual DevSecOps one, sharpened for software-defined infrastructure: frequent builds and deploys widen the attack surface, mixed on-premises, edge and multicloud estates add risk, and companies still struggle to bolt security onto DevOps. He acknowledges the XKCD comic about competing standards multiplying, and answers it by saying this end-to-end piece has not been done yet.

## Why snowflakes are the enemy

The goal he dwells on is killing snowflake servers: hand-tuned machines built for one purpose, cared for by an admin who has since left, and drifting quietly away from every standard you set. Anything you are not monitoring can hurt your security.

His fix is GitOps with teeth. A single repository is the source of truth, merge requests are the approval gate, and repository permissions are the access control, borrowing the desired-state model from Kubernetes. "The best way that we have as a humanity developed so far is the usage of version control systems," Radoslaw Piliszek said at Conf42 DevSecOps 2021, and he calls this accountability the one point to take away if you take nothing else. Subversion users are welcome, he adds, since the principle is what counts.

## How the pieces fit together

The design-time half:

- **DOML**, the DevSecOps Modelling Language, describes applications and infrastructure, including security rules, at an abstract, environment-agnostic layer and a concrete layer. You can still reach for a provider-specific feature, at the cost of portability for that part. Modelling tools live in a web IDE built on Eclipse Theia.
- **The infrastructure code generator** turns DOML into runnable IaC, starting with Terraform and Ansible, rather than replacing those tools.
- **The Verification Tool** statically checks both the model and the generated IaC for correctness, known vulnerabilities and security best practice.

The runtime half:

- **A runtime controller** based on BPMN drives the deployment workflow once a verified change lands in the repository.
- **The IaC Executor Manager** runs Ansible and Terraform, understands their state and output, handles reconfiguration and scaling, and is the only component that pulls credentials, for example from HashiCorp Vault.
- **The Canary Sandbox Environment** has a provisioner for opinionated, minimal OpenStack and Kubernetes environments, plus a mocked-cloud tool for checking how IaC behaves against fake provider APIs without calling AWS. Static analysis misses things; dynamic tests get closer to production behaviour.
- **The Infrastructural Elements Catalogue** stores provider offers, what was deployed where, and historic performance and security metrics.
- **The Infrastructure Advisor** deploys monitoring agents during the IEM run, self-heals small discrepancies, and feeds a machine-learning optimiser that trades off cost, performance and availability.

## Is it worth your time?

If you design internal platforms, the talk is a useful checklist of the stages a full DevSecOps flow needs: model, generate, verify statically, test dynamically in a sandbox, deploy with scoped credentials, monitor and optimise. If you want working code and benchmarks, this is the wrong talk; the project was a year old and the diagrams were the deliverable.

## Related Conf42 talks

- Paweł Skrzypek and Alicja Reniewicz of 7bulls.com on [autonomous multicloud serverless deployment](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment) at Conf42 Cloud Native 2021.
- Jim Sheldon on [Terraform, GitOps and Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at Conf42 Cloud Native 2022.
- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.

[Watch Radoslaw Piliszek's talk](https://www.conf42.com/DevSecOps_2021_Radoslaw_Piliszek_Piacere_DevSecOps_automated)

[Watch the talk on YouTube](https://youtu.be/upKbmSiJOk4).

## Watch the talk

[PIACERE - DevSecOps automated](https://www.conf42.com/DevSecOps_2021_Radoslaw_Piliszek_Piacere_DevSecOps_automated) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
