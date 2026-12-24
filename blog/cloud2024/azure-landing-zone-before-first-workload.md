# Build the Azure landing zone before the first workload lands

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/azure-landing-zone-before-first-workload

In short: Atif Siddiqui (Silicon Valley Bank) at Conf42 Cloud Native 2024 on the Cloud Adoption Framework, landing zone design areas and Terraform rollout

Atif Siddiqui opens with an uncomfortable number: per HFS Research, which surveyed over 500 senior executives at some of the world's largest companies, only a third of enterprises are realising their cloud ambitions. In his Conf42 Cloud Native 2024 talk, the Senior Principal Software Engineer at Silicon Valley Bank argues that the fix starts before any workload moves: follow Microsoft's Cloud Adoption Framework, and build an Azure landing zone as the foundation for security and governance.

It is a short, condensed talk, by his own description a flavour of a very large topic, but it packs the framework, the design areas and a deployment recommendation into a few minutes.

## Why start with the Cloud Adoption Framework?

The Cloud Adoption Framework (CAF) is Microsoft's lifecycle framework for cloud programs, and Atif walks its phases in order:

- **Strategy** asks why you are moving at all. Motivations fall into three groups: critical business events (exiting a data centre, a merger or acquisition), migration (cost savings, agility) and innovation (scaling to new markets or regions). They must tie to business outcomes.
- **Plan** turns that into action: assess the application portfolio for migration or modernization, align the people, and check skills, closing gaps with training.
- **Ready** picks an operating model (decentralized, centralized or distributed) and builds the landing zone.
- **Migrate** chooses between rehost (lift and shift), refactor and replatform per workload.
- **Innovate**, **Secure**, **Manage** and **Govern** follow: define business value with stakeholders and ship an MVP, protect data and IP, run each workload by its business criticality on cost and SLAs, and keep checking compliance iteratively.

His favourite part is the least technical. "Alignment, in my mind, is one of the most underrated elements of the framework," Atif Siddiqui said at Conf42 Cloud Native 2024, because the program only succeeds if every stakeholder shares the vision.

## Eight design areas, one foundation

A landing zone is his answer to the enterprise double bind of moving fast while keeping a strong security posture. It is an environment that follows key principles across eight design areas:

1. Azure billing and Microsoft Entra tenant, the top two levels of alignment.
2. Identity and access management, including separation of duties.
3. Network topology and connectivity, since most enterprises still have a data centre and need hybrid links.
4. Resource organization: consistent naming, tagging and subscription design.
5. Security, across network and workloads, with NIST and Microsoft's own benchmarks.
6. Management, led by cloud ops, where SLAs such as RTO and RPO get agreed with the business.
7. Governance, enforcing compliance and security requirements.
8. Platform automation and DevOps, where the platform team leads with infrastructure as code.

## Platform versus application landing zones

There are two kinds. The platform landing zone centralises shared foundations: identity, management and connectivity, often in a hub-and-spoke network. Application landing zones hold the subscriptions for workloads, split into online for internet-facing and corp for internal ones. Microsoft's reference layout adds two more management groups: decommissioned, for subscriptions on their way out, and sandbox, isolated from everything else so experiments can't leak into production.

## Portal, Bicep or Terraform?

Microsoft's landing zone accelerator can be deployed through the Azure portal, Bicep or HashiCorp Terraform. Atif picks Terraform because it has a huge presence in enterprises and suits a multi-cloud strategy. Microsoft publishes the modules in the Terraform registry and on GitHub, with examples tiered from level 100 to 400 (level 300 adds the hub-and-spoke topology). His advice from the slides: consume and configure the modules rather than customising them.

## Who should watch

Cloud platform teams and architects starting an Azure program in a regulated or large organisation, and anyone who has inherited a subscription sprawl and wants the target shape. It is a map, not a walkthrough: there is no live deployment, so follow up with Microsoft's CAF docs and the Terraform examples.

## Related Conf42 talks

- Radu Vunvulea (Endava) on [the top 13 security practices for Azure](https://www.conf42.com/DevSecOps_2022_Radu_Vunvulea_top_13_security_practices_azure).
- Hila Fish (Wix) on [Terraform practices, the good, the bad and the ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).
- Peter O'Neill (Styra) on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).

[Watch Atif Siddiqui's talk](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure)

[Watch the talk on YouTube](https://youtu.be/Hf5uAk8V_vY).

## Watch the talk

[Enterprise flight off Azure Landing Zone](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
