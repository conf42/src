# Cloud tagging starts with one rule - tag everything new from today

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/tag-every-new-cloud-resource

In short: Tim Davis (env0) at Conf42 Cloud Native 2022 on why resource tags pay off for finance and security, and how to tag a backlog in baby steps

The tag field is the one box everybody skips when deploying a cloud resource, because nothing breaks if you leave it empty. At Conf42 Cloud Native 2022, Tim Davis, DevOps Advocate at env0, argued that this small piece of metadata is how you stop finance and security from asking you what everything is, and that the way out of an untagged estate is a single rule: tag every new resource from today, then chip away at the backlog.

It is a short, lighthearted talk, closer to a pep talk with a plan than a technical walkthrough, and that's fine for the subject.

## What is a tag, really?

Davis keeps the definition minimal: a tag is a filter. A small piece of metadata attached to a cloud resource that does not change how it is deployed or what runs on it, only how you find it. Every major public and private cloud has them, and while not every resource type is taggable, the ones you use most are.

He comes at it from an infrastructure career (systems administration, architecture, then VMware's cloud and developer advocacy team), and his lens is that infrastructure exists for the application that runs the business.

## Who benefits from your tags?

The selling point is selfish in the best way: make other people's lives easier and they stop interrupting yours.

- **Finance.** Reports on what each team, application or resource type costs, such as whether databases are overspending this month or what all those Lambda functions add up to.
- **Security.** What is deployed, what it is connected to, whether something sits on the VPC it shouldn't. With tags, they click the resource or filter a report instead of asking you.
- **Managers.** Who, Davis notes dryly, can run report after report to justify their existence.

## How do you tag an estate that has no tags?

Treat it like any other DevOps change: people and process first, tooling after. "Remember, DevOps is a marathon. It's not a sprint," Tim Davis said at Conf42 Cloud Native 2022, before checking whether the audience got the joke.

The plan is baby steps:

1. **Stop the bleeding.** From today, tag every new resource. The untagged backlog stops growing.
2. **Agree a structure first.** Decide on your tagging scheme before you start applying it everywhere.
3. **Start broad.** Tag all production resources with environment as the key and prod as the value, then do the same for dev, QA and staging. Many teams already split environments by account or cloud, which makes this quick.
4. **Move inward.** Then function: web servers, databases, what each one runs.

How many tags, and which? He gives the engineer's answer, it depends, and declines to prescribe a scheme for you.

## Which tools help?

Infrastructure as code makes automatic tagging easy. He names Yor from Bridgecrew, Terratag from env0, the default tags you can set for the AWS provider in Terraform, tags in Pulumi, PowerShell for Azure and PowerCLI for VMware. Those tools help with both halves of the job: new deployments and updating the existing backlog systematically.

His closing philosophy fits on a sticky note. Work hard today to be super lazy tomorrow.

## Who should watch

Teams that have just been asked by finance for a cost breakdown they cannot produce, and engineers who want a quick argument to bring to their next planning meeting. If you already enforce tagging policies in CI, you can skip it.

## Related Conf42 talks

- Pradeep Gaddamidi on [cloud cost monitoring](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) at Conf42 DevOps 2025.
- Manoj Kalakoti on [FinOps cost governance](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous) at Conf42 Kube Native 2025.
- Naor Paz on [ghost assets and infrastructure drift](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift) at the same event.

[Watch Tim Davis's talk](https://www.conf42.com/Cloud_Native_2022_Tim_Davis_tag)

[Watch the talk on YouTube](https://youtu.be/xJyH4axXGPI).

## Watch the talk

[Tag! You're it!](https://www.conf42.com/Cloud_Native_2022_Tim_Davis_tag) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
