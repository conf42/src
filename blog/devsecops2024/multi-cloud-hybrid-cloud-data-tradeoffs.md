# Multi-cloud buys you redundancy, hybrid buys you data sovereignty

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/multi-cloud-hybrid-cloud-data-tradeoffs

In short: Prashanth Reddy Kora (Centene Corporation) at Conf42 DevSecOps 2024 on what multi-cloud and hybrid cloud give data teams, and what they cost

Multi-cloud and hybrid cloud get mentioned in the same breath, but they fix different problems. At Conf42 DevSecOps 2024, Prashanth Reddy Kora, Cloud Database Engineer at Centene Corporation, gives a short, numbers-heavy overview of both for data management: multi-cloud is mostly about not betting the business on one provider, hybrid is mostly about keeping regulated data where the auditors want it. Both come with the same bill for integration, security and skills.

Expect a survey talk, not a migration story. The abstract talks about cloud database systems and performance gains; the talk itself is a compact tour of the two architectures, the market figures behind them and a list of best practices. It is short enough to watch over a coffee.

## What is the difference, in one line each?

He keeps the definitions tight. Multi-cloud means using two or more cloud providers, public or private, to spread workloads, which avoids vendor lock-in and adds redundancy. Hybrid cloud joins private or public clouds with on-premises infrastructure, so you choose where each piece of data is stored and processed.

The framing figures come from the analysts: Gartner's forecast that 95% of digital workloads will be cloud-native by 2025, and IDC's prediction that the global datasphere will reach 175 zettabytes. That second number is the reason the talk exists. At that volume, where the data lives is an architecture decision, not a default.

## Why would a data team run on more than one cloud?

Kora lists four benefits of multi-cloud, each with a survey figure attached:

- **Redundancy**: spread workloads so one provider's outage does not stop the business; 63% of organisations report improved business continuity.
- **Vendor flexibility**: pick services per workload, with his examples being AWS for scalability, Google Cloud for AI and Azure for enterprise applications.
- **Cost optimisation**: competition between providers, with 45% of businesses reporting cost reductions.
- **Performance**: place workloads on the provider that runs them best.

He sizes the multi-cloud market at $15.3 billion in 2020, growing to $44.6 billion by 2027, an 18.4% annual growth rate. Treat these as industry context rather than measurements from his own systems; the talk does not show a production deployment.

## Where does hybrid cloud earn its keep?

For data, hybrid has the sharper argument, and it is about regulation. Prashanth Reddy Kora said at Conf42 DevSecOps 2024: "Sensitive data can remain on prem or the private clouds to meet the compliance needs like GDPR or any HIPAA while non sensitive data leverages public cloud resources."

That is the pattern most regulated shops end up with whether they planned it or not, and naming it out loud helps. His other two hybrid benefits are scaling on demand through public cloud capacity (he cites operations scaling 4.5 times faster than traditional on-prem setups) and gradual legacy integration, so you modernise one system at a time instead of attempting a single big move. He quotes 87% of IT leaders favouring the hybrid model, and the hybrid market growing from $73.7 billion in 2020 to $171.9 billion by 2025.

## What breaks when the data is spread out?

The challenges section is the part worth bookmarking. Integration is hard because the clouds are built differently. Security gets harder because there are more places for data to be. Skills are scarce, because people who know two clouds and your on-prem estate are rare. Compliance policies evolve, and 53% of organisations struggle to keep up with them across environments. And cost: "without proper governance. Cloud costs can spiral out of control."

His fixes are four practices rather than products: strong data governance policies, data integration tooling (ETL and data virtualisation), cloud-agnostic technologies to keep lock-in in check, and continuous monitoring of performance and spend, which he says can cut costs by up to 30%.

## Who should watch?

Architects and data engineers who need a vocabulary and a set of numbers for a multi-cloud or hybrid conversation with management, and anyone new to the topic who wants the trade-offs on one page. If you already run Postgres across two clouds and an on-prem cluster, you will know most of it; the compliance split is the bit to steal for your next design review.

## Related Conf42 talks

- Adithya Sirimalla on [resilient multi-cloud databases](https://www.conf42.com/Incident_Management_2025_Adithya_Sirimalla_multicloud_databases_resilience) at Conf42 Incident Management 2025.
- Mor Manor on [data security posture inside cloud databases](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture) at Conf42 Cloud Native 2022.
- Rob Earlam on [multi-cloud deployments with GitHub Actions](https://www.conf42.com/Cloud_Native_2023_Rob_Earlam_multicloud_deployments_github_actions) at Conf42 Cloud Native 2023.

[Watch Prashanth Reddy Kora's talk](https://www.conf42.com/DevSecOps_2024_Prashanth_Reddy_Kora_data_security_cloud)

[Watch the talk on YouTube](https://youtu.be/gnfReOI5jTU).

## Watch the talk

[Transforming Data Security and Efficiency: The Strategic Shift to Cloud Database Systems](https://www.conf42.com/DevSecOps_2024_Prashanth_Reddy_Kora_data_security_cloud) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
