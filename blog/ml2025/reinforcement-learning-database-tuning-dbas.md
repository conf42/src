# A tiny slice of queries caused most of the database load

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/reinforcement-learning-database-tuning-dbas

In short: DBA Solomon Chigurupati shows at Conf42 Machine Learning 2025 how reinforcement learning and historical analysis can tune enterprise databases with DBAs in the loop.

On one e-commerce platform, just 0.03% of distinct queries generated over 70% of the database load at peak. At Conf42 Machine Learning 2025, Solomon Chigurupati, a senior Oracle database administrator who has spent years tuning databases for financial clients, uses that finding to sell a simple idea: let an AI framework find those queries and propose fixes before peak traffic does, and keep the DBA in charge of approving them.

The talk presents a framework and a case study, combining historical pattern analysis with reinforcement learning, rather than a specific product.

## Why reactive tuning keeps losing

Chigurupati starts with the mess every DBA knows: relational databases like Oracle and MySQL next to NoSQL stores like MongoDB and Cassandra, spread across AWS, Azure and Google Cloud, each with its own optimiser, indexing and storage. Traditional tuning is reactive. Someone notices slow queries, walks through execution plans, runs tests and tweaks settings after users have felt it.

His numbers on the cost: misconfigurations behind a large share of service disruptions, about a quarter of DBA time spent on tuning and most of that on trial and error, and 87% of configuration parameters never changed even though workloads swing with business cycles. Static configuration means you're either over-provisioned and paying for it, or under-provisioned and paging for it.

## A four-layer framework

The architecture has four layers. A data collection layer gathers telemetry: query execution statistics, resource usage and system logs. An analysis engine builds a historical knowledge base and spots recurring patterns. An optimisation engine generates recommendations such as index tuning, memory distribution and resource allocation. An implementation layer applies low-risk changes automatically and routes complex ones through human review. Abstraction layers keep it working across relational, NoSQL and cloud systems.

At the centre is a reinforcement learning model that keeps learning from outcomes, so recommendations improve as workloads shift. He cites research showing RL approaches cutting query latency sharply against traditional optimisers and handling join ordering for far more tables than classic optimisers manage.

## Humans keep the veto

The part that should reassure DBAs is the collaboration model. The AI processes huge volumes of metrics, automates index management and spots anomalies well before traditional alerts. Humans bring business context, risk assessment and long-term capacity planning. The loop runs: AI proposes, the DBA evaluates against business context, impact is measured against the prediction, approved changes ship with safeguards. He reports teams using this approach completing more strategic projects and spending far less time on routine maintenance.

## The e-commerce case

The case study is a platform whose query latency rose three to five times during peak shopping, with checkout responses over ten seconds. The framework ran alongside existing systems and analysed three months of history to find baselines and recurring bottlenecks, which is where the 0.03% finding came from. After six months, his abstract and talk report a 40% reduction in over-provisioning, a 28% drop in average query latency at peak and 17 potential bottlenecks headed off before customers noticed.

Next on his roadmap: cross-platform optimisation across heterogeneous databases, explainable recommendations so DBAs see why and not just what, a natural-language interface, and models specialised for OLTP, analytics and IoT workloads.

## Who should watch

DBAs who wonder whether AI tuning is a threat or a tool (it's pitched as a tool), and platform teams running mixed database estates. The case study is the most concrete part; the framework is a blueprint rather than open-source code.

## Related Conf42 talks

- Matan Nataf of Rapydo on why [managing databases in the cloud is broken](https://www.conf42.com/Cloud_Native_2025_Matan_Nataf_rapydo_databases_broken).
- Amarachi Iheanacho of SideroLabs on whether [a Kubernetes operator can replace a DBA](https://www.conf42.com/Database_DevOps_2026_Amarachi_Iheanacho_postgres_k8s_tuning).
- Sunil Yadav on [engineering high availability for Oracle Cloud database platforms](https://www.conf42.com/Platform_Engineering_2025_Sunil_Yadav_availability_oracle_database).

[Watch Solomon Chigurupati's talk](https://www.conf42.com/Machine_Learning_2025_Solomon_Chigurupati_analytics_database_performance)

[Watch the talk on YouTube](https://youtu.be/HwsF4gI5B3o).

## Watch the talk

[Leveraging AI-Powered Predictive Analytics to Optimize Enterprise Database Performance](https://www.conf42.com/Machine_Learning_2025_Solomon_Chigurupati_analytics_database_performance) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
