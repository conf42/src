# Terraform can't see the drift it doesn't manage

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/terraform-cannot-see-drift

In short: Stephane Jourdan (CloudSkiff) at Conf42 Cloud Native 2021 on infrastructure drift, three AWS stories Terraform missed, and IaC coverage with driftctl

A clean terraform plan says your code matches the resources Terraform knows about. It says nothing about the access key someone created by hand on a Saturday. At Conf42 Cloud Native 2021, [Stephane Jourdan](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift), CTO of CloudSkiff, co-author of the Infrastructure as Code Cookbook and co-founder of the open-source tool driftctl, told three short AWS stories where drift went unnoticed, and demoed how to measure it.

The talk grew out of user interviews: asked about their biggest pain with infrastructure as code, DevOps engineers, SREs and CTOs kept naming drift. Stephane Jourdan said at Conf42 Cloud Native 2021 that the one thing to remember is "almost everyone experienced infrastructure drift recently, and that drifts can have major consequences, including security."

## What counts as drift?

His definition: what happens when reality and expectations don't match. Your AWS account holds a set of actual resources. Terraform manages part of it. The difference is the drift. The usual sources: manual changes in the console, authenticated Lambdas, microservices and nightly scripts that create or modify resources, another team using another tool, a service your Terraform provider version doesn't support yet, and the new project on a new cloud that nobody had time to automate. The security problem is simple: you can't fix a misconfiguration on a resource you don't know exists.

## Three stories Terraform didn't catch

**The IAM key.** A weekend incident on a freshly deployed microservice. On-call deactivated its access key, created a new one, then attached a broader policy on top of the read-only one. It started working a few minutes later, and the report back on Monday never happened. Terraform applied cleanly forever after, because a new access key and a new policy attachment are new objects outside its state, not changes to managed ones. In the demo, driftctl scanned 59 resources and flagged the unmanaged key on that user.

**The security group.** Early in the pandemic, a couple of people couldn't reach the company network from home, and a manager with enough credentials added an all-traffic rule from anywhere, IPv4 and IPv6, to a group that only allowed SSH from the local network. He named it temp. Terraform ran in CI every hour or so and still reported nothing, because the way the rules were written, an added rule is a separate object. driftctl showed the unmanaged rule and IaC coverage dropping from 85% to 66%. The group stayed open for a very long time.

**The S3 bill.** A London team of about 100 developers uploaded hundreds of gigabytes of throwaway plugin builds to S3 every day. A compliance team in another country agreed not to enable versioning on that bucket, then ran a script whose exception list didn't work and enabled it everywhere. The bucket was declared in Terraform, yet terraform apply reported nothing, and the refresh quietly wrote versioning into the state. As the slides put it, only billing noticed.

## Measuring drift like test coverage

The useful idea is to treat drift like test coverage: a percentage of your cloud that your IaC actually describes. driftctl reports it and can emit JSON, so you can pull the coverage figure out with jq and graph it on a dashboard or a pull request. Filters (JMESPath expressions) narrow a scan to one resource type, such as security group rules. A .driftignore file, modelled on .gitignore, lets you park known unmanaged resources while you import or delete them, and you can bake it into your own image built on the official Docker image.

Once the first report is clean, run it in CI or as a cron job, every hour or so for a modest account. He has seen it used in two opposite places: after terraform apply, to catch the mess left by the scripts that run after it, or before apply, as a safety check so a refresh doesn't silently rewrite state. It also runs happily in parallel with terraform plan, since one looks inside Terraform's scope and the other outside it.

At the time of the talk driftctl was months old: written in Go, Apache 2.0, supporting AWS and GitHub, reading state locally, from S3 or over HTTP, with the next cloud provider chosen by community vote.

## Who should watch

Anyone running Terraform on an account humans can also log into, which is everyone. The demos are short and the stories are painfully familiar.

## Related Conf42 talks

- Naor Paz on [ghost assets and infrastructure drift](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift) at Conf42 Cloud Native 2022.
- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Ashish Rajan on [cloud security assessments](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021), at the same event.

[Watch Stephane Jourdan's talk](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift)

[Watch the talk on YouTube](https://youtu.be/--DgCAQwFVY).

## Watch the talk

[Why you should take care of infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
