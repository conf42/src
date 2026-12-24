# A Docker Compose for Terraform, built to stop memorising workspaces

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/terra-compose-terraform-monorepo-aliases

In short: Dmytro Prekrasnyi (Westwing) at Conf42 DevOps 2024 on Terra Compose, a YAML wrapper that tames Terraform versions and workspaces in a mono-repo

Every mono-repo full of Terraform has one person who knows which project uses Terraform 0.12, which workspace is called live rather than production, and which tfvars file ignores the naming rule. At Conf42 DevOps 2024, [Dmytro Prekrasnyi](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects), Principal DevOps Engineer at Westwing, showed Terra Compose, the small open source wrapper he wrote to move that knowledge out of heads and into one YAML file, borrowing the idea from Docker Compose.

## What does the mess look like?

His starting point is a set of projects in one repository with four kinds of variety. Workspaces, roughly equal to environments, differ per project: some have staging and production, some have live and stage. Structures differ, because some projects split into components and add a directory level, and a shared common project (VPCs, for example) may sit somewhere else entirely. Terraform versions differ between projects, and even between workspaces of the same project while an upgrade is half done.

The pain points follow: switching Terraform versions locally and in CI, snippets that only work for some projects, and workspaces that are invisible to version control. So everyone memorises the combinations, and onboarding a newcomer or pulling a colleague into troubleshooting means a tour of tribal knowledge. The alternative to the long, creeping per-project upgrade is upgrading everything at once, which nobody enjoys.

## Why not Terragrunt or Terraform Cloud?

He compares Terraform Cloud, Terragrunt, Terramate and Terraspace against those pain points. Terraform Cloud is the native SaaS option and good, but pricey, and workspaces still have low visibility. The others each solve some problems while adding their own required files or directory conventions. He wanted something with almost no overhead, and remembered that Docker Compose already solved the same shape of problem for containers: config as code, visible and traceable.

## How does Terra Compose work?

A config file has two blocks: `default`, holding shared properties such as a Terraform version, and `aliases`, one per project-environment pair, which can override anything. The only required property per alias is `path`. Others include `workspace`, `tfvars`, `tfversion`, a backend config, and hooks such as `before_tf_init`.

When you run an action against an alias, Terra Compose reads the config and runs Terraform inside a Docker container at the right version, wrapping the command with the change of directory, init and workspace selection. Actions are plan, apply, workspaces, run (any command inside the container), shell and help. A plan chains init, fmt, validate and plan, so validation always happens, the saved plan is guaranteed validated, and fewer failures turn up in CI later. That is shift-left, enforced by laziness: the easiest command is also the correct one.

## The demo, on AWS

The demo projects create VPCs and security groups only. "And also we will keep terraform state locally for simplicity, but please never do it in production," Dmytro Prekrasnyi said at Conf42 DevOps 2024.

The common project has nonprod and production workspaces; production's tfvars file doesn't match its workspace name, so the alias just names it. Planning is `plan` plus the alias. Apply shows which saved plan file it will use and how long ago it was modified before asking for confirmation, a small touch that prevents applying yesterday's plan by accident. A `debug` suffix skips init, formatting and validation for quick iteration, which he recommends only during development.

The second project shows the edge cases. An app component has integration and live workspaces plus an experimental state directory for integration, selected through a backend config property. Switching between aliases with different backend configs makes Terraform complain on init, so a `before_tf_init` hook deletes the `.terraform` directory. Apply writes to the experimental state and leaves the original untouched. The shell action drops you into the container for poking around.

## What's still unsolved?

He scores it honestly. Version switching, workspace visibility, traceability and onboarding: solved, because they are now attributes in YAML. Snippet compatibility is partly solved. Command chaining works but is hard-coded, so making actions customisable, and letting users add or override actions, is on the roadmap along with rethinking the command interface, since this began as a quick wrapper written three years earlier. Cost and complexity: open source, and in his experience about an hour to set up on a project. He floats a rewrite in Go and invites contributors.

## Who should watch

Teams with a Terraform mono-repo that grew project by project and now has more conventions than people who remember them, and anyone who finds Terragrunt too heavy for what they need. It is short and practical, and the YAML is the whole idea.

## Related Conf42 talks

- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Andrew Kirkpatrick on [self-service, PR-based Terraform](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform) at Conf42 SRE 2021.
- Karol Pieciukiewicz on [private Azure DevOps agents built with Terraform and Packer](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents) at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/R7Ias3EeIYI).

## Watch the talk

[Multiple Terraform Projects in a Mono-Repo. How to Survive a Mess?](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
