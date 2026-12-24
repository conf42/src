# Ghost assets are gone from AWS but alive in your Terraform

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/ghost-assets-haunt-terraform-state

In short: Naor Paz (Firefly) at Conf42 Cloud Native 2022 on ghost assets, the top five types in 100+ AWS accounts, and how to detect, fix and prevent them

Drift gets all the attention, but the scarier case is the resource that no longer exists at all. At Conf42 Cloud Native 2022, Naor Paz, Director of Product at Firefly, defines ghost assets (cloud resources created by Terraform, deleted by hand or by API, and still sitting in the code and state file) and ranks the five types that turn up most often across more than 100 AWS production accounts.

## How is a ghost different from drift?

Drift is about changes to existing assets. The familiar story: you created everything with code, then patched something in the console. "When we want to make just a small patch here and there, we tell ourselves that we'll add it to the code later, but we usually never do," Naor Paz said at Conf42 Cloud Native 2022. Next terraform plan, you face a list of manual changes and a choice between reverting and codifying.

A ghost is about existence. The asset was removed outside of code, so it is gone from the cloud but present in the code and the state. That leaves two ways to get hurt:

- You meant to delete it, and the next terraform apply quietly brings it back, with its cost and its attack surface.
- You did not mean to delete it, and something you need (a backup, a Lambda function, a database replica) is missing when you need it.

## Which ghosts show up most?

From Firefly's customer data, the top five:

1. **EC2 instances**. Deleted by accident, they take down whatever they ran, from a web server to a database, and a quiet internal service can stay missing for days or weeks. Revived by accident, that forgotten test box costs three to four digits a month and may sit on the internet running old, unmaintained code. A fun detail: EC2 was the second AWS service, launched in August 2006, right after S3.
2. **IAM policies**. Deleting one revokes its permissions from everything attached, which breaks production processes and customer access. Worse for security: explicit deny statements always beat allows, so a deleted policy can remove a guardrail and leave excessive permissions behind.
3. **SQS queues**. Producers can't send, consumers can't read, jobs already in the queue stop.
4. **CloudWatch metric alarms**. Lose the alarm and the first sign of trouble is the SLA breach.
5. **Security groups**. Losing one can cut needed access, and because an asset can have several, it can go unnoticed. AWS won't let you delete a group that is still attached, which keeps this one lower on the list.

## How do you bust them?

He groups the answers into detect, alert, fix and prevent, and covers four options:

- **Firefly**, his company's platform, with a free tier. The inventory filters to ghost assets, Slack alerts fire when a codified asset disappears, and each ghost links to the stack, state file and Git line that created it. To revive it, run terraform apply with a target on that one resource; to bury it, a button opens a pull request that removes the resource block.
- **Lock the cloud**: no non-read console access, only IaC makes changes. It is the ultimate prevention and also expensive, especially when PagerDuty wakes you at 2am and you would rather click than write Terraform.
- **ClickOps**, an open source tool that reads CloudTrail logs to detect console actions, deploys across accounts with AWS Control Tower, alerts through a Slack webhook and ships as a Terraform module with its own Lambda.
- **driftctl**, open source, works from state files, but you schedule it yourself and build your own alerts. He adds a warning: state files can hold sensitive data, so handle them carefully.

## Who should watch

Platform and SRE teams with Terraform estates that predate strict IaC discipline, which is most of them. It is short and concrete, with a clear product section in the middle. His sign-off is the Firefly blessing: may your infrastructure never drift.

## Related Conf42 talks

- Stephane Jourdan on [infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift) at Conf42 Cloud Native 2021.
- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices), from the same event.
- Joshua Arvin Lat on [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

[Watch Naor Paz's talk](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift)

[Watch the talk on YouTube](https://youtu.be/YnSKRbDpS_0).

## Watch the talk

[From Ghost Assets to Infrastructure Drift - Don't Get Spooked](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
