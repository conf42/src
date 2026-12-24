# One Slack-like messenger, three ways to spread its data across the globe

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/geo-distributed-messenger-three-data-modes

In short: Denis Magda (Yugabyte) at Conf42 Cloud Native 2022 on designing geo-distributed apps for latency, resilience and GDPR with three multi-region data modes

Pick the wrong region pair and every request pays for it: on Google Cloud, Oregon to Mumbai is about 220 ms round trip, Oregon to Tokyo about 90. At Conf42 Cloud Native 2022, Denis Magda, Director of Developer Relations at Yugabyte, designed a Slack-like corporate messenger that serves users worldwide, survives region outages and keeps European data in Europe. The useful part: each microservice gets the multi-region data mode that matches its needs, not one mode for everything.

The talk is language-agnostic architecture; the data layer is the speaker's own YugabyteDB.

## What do regions and zones actually cost you?

He grounds everything in Google Cloud numbers. From Oregon, a round trip to North Virginia takes about 60 ms, to Tokyo about 90 ms, and to Mumbai about 220 ms, with London in between, because inter-region links are not equal. Inside a region, zones are separate physical locations with round trips under 5 ms, so three zones let you survive a zone outage cheaply. Local zones and edge nodes in big metros such as Seattle, Atlanta, London and New York exist for single-digit-millisecond latency, mostly gaming and streaming.

## Why not just ship it in one zone?

The default deployment, one region and one zone, fails three ways. The zone goes down and so does the app. Six months in, the startup expands to Europe and has to meet GDPR with an architecture that cannot. A year and a half in, users in Japan, Singapore or India get a slow app because every request crosses an ocean. Multi-zone fixes the first; multi-region fixes all three at the price of higher latency on average.

## Match the data mode to the microservice

The messenger has four services: messaging and profile (mission-critical), plus reminders and status (utilities). YugabyteDB, a distributed SQL database that reuses PostgreSQL's query layer on top of its own sharded storage, offers three multi-region layouts, and each service gets one.

- **Geo-partitioned single cluster, for messaging and profile.** One cluster spans continents, with groups of nodes pinned to geographies. Tables are partitioned on a country column, so rows for UK, France, Italy or Germany live on European nodes. Writes stay transactional, Europeans read and write locally, and GDPR residency comes from the schema. Denis Magda said at Conf42 Cloud Native 2022: "We cannot afford losing any message."
- **Primary cluster with read replicas, for reminders.** Writes go to the primary in North America; a user in South Korea creating a reminder has the write forwarded there. Reads hit local replicas. A worker next to each replica wakes every minute, bulk-reads the reminders that just expired, and notifies those users, so bulk reads never cross the ocean.
- **Standalone clusters with async replication, for status.** Statuses change rarely, everyone reads them often, and nobody minds if a colleague's "in a meeting" shows up five or ten seconds late in another region. Each region gets its own cluster, with uni- or bidirectional asynchronous replication.

## Then the boring, essential layers

Every microservice runs an instance in North America, Europe and Asia, co-located in the same region as the database nodes it talks to, to keep that under-5 ms hop. How you run them (App Engine, an AWS or Azure equivalent, or Kubernetes, which he expects most will choose) and how they talk (message brokers, gRPC, sidecars) is left to you.

In front sits a global cloud load balancer with a single anycast IP. A European user's request goes to the European service instance, which reads from European nodes. If that region fails, the balancer redirects traffic to the next-nearest location.

His closing argument is to design for this before you need it. Denis Magda said at Conf42 Cloud Native 2022: "then you will become the victim of your own success." An app that starts in one region across three zones but can stretch to Europe next month is in a far better place than one that needs a redesign. For further reading he recommends Architecting for Scale and Designing Data-Intensive Applications, and there is a Gitpod sandbox for trying the deployment modes.

## Who should watch

Architects of apps that will outgrow one region, and anyone who needs GDPR residency without running a separate product per continent. It is a design talk using YugabyteDB as the example; the patterns apply to any distributed SQL database.

## Related Conf42 talks

- Ana Van Straaten on [going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at the same event.
- Christian Elsen and Lerna Ekmekcioglu on [reliable multi-region architecture](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch) at Conf42 SRE 2022.
- Alexey Ozeritskiy on [distributed SQL database optimization](https://www.conf42.com/DevOps_2024_Alexey_Ozeritskiy_distributed_sql_database_optimization) at Conf42 DevOps 2024.

[Watch Denis Magda's talk](https://www.conf42.com/Cloud_Native_2022_Denis_Magda_geodistributed_apps_global_cloud_infra_speed_compliance)

[Watch the talk on YouTube](https://youtu.be/nz4fF6Pviz4).

## Watch the talk

[How Geo-Distributed Apps Use Global Cloud Infra for Speed and Compliance](https://www.conf42.com/Cloud_Native_2022_Denis_Magda_geodistributed_apps_global_cloud_infra_speed_compliance) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
