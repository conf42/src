# You can't optimise a cloud bill you can't attribute

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/cost-transparency-before-cost-optimisation

In short: Vaibhav Chopra (Expedia Group) at Conf42 Platform Engineering 2023 on tagging, chargeback and a cost culture built top-down and bottom-up

Quarterly cost-cutting sprints treat the symptom; the bill grows back by next quarter. At Conf42 Platform Engineering 2023, Vaibhav Chopra, Engineering Leader at Expedia Group, argues for a cost culture where efficiency is part of every feature, and lays out the order to get there: know the cost, analyse and predict it, optimise it, then make it everyone's job.

It is a framework talk in the FinOps tradition, and a sensible checklist for a platform team that has just been handed the cloud bill.

## Why bother?

Because cloud is a big slice of operating expenses. Vaibhav quotes Gartner's April 2023 forecast that worldwide public cloud end-user spending would reach nearly $600 billion in 2023. He frames FinOps as DevOps for money, finance and engineering at one table, and cites the FinOps Foundation's maturity assessment: 71.3% of organisations in crawl, 25.3% in walk and only 3.4% in run. Crawl means teams are just getting educated; run means cost is aligned with organisation-wide OKRs set by leadership.

## Step one: know your cost

Vaibhav said at Conf42 Platform Engineering 2023: "Our first target always should be the cost transparency." Optimisation comes after you have a baseline. The flow:

1. Define metadata tags (domain, application) for every cloud resource, whether EC2, S3, EBS or anything else.
2. Enforce them with guardrails and policies so untagged resources don't slip through.
3. Split cost by stage: development, operational and maintenance, including staging that must mirror production and workloads that could run on demand as functions.
4. Visualise it, with traffic trends next to cost trends.

## Step two: analyse and predict

Go from coarse to fine: by domain, then application, then resource type (object storage, compute, networking). For unit economics, form a FinOps focus group mixing finance and cloud people, and agree a cost attribution model that leadership can read at a glance.

Then the data habits: reconcile cloud billing against your own usage data daily or weekly, charge costs back to the owning application or domain (teams don't own a cost they never see), name the top idle and underutilised resources, factor in seasonality such as a festival sale, and predict a quarter ahead before trusting longer forecasts.

## Step three: quick wins, then strategic ones

Short term is the infra layer. Compute is the first bet: idle resources and right-sizing, visible through open source tools such as Grafana and cAdvisor on Kubernetes. Balance spot and on-demand, keeping critical workloads off spot. Switch off what isn't used, like dev environments at weekends. Scale vertically as well as horizontally. And set log retention policies, a cost most teams forget.

Long term is the application layer, designed with cost in mind: language choice (he mentions Rust for resource efficiency), cost as a real factor in buy-versus-build, database choice and sharding, NAT gateway and Transit Gateway traffic, third-party API calls, and data transfer, retrieval and archive costs.

## How do you make it stick?

Run both directions at once. Top-down: put cost into org-wide strategic initiatives, add cost KPIs to OKRs, and add cost optimisation to the definition of requirements so every new task asks whether it could cost less. Bottom-up: show the cost impact of a Terraform or Ansible change at commit time, add retention policies and stale-PR cleanup to CI/CD (his example: dev cluster labs cleaned up after seven days without activity), and alert on thresholds, such as an app that hasn't used its requested CPU and memory in 15 days. Then put the money next to the cores, because people act once they see what their idle requests cost.

## Who should watch

Platform and DevOps engineers asked to bring the bill down, and managers who want a FinOps vocabulary. There are no case-study savings figures; the value is in the structure.

## Related Conf42 talks

- Ganeshkumar Palanisamy on [optimising multi-cloud data platforms with AIOps and FinOps](https://www.conf42.com/Observability_2025_Ganeshkumar_Palanisamy_platforms_scale_finops) at Conf42 Observability 2025.
- Pradeep Gaddamidi on [cost-effective cloud monitoring and logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) at Conf42 DevOps 2025.
- Hari Yerramsetty on [mastering cloud cost efficiency](https://www.conf42.com/Chaos_Engineering_2025_Hari_Yerramsetty_cost_optimization_success) at Conf42 Chaos Engineering 2025.

[Watch Vaibhav Chopra's talk](https://www.conf42.com/Platform_Engineering_2023_Vaibhav_Chopra_optimise_your_platform_cost)

[Watch the talk on YouTube](https://youtu.be/otivU4xTjXA).

## Watch the talk

[Optimise your Platform Cost](https://www.conf42.com/Platform_Engineering_2023_Vaibhav_Chopra_optimise_your_platform_cost) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
