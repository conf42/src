# Grenade testing finds the platform versions that don't blow up together

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/grenade-testing-version-combinations

In short: Jonathan Mounty (Cisco) at Conf42 DevOps 2024 on grenade testing, a cheap automated check of which Kubernetes platform tool versions work together

Jonathan Mounty, a cloud engineer and engineering leader at Cisco, shares a testing technique his team built for a Kubernetes-based multi-cloud platform with hundreds of clusters at Conf42 DevOps 2024. They call it grenade testing: whenever a core platform tool ships a new version, a pipeline builds a real minimal cluster with the latest of everything else and records whether the combination works. It cut the time to detect version incompatibilities from weeks to hours.

"Grenade testing itself actually involves no actual grenades, but it does provide an output of compatible versions that don't blow up when they're used together," Jonathan Mounty said at Conf42 DevOps 2024.

## Why isn't unit plus integration testing enough?

His team owns everything from the data centre to the application layer: environment definitions, the machines, the control plane, metrics and observability, and the deployment pipelines. The stack is mostly CNCF: a manifest of sizes, instance types and core versions turned into Terraform by two tightly coupled in-house tools, infractl and federated-infra; a control plane provisioned with Ansible and Kubespray (in his words, lots of relatively horrible Ansible); Helm for application deploys; and a command-and-control cluster running the automation, all stitched together by pipelines in a workflow engine such as Argo.

At that scale, configuration and version combinations become the critical point of failure. The slide-ware pipeline always looks green. The real one has a misconfigured cluster breaking Terraform rendering, a fix you thought was backward compatible that was not, and the engineer who pushed at 4:47 on a Friday before a week of PTO, found by everyone else at 9:24 on Monday.

Combinatorial testing of every version is intractable. Unit tests stop at the component boundary. Full integration environments get expensive fast, especially when every use case of the platform wants its own environment and nobody wants theirs changed often. And semantic versioning, he notes, is not respected as much as we might like.

## How does a grenade test run?

They split failures into two kinds: before a control plane exists (broken config, Terraform or Ansible) and after (application incompatibility, bad networking, misconfigured base images). Then:

1. Identify the core tools most likely to break the control plane: infractl, federated-infra, the Kubernetes provisioning step and the base image.
2. When any of them releases, a monitoring pull request triggers a pipeline that pulls the latest versions of the others and brings up minimal clusters in several places, for example the private data centre, AWS and a Cluster API cluster.
3. Check the control plane is healthy, install base applications, run minimal tests.
4. Record the version combination as passed or failed in a log committed to the main branch; on failure, identify the faulting component and notify the engineer via blame.

Because it always pulls latest, it also nudges teams towards current versions. It runs in a mimic of production with the production pipelines, without paging, and it is not a chaos monkey.

## The cluster that stays up

The clever extension: the latest successful grenade cluster is left running as a permanent test target, and the previous one is destroyed. New Helm chart versions are deployed against it automatically and can optionally be merged straight into the integration environment if they work, which shrinks drift between development and production. Teams can plug in their own tests, for example networking expectations.

## Where it sits, and what it does not do

On his comprehensive-versus-maintainable chart, grenade testing sits between stubbed integration tests and full integration and system tests: broad brush, mostly automated, low cost. Manual acceptance testing stays at the far end, "which may well be the worst job maybe ever".

He is candid about the limits. Figuring out who to blame is hard when one version bump carries several pull requests, or a flaky API or capacity shortage fails the run. It does not validate application behaviour, only that things deploy. Platform apps like a CNI can break clusters in creative ways unrelated to base images. AWS can fail where the private data centre passes because the Terraform differs. And it needs engineering time to maintain.

The wins: more confidence in releases, automatically generated compatibility information, build success data to judge platform quality, and no per-application test environments to keep current. His favourite before-and-after: the first challenge for a new platform engineer is still building your first cluster, but now at least the versions are known to have worked once.

It is a concept rather than an open-source project, and Mounty credits colleagues Jon-Paul Sullivan and Lorne Hyde for the build.

## Who should watch

Platform teams running many clusters with in-house provisioning tools, and anyone whose integration environment has become a political negotiation. It is a short talk with a reusable idea.

## Related Conf42 talks

- Ram Mohan Rao Chukka on [KUTTL for better end-to-end testing](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing).
- Debosmit Ray on [declarative, GitOps-built developer platforms](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms), from the same event.
- Bianca Popu on [testing infrastructure on GitHub](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing).

[Watch Jonathan Mounty's talk](https://www.conf42.com/DevOps_2024_Jonathan_Mounty_automared_grenade_testing_platform)

[Watch the talk on YouTube](https://youtu.be/prvToFySyBU).

## Watch the talk

[Automated ‘Grenade Testing’ for Platform Components](https://www.conf42.com/DevOps_2024_Jonathan_Mounty_automared_grenade_testing_platform) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
