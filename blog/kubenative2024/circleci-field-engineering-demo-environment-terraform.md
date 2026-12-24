# CircleCI built its sales demos like production, and customers asked in

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/circleci-field-engineering-demo-environment-terraform

In short: Eddie Webbinaro and Moo Olaniyan (CircleCI) at Conf42 Kube Native 2024 on a Terraform and EKS demo platform in three regions that customers now run.

Most sales demos are one-off snowflakes held together by a field engineer's memory. At Conf42 Kube Native 2024, Eddie Webbinaro, Senior Director and Head of Field Engineering at CircleCI, and Moo Olaniyan, Senior Field Engineer, showed the alternative they built: a fully infrastructure-as-code enterprise reference environment on Terraform and Amazon EKS, spread across North America, EMEA and Japan, good enough that customers started asking to run it themselves.

It is a CircleCI talk and the demo shows CircleCI's release features, but the architecture and the lessons apply to any team that keeps rebuilding the same environment by hand.

## Why start with the finished cake?

Eddie credited a former solutions engineer with the rule: "you always got to start the conversation with a finished cake". So the talk opens with the demo. A CircleCI pipeline builds and deploys a sample app, nicknamed Doctor Demo, to EKS clusters in North America and EMEA, and the app's colour shows which version is live. The CircleCI releases dashboard tracks the progressive rollout as traffic shifts to the new version. Eddie then drags the EMEA error rate up to 200%; the release agent spots that the error limit is exceeded, stops shifting traffic and rolls back, while North America carries on. No developer touches a credential, and nobody has to intervene.

## What problem were they solving?

Moo put it bluntly: "Each demo needed to be unique, which meant we were constantly reinventing the wheel." Demos used different tech stacks and different stories, did not reflect enterprise environments, lacked separation of duties and consistent controls, and needed significant prep and cleanup. Customers could not see themselves in them, wanted hands-on access, and sales cycles ran longer as a result.

The team set two goals: cut the effort to deliver a clean, consistent demo with a highly available, reusable environment, and raise the level of conversation with a platform that mirrors real enterprise infrastructure for development, security and operations teams alike. Getting there took technology chats across North America, EMEA and Japan/APAC time zones, then vision chats about the story to tell, while the team kept closing deals the old way.

## How is the platform built?

Two early decisions shaped it. Multi-tenant won over an environment per field engineer: isolation was attractive, but the cost was not justified, and enterprise teams work in shared spaces anyway. Build won over buy: the demo automation tools they found covered only part of the need and lacked the control to mirror customer environments.

The architecture has three layers:

- **Global**: DNS and IAM policies shared by every region.
- **Region core**: EKS clusters, networking, routing and certificates, identical in each region.
- **Region platform**: HashiCorp Vault for secrets, Nexus for artifacts, and namespaces for demo apps.

Everything is code except two one-time manual steps, buying the domain and the initial IAM role setup. Istio is the service mesh and ingress, with Kiali, Grafana and Prometheus for visibility. Secrets get serious treatment: SSO for operator access to AWS, OIDC web identity so pipelines provision the stack without stored credentials, Vault's root key in AWS KMS so Vault auto-unseals, operators restricted to narrow roles outside the pipeline, and pipelines loading further credentials from Vault through predefined policies.

## What happened after launch?

Adoption was slow at first. The environment worked but lacked the wow factor, and the architecture was too tangled for easy contributions. Better demo apps (modular microservices, firmware testing, mobile releases) and visual deploy tracking changed that, and each new field engineer cleaned up a bit more. It became the go-to demo platform, used by teams outside field engineering too.

Then a customer asked: "How do we get our own access to your sandbox environment?" Making that possible meant removing hard-coded IDs and paths, parameterising the setup and finishing the provisioning documentation, which was already about 80% done. The result is portable enough for customer POCs, sandboxes and full trials, and some customers have deployed it locally for testing.

## Who should watch

Field and solutions engineers tired of hand-built demo environments, and platform teams that want a compact reference for layered Terraform on EKS with Vault and passwordless pipelines. The release-dashboard demo is CircleCI-specific; the rest is portable.

## Related Conf42 talks

- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes) at Conf42 DevOps 2023.
- Yuriy Bezsonov on [scaling multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) at the same event.

[Watch Eddie Webbinaro and Moo Olaniyan's talk](https://www.conf42.com/Kube_Native_2024_Eddie_Webbinaro_Moo_Olaniyan_terraform_kubernetes_enterprise_demos)

[Watch the talk on YouTube](https://youtu.be/ig9HvwHxD-s).

## Watch the talk

[How CircleCI's Field Engineer team use custom Terraform modules and K8s to deliver globally distributed & highly tailored enterprise demos](https://www.conf42.com/Kube_Native_2024_Eddie_Webbinaro_Moo_Olaniyan_terraform_kubernetes_enterprise_demos) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
