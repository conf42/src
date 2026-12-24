# The CEO wanted his own VMs, so Bitovi turned GitHub into the platform

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/ceo-wanted-a-vm-github-actions

In short: Leo Diaz Longhi (Bitovi) at Conf42 DevOps 2024 on wrapping Terraform and Ansible in GitHub Actions so any developer can deploy infrastructure from a workflow

It started with the CEO asking the infrastructure team to set up a VM for him, and then asking why he had to ask. At Conf42 DevOps 2024, Leo Diaz Longhi, Platform Engineer at Bitovi, tells how that request turned into a catalogue of open source GitHub Actions that let a developer deploy anything from a static site to an EKS cluster by adding a workflow and a few inputs.

The point is not Bitovi's tooling in particular. It is that GitHub Actions, used with a bit of discipline, already gives you the pieces of a platform: an interface (inputs and outputs), an implementation you can hide (the action's steps), and an audit trail (the repository).

## How did they get from scripts to a platform?

He walks the evolution in three steps. No DevOps: sysadmins with Bash or Python scripts, config files and documentation, plus a lot of clicking in cloud consoles. Slow and easy to get wrong. DevOps: Terraform and Ansible brought standards and automation, but every environment still needed variables set and settings tweaked by hand, and someone from DevOps had to step in.

Bitovi's first answer was BitOps, an open source tool that bakes the IaC tools, automation scripts and pre/post hooks into a Docker container, so nothing needs installing. That still left config files to write, a repository layout to follow, and a Docker engine to run it on. GitHub Actions closed the gap: the scripts that generate what BitOps needs moved into the actions, and the configuration moved into workflow inputs.

He is clear that BitOps is not required. Some of their most popular actions don't use it at all.

## An action is a Terraform module with a nicer front door

From the DevOps engineer's side, `action.yaml` declares inputs and outputs and lists the steps: a command, a script or a call to another action. It wraps the IaC tools and isolates the developer from them, exposing only what you choose. He makes the comparison himself: if you know Terraform, it looks a lot like handling inputs and outputs in a module.

From the developer's side, deploying to an EC2 instance is one more workflow next to the lint and test ones. Deploying Storybook to GitHub Pages collapses to a single step. And each action offers an input variable to download an artifact with the generated Ansible and Terraform code, so the curious can see exactly what ran, while the repository itself stays free of scripts and Terraform files.

## Sensible defaults from the repo itself

The trick that made reuse bearable: instead of setting a dozen Terraform variables per deployment, the actions derive them from repository specifics such as the repo name or the branch, and fall back to sane defaults for the rest. Need a bigger instance, a database proxy or an exposed port? Change one input.

"That way you can get your resource up and running with little to no intervention in just a few minutes," Leo Diaz Longhi said at Conf42 DevOps 2024.

Building one action per need got slow, so they pulled the shared code into a common layer for all actions. That is the Commons framework his colleague Karamveer Kaur Sangha demos in her talk at the same event.

## What does the platform engineer see?

Environments as repositories. His example has three infrastructure repos, dev, QA and prod, each with a workflow per resource: an EFS volume, an RDS database, Docker on EC2. Copy the dev repo, change the variables, and you have QA in minutes. Workflows can run on manual triggers or schedules, and the repo history doubles as a record of what was deployed when.

The catalogue they built in a few months includes React and Storybook to GitHub Pages, static sites to S3 with a CDN and Route 53, Docker build-tag-publish, Prometheus and Grafana, ECS and EKS clusters, Aurora, RDS and Redis, EFS and self-hosted GitHub runners.

## Who should watch

Small platform teams, or DevOps engineers who keep getting the same infrastructure request, and anyone weighing whether they need a developer portal before they need a good set of reusable workflows. It is short and conceptual; pair it with Karamveer Kaur Sangha's demo to see the moving parts.

## Related Conf42 talks

- Karamveer Kaur Sangha on [deploying Prometheus with a GitHub Action](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus) at the same event.
- Andrew Kirkpatrick on [self-service, PR-based Terraform](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform) at Conf42 SRE 2021.
- Ranjan Mohan on [managing GitHub Actions across multiple projects](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects) at Conf42 DevSecOps 2022.

[Watch Leo Diaz Longhi's talk](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/8gcnuy3p5ZI).

## Watch the talk

[GitHub as a Platform Engineering Platform](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
