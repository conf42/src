# Terraform's ugly side is a huge state and a nervous Ctrl+C

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/terraform-good-bad-ugly-at-wix

In short: Hila Fish (Wix) at Conf42 Cloud Native 2022 on Terraform practices from quick wins to long-haul structure, and how Wix runs Terraform as a platform

You change resource X, run a plan, and Terraform announces it will change Y. At Conf42 Cloud Native 2022, Hila Fish, Senior DevOps Engineer at Wix, sorted Terraform habits into the good, the bad and the ugly, from fixes that take a minute to code structure you have to plan for. Her main point: small states and a structure planned ahead are what let Wix run Terraform as a platform for every team.

She works with open-source Terraform only and uses AWS examples, but says the practices apply to any cloud provider.

## Which quick wins pay off in minutes?

Three, each in good, bad and ugly flavours.

- **Version locks.** Lock Terraform, provider and module versions, the way `requirements.txt` or a package lock does. Bad is a constraint loose enough to let breaking changes through. Ugly is no lock at all; Hila Fish said at Conf42 Cloud Native 2022: "Trust me, it is really really ugly."
- **Tags.** Tag everything so costs can be filtered by owner and project. Set defaults such as `managed_by` at provider level so every resource inherits them, and fail pull requests that skip tags. Inconsistent tags are bad; none at all is ugly, and the FinOps team will not thank you.
- **Remote state.** Keep state in a remote backend such as S3, secured (it holds secrets), versioned, and locked during writes. Local, unbacked-up or unlocked state is the ugly version.

## What should be second nature?

Use official community modules before writing your own: they are battle-tested, maintained by someone else and come with linters and formatters already wired up. If you must write one, keep it stateless, generic and DRY.

On variables and locals, she gives module variables a default or validation so a missing input does not break the module, and uses locals as constants that enforce conventions, such as a bucket naming scheme. The live layer, where modules are called, should hold no logic, use tfvars files per region or other breakdown, and reuse environment variables that already exist. File layout follows community modules: `main.tf`, variables, data and outputs, with side resources such as security groups in their own file, and sub-modules once `main.tf` gets crowded (the community IAM and EKS modules split node pools out this way).

Terraform is not a programming language, but the usual code rules apply: source control, KISS, DRY, idempotent modules. She points out that HashiCorp moved the same way: until Terraform 0.13, released in August 2020, you could not use `for_each` on modules.

## How Wix structures Terraform for the long haul

Wix lays out its live code by team, project, cloud provider and region, so a path reads like `bi/airflow/aws/us-east-1`. Each state covers one project in one region, which keeps it small, and each folder has its own CODEOWNERS entry so teams approve their own pull requests. That is what makes it Terraform as a platform: independence for teams, less load on the DevOps group. Accounts are currently handled at region level, which she admits is not great, and a restructure is under way.

The ugly alternative is a structure that allows huge states, which breed surprise dependencies. Hila Fish said at Conf42 Cloud Native 2022: "I'm like what? I changed x not Y."

Workspaces isolate state and suit the same code for many customers (one GCP project per customer) or one service in many regions. But they hide each other from anyone who forgets to list them, and HashiCorp's own documentation says they are not a suitable isolation mechanism between staging and production. If you use them, wrap Terraform in a script that selects the workspace for you. The one use everyone agrees on: a throwaway workspace to test a change before applying it to default.

## Never Ctrl+C a running apply

Run Terraform remotely so there are no local credentials and there is an audit trail. Apply from a saved plan file so you know exactly what lands. Set a timeout: she once had an apply waiting on an auto scaling group of spot instances until the price dropped. Hila Fish said at Conf42 Cloud Native 2022: "And the ugly here is to execute locally and click control c while terraform is running." Interrupted applies corrupt state and cause conflicts.

## Enforcement is the one with no bad side

The community AWS autoscaling module runs a checklist on every pull request: docs, `terraform fmt`, lint, end-of-file checks. Copy that for internal modules with pre-commit hooks or CI, add drift alerts to Slack, and make main the source of truth. At Wix, a push runs checks and a plan, and `atlantis apply` both applies and merges, so what is merged is what is deployed.

## Who should watch

Anyone whose Terraform codebase grew faster than its structure, and platform teams about to open Terraform to other teams. Dense, practical and opinionated, with a real company layout to borrow.

## Related Conf42 talks

- Jim Sheldon on [Terraform and GitOps for Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at the same event.
- Dmytro Prekrasnyi on [managing multiple Terraform projects](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects) at Conf42 DevOps 2024.
- Andrew Kirkpatrick on [self-service, PR-based Terraform](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform) at Conf42 SRE 2021.

[Watch Hila Fish's talk](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices)

[Watch the talk on YouTube](https://youtu.be/xGYPbrbHBls).

## Watch the talk

[Terraform Practices - The Good, the Bad and the Ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
