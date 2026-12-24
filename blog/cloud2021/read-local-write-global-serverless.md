# Global active-active serverless works best as read local, write global

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/read-local-write-global-serverless

In short: Jorge Fonseca (AWS) at Conf42 Cloud Native 2021 on a multi-region serverless reference architecture with CQRS, the saga pattern and async replication

Users in Europe calling a backend in Australia pay roughly 300 extra milliseconds on every dynamic request, and a CDN cannot cache that away. At Conf42 Cloud Native 2021, [Jorge Fonseca](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless), Senior Solutions Architect at AWS, built a multi-region active-active serverless architecture for one specific workload, layer by layer, and landed on a pattern that sidesteps most write conflicts.

He is upfront about the cost of the exercise. Jorge Fonseca said at Conf42 Cloud Native 2021: "building and successfully running a multiregion active active architecture is hard."

## Why go multi-region at all?

Latency first. "Amazon has reported a drop of 1% in sales for each additional 100 milliseconds in load time," he notes, and games, banking and interactive apps cannot absorb an extra 300 ms. Other legitimate reasons: disaster recovery, data residency, and tenant isolation for SaaS.

He also lists the anti-patterns. High availability inside one region is a job for availability zones, not regions. And edge services are often enough to fix latency without the complexity. The talk assumes you have weighed those and still chose multi-region.

The use case is concrete: an HTTP API over relational data, heavy on reads, light on writes, with writes that must be transactional across several microservices, third-party services and on-premises systems.

## The network layer

- **AWS Transit Gateway** in each region, peered into a full mesh over the AWS backbone at up to 100 Gbps, encrypted and off the public internet.
- **AWS Direct Connect** from data centers to the nearest region for production, with site-to-site and client VPN as the internet-based alternatives.
- **Amazon CloudFront** in front of the APIs to accelerate dynamic calls and websockets, plus **Amazon Route 53** latency, geolocation and geoproximity routing to send each user to the nearest region under the same URL.

## Sync or async replication?

Synchronous replication keeps regions consistent but makes them depend on each other: one region fails, they all fail. Asynchronous replication survives regional outages but invites write conflicts. He picks async and then designs the conflicts out.

The data stores he weighs: DynamoDB global tables (he cites up to 10 trillion requests a day and peaks of 20 million requests per second, with single-digit millisecond replication), ruled out as the system of record because the use case is relational and transactional. Aurora Global Database, which can promote a secondary region in under a minute, giving an RTO of 1 minute and an RPO of 1 second. And S3 replication, with 99.99% of objects replicated within 15 minutes.

## CQRS and read local, write global

Command query responsibility segregation fits the read-heavy shape. Writes go to normalised relational models. A denormalised copy lands in DynamoDB in exactly the shape the API returns, so reads are cheap. He shows it with API Gateway and Lambda, an asynchronous variant with a queue plus websocket notifications when the write completes, and an AWS AppSync GraphQL version that gives real-time subscriptions straight from DynamoDB without code.

Across regions, reads are served locally from DynamoDB global tables, and mutations happen only in the primary region; secondaries forward their writes. "This pattern is called read local, write global," and it removes cross-region data conflicts at the cost of extra write latency from secondary regions, which barely matters for a read-heavy API.

## Transactions across microservices: the saga

For writes that span services, third parties and on-premises components, he uses the saga pattern on AWS Step Functions. His example is checkout: pre-authorise the card, then charge it, then update the customer record, each step with single responsibility while the orchestration and failure handling live in the state machine. Amazon EventBridge carries the asynchronous mutations.

## What happens when a region fails?

A secondary region fails: Route 53 health checks move its users elsewhere, they notice a bit more latency, and data resyncs automatically when the region returns. The primary region fails: the application drops to read-only. If the business can live with that for the expected outage, wait. If not, promote a secondary and run the disaster recovery procedure.

## Who should watch

Architects with a real reason to leave a single region. It is a dense, well-ordered reference architecture walkthrough, published on the AWS Architecture Center, with no live demo.

## Related Conf42 talks

- Eduardo Janicas on [static stability with availability zones](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability), the in-region half of the story, at the same event.
- Ana Van Straaten on [going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at Conf42 Cloud Native 2022.
- Christian Elsen and Lerna Ekmekcioglu on [reliable multi-region architectures](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch) at Conf42 SRE 2022.

[Watch Jorge Fonseca's talk](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless)

[Watch the talk on YouTube](https://youtu.be/f2NOsHOwkNo).

## Watch the talk

[Global Active-Active Serverless](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
