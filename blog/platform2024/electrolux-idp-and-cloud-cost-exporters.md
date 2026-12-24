# An oven sold once costs cloud money forever, so Electrolux put cost next to latency

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/electrolux-idp-and-cloud-cost-exporters

In short: Long Zhang and Vladimir Shcherbinin (Electrolux) at Conf42 Platform Engineering 2024 on a Backstage IDP for infrastructure and open source cost tools

Electrolux sells a connected oven at a fixed price, and from then on the oven and its app keep talking to the cloud on Electrolux's bill. At Conf42 Platform Engineering 2024, Senior SREs Long Zhang and Vladimir Shcherbinin of Electrolux show how their platform team turned a stream of support DMs into a Backstage-based internal developer platform, then made cloud cost visible on the same dashboards as service metrics, with tools they have open sourced.

It is a practitioner talk from a team running services for appliances in three categories, taste, care and wellbeing, on AWS, Azure and Google Cloud, which the abstract puts at more than 10 million connected appliances worldwide.

## From DM queue to self-service

Shcherbinin describes where they started, about three years earlier: an SRE team fielding access requests, infrastructure issues and requests for data from production databases all day, while developers waited. "It feels every day that you are the most important person in the world," Vladimir Shcherbinin said at Conf42 Platform Engineering 2024, and he did not mean it as a compliment.

A Python script that automated their Terraform made them faster but did not remove them from the loop. Meanwhile the organisation grew from about 20 developers to more than 300, and the platform team did not grow with it. So they built a platform: first a home-made one, then Backstage, initially just its UI, later its authentication and catalogue too.

## What does the platform actually do?

- **Onboarding**: a user onboarding plugin with access policies pre-defined from the org structure, so engineering leads grant every access a new joiner needs on one page and never message the SREs.
- **Infrastructure from templates**: production-ready Terraform modules behind a UI. Pick the EKS template and the platform creates the VPC and cluster, then installs the autoscaler, ingress controller, Datadog agent and their own cost exporter, so logs, metrics and cost show up without the developer configuring anything.
- **An escape hatch**: teams that need something without a template, such as a proof of concept with a new IoT technology or a rarely used DNS setup, write their own Terraform modules, which still run through the platform so everything is tracked in one place.
- **Versioned templates**: improve a template and running infrastructure is updated automatically, with approval flows, auditing and cloud data sync.
- **Service management**: CI/CD status, secrets, registry images, pod restarts and manual deploys of a chosen version, all from one page with no direct cluster access.

The payoff Shcherbinin quotes is a backend developer telling him that infrastructure used to be a black box, abstract and scary, and that once it was visualised and safe to use he started doing things on his own. Because the original platform was heavily customised and AWS-only while teams asked for Google Cloud and Azure, they started an open source rewrite intended to replace it, beginning with infrastructure management.

## Why don't developers care about cost?

Zhang takes the cost half. Management asks what project X costs, what the trend is and how to cut it, questions that need aggregation across clouds. Developers, when asked, often answered that they simply don't care. Then a cost spike arrives, management asks why, the platform team cannot tell what the resources are used for, and the ball goes back to the developers anyway.

Their answer comes in two parts:

- **Cost metric exporters**: services that pull cost data from a provider (the AWS one uses the Cost Explorer APIs) and expose it as Prometheus metrics, so cost lands in Grafana or Datadog next to the service's own metrics. Vendor-neutral, extensible and listed on the Prometheus exporters page.
- **InfraWallet**: a Backstage plugin that aggregates cost from AWS accounts, Azure subscriptions and Google Cloud into the standard FOCUS categories, with grouping, filters and caching.

## Cost without context is just a bigger number

InfraWallet's business metrics feature puts unit economics on the cost graph: monthly active users, transactions, connected devices. If active users double and cost rises a little, the cost per user just fell. Zhang's real story: the IoT category's daily cost jumped while connected appliances barely moved, and the IoT team quickly traced it to air conditioners misconfigured to send unnecessary messages to AWS IoT.

Tools are only the start, he says. Electrolux runs regular cost optimisation programmes, run like a competition, in which developers use the platform's cost views to propose savings across databases, messaging, storage, logs, APM, metrics and CI/CD. The last round saved $32,101 a month. His summary for everyone: "cost engineering is not only about techniques. But also about culture."

## Who should watch

Platform teams drowning in Slack requests, and anyone trying to get developers to look at cloud cost without nagging. It is concrete, and the cost tools are on GitHub under electrolux-oss to try.

## Related Conf42 talks

- Long Zhang and Kristina Kondrashevich on [bringing chaos engineering to your organization in a fun and continuous way](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous) at Conf42 Chaos Engineering 2024.
- Pradeep Gaddamidi on [cost-effective cloud monitoring and logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) at Conf42 DevOps 2025.
- Christian Denich and Robert Hoffmann on [thinking developer productivity, not developer platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at Conf42 Cloud Native 2024.

[Watch Long Zhang and Vladimir Shcherbinin's talk](https://www.conf42.com/Platform_Engineering_2024_Long_Zhang_Vladimir_Shcherbinin_connectivity_infrastructure_engineering)

[Watch the talk on YouTube](https://youtu.be/X-wMySMmHug).

## Watch the talk

[Beyond Connectivity: Full Life-Cycle Infrastructure Orchestration and Cost Engineering](https://www.conf42.com/Platform_Engineering_2024_Long_Zhang_Vladimir_Shcherbinin_connectivity_infrastructure_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
