# Data is the bottleneck now, and SpongeBob explains why

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/data-intensive-apps-spongebob-scale

In short: Joe Karlsson (SingleStore) at Conf42 Golang 2022 on reliability, scalability and maintainability when data, not CPU, is the constraint

Cloud made CPU cheap; data stayed stubborn. At Conf42 Golang 2022, Joe Karlsson, Senior Developer Advocate at SingleStore, gave a gentle introduction to data-intensive applications, built on the three pillars from Martin Kleppmann's *Designing Data-Intensive Applications*: reliability, scalability and maintainability. And yes, every pillar gets a SpongeBob SquarePants analogy.

Honest scope first: the abstract promised a build with Redpanda, SingleStore Pipelines, stored procedures and a Grafana dashboard. The recording is a conceptual talk instead, with no demo and no Go code, and a fair amount of SingleStore pitch along the way. Treat it as a primer on how to think, not a tutorial.

## What makes an application data-intensive?

Karlsson's working definition has five triggers: lots of data, data streaming in fast, low-latency queries that matter, complex queries across many sources, or heavy parallelism and concurrency. The one-line version:

"data intensive applications is where data is the main constraint or bottleneck," Joe Karlsson said at Conf42 Golang 2022.

His argument is that with Kubernetes and the cloud you can throw nodes at compute, but you cannot throw nodes at a data model that was wrong from day one. He opens with the volume problem: roughly 80 zettabytes of data created in 2022, heading for about 175 zettabytes by 2025.

## Reliability: humans are the flakiest component

Hardware fails, software fails more, and people fail most. He points to Netflix's Chaos Monkey as the case for designing systems that survive losing machines, including the database tier, and walks through SingleStore's approach of replicating data across leaf nodes so a dead node triggers re-election instead of downtime.

The bigger point is about people. "humans tend to be the least reliable component of any system," Joe Karlsson said at Conf42 Golang 2022. His remedies are unglamorous and correct: admin interfaces that make the wrong thing hard, automated tests, and full sandbox environments for trying things safely.

He also makes a sidebar that deserves its own talk: databases tend to get left out of the DevOps conversation, and leaving the most important part of the system to manual processes is how human error gets into your data.

## Scalability: the Twitter timeline problem

The best section is the classic Twitter example from Kleppmann's book. Version one: store tweets, join against a follows table at read time. With a few thousand tweets posted per second against roughly 300,000 timeline reads per second (his figures, which he admits are a few years old), the joins could not keep up.

Version two: fan-out on write. Each new tweet gets copied into every follower's timeline cache, like a letter photocopied into thousands of mailboxes. Reads become cheap; writes explode. A user with 30 million followers turns one tweet into 30 million writes.

Twitter's answer was both: fan-out for most accounts, read-time merge for the handful of celebrities. Karlsson's takeaway is that real systems end up hybrid, after you measure where the load actually lands. He also sketches the scale-up vs scale-out choice and argues for horizontal, node-based scaling.

## Maintainability: the bill comes after launch

Most software cost is maintenance, not the first build, so he splits maintainability into operability (routine tasks are easy), simplicity (fewer moving parts) and evolvability (you will need to change it, and data is sticky). His practical advice: plan for the load you expect in five years, assume real-time analytics will become a requirement even if it isn't one today, and resist the urge to overcomplicate things to look smart.

## Who should watch

Developers who have built a few CRUD apps and are about to meet their first real data volume. If you have already read Kleppmann's book, this is a quick, friendly refresher with cartoon breaks; the Go content is limited to the advice that Go is a good language to build a learning project in. His closing homework: build something real, like a stock ticker or a streaming Twitter analysis, on a free developer tier.

## Related Conf42 talks

- Lorna Mitchell on [going big with Apache Kafka in Go](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) at Conf42 Golang 2021.
- Dmitry Vinnik on [Ent, making data easy in Go](https://www.conf42.com/Golang_2021_Dmitry_Vinnik_ent_making_data_easy).
- Trista Pan on [building a distributed database on Kubernetes from your monolith](https://www.conf42.com/Golang_2023_Trista_Pan_distributed_database_kubernetes_leveraging_monolithic_database) at Conf42 Golang 2023.

[Watch Joe Karlsson's talk](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications)

[Watch the talk on YouTube](https://youtu.be/jllPMWL5rK8).

## Watch the talk

[A Gentle Introduction to Building Data-Intensive Applications in Go](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications) at Conf42 Golang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
