# Treat Terraform like code, and never hand-edit the state file

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/terraform-state-drift-lessons-iac

In short: Eran Bibi (Firefly) at Conf42 DevSecOps 2021 on Terraform habits for immutable infrastructure: modules, remote locked state, data blocks and drift checks

Most Terraform pain comes from a handful of habits: one giant file, a state file on someone's laptop, and a colleague who fixes production in the console. At Conf42 DevSecOps 2021, Eran Bibi, co-founder and CPO of Firefly, shared his short list of lessons from writing Terraform for immutable infrastructure, ending with the one he rates most important: "just treat your infrastructure as code, the same as any other code."

A note on scope: the abstract promises a single-tenant SaaS case study with Kubernetes and Step Functions. The talk itself is a compact list of practical tips, without that worked example. Come for the checklist, not the case study.

## What does immutable mean here?

The concept, as he puts it, is that "you cannot change or alter any configuration after you are provisioning a server." Instead of patching and reconfiguring servers over time, you replace them. You get consistency and predictability, and when something breaks you build new infrastructure rather than reasoning about how each server has diverged. The examples are Terraform, but he says most tips carry over to Pulumi and CDK.

## Keep the blast radius small

- **Modules.** Split the monolithic Terraform file into a root module and child modules (networking, storage) you can reuse across projects.
- **DRY.** Minimise duplicated code, even on a project you think you will finish and forget.
- **Logical separation.** Changes usually touch certain resources, so separate them; a typo in one module should not take down the whole application.
- **Consistency.** Read up on naming conventions before the first project, use variables in a consistent order, and check the Terraform Registry before writing a module someone has already written.

## The state file deserves respect

The state file is how Terraform knows the current state of your cloud and plans the next change, so most of his tips are about protecting it:

- **Use remote state** as soon as more than one person runs Terraform against the same infrastructure. He prefers an S3 bucket as the backend.
- **Back it up.** On S3, turn on bucket versioning so you can roll back to an earlier revision if the state is damaged.
- **Lock it.** With S3, add DynamoDB for state locking, so a second engineer gets a locked message instead of a corrupted file.
- **Do not edit it by hand.** It is human-readable JSON, which is exactly why people try. To bring existing resources under management, use `terraform import`. "I didn't face any situation that required a manually modification of state file," Eran Bibi said at Conf42 DevSecOps 2021, adding that he knows plenty of people who tried and ended up with a corrupted deployment.

## Ask the cloud instead of hardcoding

Data blocks work like a query language over provider APIs. His example: instead of a hardcoded list of availability zones that someone has to update by hand, query `aws_availability_zones` filtered to available ones and feed the result into a variable. Data sources also let projects share information with each other.

## Drift will happen anyway

Once you commit to infrastructure as code, every change has to go through the pipeline, and you should put guardrails in place so nobody can alter infrastructure directly in the console, CLI or API. Even with education and guardrails, though, drift happens: a manual change, or a third-party tool such as a CSPM creating resources on its own. So run tooling that continuously compares your state and HCL against what is actually deployed.

## Give IaC the full CI treatment

His closing tip is the one that ties the rest together. Whatever your application code gets in CI (reviews, static analysis, linters, scanners) your Terraform should get too. He names Terrascan and Checkov for security scanning and Infracost for cost projections, plus proper peer review on every pull request, something teams tend to be looser about for infrastructure. In his experience, once the team started treating IaC as just more code, quality improved steadily.

## Who should watch

Engineers moving from a first Terraform project to a shared one, and team leads who want a short checklist to hand out. Seasoned Terraform users will know most of it; the talk runs well under half an hour.

## Related Conf42 talks

- Hila Fish on [Terraform best practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Naor Paz on [ghost assets and infrastructure drift](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift) at Conf42 Cloud Native 2022.
- Dmytro Prekrasnyi on [managing multiple Terraform projects](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects) at Conf42 DevOps 2024.

[Watch Eran Bibi's talk](https://www.conf42.com/DevSecOps_2021_Eran_Bibi_Writing_Thousands_of_Lines_of_IaC)

[Watch the talk on YouTube](https://youtu.be/29Sbt3Jg2Hk).

## Watch the talk

[Lessons Learned from Writing Thousands of Lines of IaC](https://www.conf42.com/DevSecOps_2021_Eran_Bibi_Writing_Thousands_of_Lines_of_IaC) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
