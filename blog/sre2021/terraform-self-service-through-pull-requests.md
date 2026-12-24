# Stop running terraform apply for everyone else

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/terraform-self-service-through-pull-requests

In short: Andrew Kirkpatrick (PartnerStack) at Conf42 Site Reliability Engineering 2021 on self-service Terraform via pull requests with Atlantis, Terraform Cloud and env0

Codifying your infrastructure does not stop the Slack messages asking you to change it. At Conf42 Site Reliability Engineering 2021, Andrew Kirkpatrick, Staff Engineer at PartnerStack, shows how to hand those requests back to the people making them: wrap the hard parts in Terraform modules, let a central executor run plan and apply from pull requests, and keep the SRE as the reviewer rather than the typist. He compares Atlantis, Terraform Cloud and env0, demos all three, and explains why PartnerStack picked Atlantis.

## Why isn't infrastructure as code enough?

Andrew Kirkpatrick said at Conf42 Site Reliability Engineering 2021: "So infrastructure as code solves some problems, but not all problems." A codified estate tells you which line of HCL is which bucket, but the requests still arrive by Jira ticket, Slack message and tap on the shoulder: a new VM for capacity, a database setting, a test environment. That is toil, and it is the old dev-versus-ops wall in a new outfit.

What actually needs an infrastructure engineer, he argues, is a short list: changes made safely, tracked to a person or team, reproducible for rollback, peer reviewed like application code, and approved by the right chain of command. None of that requires the SRE to type the command.

## Modules as classes of HCL

His mental model: code is what you want to be true, state is what someone last made true, the APIs are what is true now. Writing Terraform from scratch is daunting for an application developer, so the trick is modules that expose a few attributes and force the rest. His DigitalOcean VM example makes the name configurable, derives backups and monitoring from an environment string, interpolates CPU and memory into the size, and pins region and image so every VM comes out the same. The developer gets a server in the right VPC with the right security groups without knowing either exists.

## Why not just run Terraform in CI?

You can, but HashiCorp's own docs list the traps, and he walks through them. The plan and the apply have to happen on the same commit with a plan file carried between machines. The approval may come hours or days after the plan, when state may have moved. Two PRs against the same project need an order. A CI system built to validate every commit as golden is a slightly odd home for a workflow that pauses for a human.

## Atlantis, Terraform Cloud, env0: what's the difference?

- **Atlantis** is a Go application that answers webhooks from GitHub, GitLab or Bitbucket. You comment `atlantis plan` and `atlantis apply` on the PR and it replies with output as comments plus a status check. It adds project locks separate from Terraform state locks, so a second PR touching the same project is told to wait its turn. Apply requirements reuse your VCS rules: approvals, code owners, mergeability.
- **Terraform Cloud** runs as SaaS, on premises (enterprise plan) or hybrid with agent pools. It has an API, a CLI, approval screens in its own UI, protection against accidental destroys, and status checks but no PR comments. Gotchas he hit: no symlinks, and only its enhanced backend, so it would not read his remote state from a GCS bucket.
- **env0** is built around organisation templates: one-to-many copies of a project as ephemeral environments, with cost limits, time-to-live and per-user environment caps. It comments on PRs but has no status check, and keeps state inside env0, so it suits on-the-fly environments more than long-lived infrastructure.

The demos are refreshingly mundane: delete a Google Cloud DNS record via a PR, get told by Atlantis that someone has to approve before apply, then open a second PR to restore the record and watch it bounce off the lock.

## What does it cost you?

The upside: occasional contributors can make infrastructure changes without a fully configured workstation, every change gets review before execution, and VCS integrations give you audit trails into tools like Jira. The downsides are honest. Module development is slow if every iteration goes through a remote executor, so he builds modules locally first. Security controls move from cloud accounts to your Git host. The executor holds a skeleton key, so its credentials need the same Vault or external-secrets treatment as everything else, and it should not live on the cluster it manages. And badly segmented projects produce terrifying plan output; picture a reviewer reading a plan that wants to remove a hundred servers they never touched.

PartnerStack chose Atlantis because it is open source, free, actively maintained, and its custom workflows let them run arbitrary scripts around plan and apply, for things like special AWS tokens or multiple Kubernetes clusters.

## Who should watch

SREs and platform engineers who are the human bottleneck for Terraform changes, and teams choosing between these three tools. It is a 2021 comparison and he says himself that Terraform Cloud and env0 were moving fast, so check current feature sets, but the CI-versus-executor reasoning holds up.

## Related Conf42 talks

- Tim Davis on [the pitfalls of infrastructure as code](https://www.conf42.com/Site_Reliability_Engineering_2021_Tim_Davis_pitfalls_Infrastructure_as_Code) at the same event.
- Ricardo Castro on [GitOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps).
- Mandi Walls on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil).

[Watch Andrew Kirkpatrick's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform)

[Watch the talk on YouTube](https://youtu.be/_8eFg8dDcjk).

## Watch the talk

[Self-service PR-based automated Terraform](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Kirkpatrick_selfservice_PRbased_Terraform) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
