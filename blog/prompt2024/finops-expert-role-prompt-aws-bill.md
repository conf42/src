# Your cloud bill is mostly housekeeping, then ask a FinOps expert prompt

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/finops-expert-role-prompt-aws-bill

In short: Hari Yerramsetty (Flexport) at Conf42 Prompt Engineering 2024 on cutting cloud waste with FinOps basics, role prompts and cost-watching AI agents

Most cloud waste is not exotic. It is the EBS volume nobody deleted, the hackathon instance still running in the other cloud, the S3 bucket full of logs with no lifecycle policy. Hari Yerramsetty, Software Engineer on the infrastructure team at Flexport, spent his Conf42 Prompt Engineering 2024 talk on that unglamorous list, then showed where an LLM fits: as a role-prompted FinOps expert reading your invoice, and later as an agent that shuts down idle resources for you.

Honest scope: this is a broad FinOps primer with a prompt engineering chapter at the end, not a benchmark of AI cost tools. If you already run Karpenter, tag everything and get budget alerts, the first two thirds will feel familiar.

## Where does the money actually go?

He opens with a figure from his slides: studies show up to 30% of cloud spending is wasted through resource mismanagement. The cause he describes is human, not technical. Teams spin up instances and test databases, build features the business later drops, and nobody decommissions them.

His tour of cost drivers is practical:

- **Compute**: bigger instance families get expensive fast, and serverless stops being cheap when you call the same function 100,000 times.
- **Storage**: bucket sprawl in S3, EBS volumes left behind after the VM is deleted (detached, still billed), and RDS databases provisioned with IOPS for traffic that may arrive someday.
- **Data transfer**: NAT gateways, transit gateways, VPC peering and cross-AZ traffic across ten accounts, a charge that creeps up quietly.
- **Third-party services**: licences bought through the cloud provider, such as Red Hat on EC2.

The best anecdote is his own. Engineers on a hackathon project three years earlier forgot to turn off instances in a Google Cloud account, because almost all the company's work lived in one provider. Multi-cloud is mostly a way to have more places to forget things.

## The boring techniques still carry the weight

Right-sizing comes first, with AWS Trusted Advisor flagging idle instances, unattached volumes and databases with no recent connections. In Kubernetes, that means setting requests and limits from what observability says the app uses, rather than handing a service five vCPUs out of caution. His slides put autoscaling at savings of up to 30% compared with static provisioning, with the reminder that scaling down after the Thanksgiving promotion matters as much as scaling up.

He walks the instance menu too: spot for CI/CD and batch work that can survive termination, reserved for the baseline you need 24 hours a day, 365 days a year, on-demand for the rest. Container density, node autoscaling with Karpenter or Cluster Autoscaler, watching for jobs stuck in restart loops, S3 lifecycle tiers, compression and regular data audits round it out.

## Unit economics, in one sentence

Cost allocation tags get the clearest argument in the talk. Hari Yerramsetty said at Conf42 Prompt Engineering 2024: "if you're making a hundred dollars in a transaction and you're spending eighty dollars on a cloud cost That's not a viable business model". Tags tell you which team and which project those eighty dollars belong to, and FinOps is the cultural part: engineers see the cost of a provisioning decision close to when they make it, not when the bill lands at the end of the month.

## What does the LLM do here?

The prompt engineering section is short and concrete. He uses role prompting, giving the model the role of a FinOps expert plus context, and shows two prompts. One asks the model to explain unblended and amortised costs on an AWS bill, which is genuinely useful if you are new to cloud billing. The other hands over an AWS invoice and asks why the bill was higher than usual and how to reduce spend. He notes it works with ChatGPT, Claude, Gemini or Llama.

The forward-looking part is agents built with LangChain or CrewAI: a simple agent that notices a database taking no connections, tells the infrastructure team, and stops it. He presents this as the direction he is excited about rather than something shown running, and the abstract's promise of up to 35% savings is not backed by a worked example in the talk itself.

## Who should watch

Engineers who have just inherited an AWS bill, and teams starting a FinOps practice who want a checklist with names attached. Skip it if you came for prompt techniques in depth.

## Related Conf42 talks

- Yan Cui on [frugal serverless and saving tips](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips) at Conf42 DevOps 2025.
- Manoj Kalakoti on [autonomous FinOps and cost governance](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous) at Conf42 Kube Native 2025.
- Tina Kanth on [template-driven prompts for real-time FinOps](https://www.conf42.com/DevOps_2026_Tina_Kanth_finops_streaming_prompts) at Conf42 DevOps 2026.

[Watch Hari Yerramsetty's talk](https://www.conf42.com/Prompt_Engineering_2024_Hari_Yerramsetty_cloud_efficiency_promptengineering)

[Watch the talk on YouTube](https://youtu.be/bY5_rVkGcB0).

## Watch the talk

[Optimizing Cloud Efficiency with AI-Powered Prompt Engineering: Cost-Effective Strategies for Cloud-Native Platforms](https://www.conf42.com/Prompt_Engineering_2024_Hari_Yerramsetty_cloud_efficiency_promptengineering) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
