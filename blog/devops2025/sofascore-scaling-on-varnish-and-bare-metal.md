# Sofascore scaled to 25 million users on Varnish and bare metal

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/sofascore-scaling-on-varnish-and-bare-metal

In short: Josip Stuhli, CTO of Sofascore, at Conf42 DevOps 2025 on scaling a live-score app with layered Varnish caching, Postgres, queues and a move off the cloud.

Before Sofascore had autoscaling, it had a CTO saving the El Clásico page as static HTML and editing it by hand every time someone scored. At Conf42 DevOps 2025, Josip Stuhli, CTO of the live-score app, told the story of scaling from that to more than 28 million monthly active users, 400 billion requests a month and a peak of 1.6 million requests per second, with infrastructure costing 0.6 percent of revenue.

This is one of the most practical scaling talks in the Conf42 archive: real numbers, real mistakes and a clear rule at the end of each chapter.

## Know when your users show up

The early lesson came from a cache stampede. With a full-page memcache, a missing key sent every concurrent request to the database at once. Sofascore's first fix relied on knowing its users: a worker that pre-cached every match being played in the surrounding hours, because those are the pages people open. Traffic could quadruple in the 15 minutes before a big game, so the system had to be ready before the whistle.

The static HTML trick bought time on two servers. Moving to AWS in 2013 bought elasticity. Then they found Varnish.

## Varnish is the one thing to remember

Josip says it outright: if you remember one thing from the talk, it's Varnish, a reverse HTTP caching proxy written in C that respects cache-control headers. Crucially, it does request coalescing: on a cache miss, only one request goes to the origin and the rest wait for its response, which solves the stampede.

The caching layer evolved. Baked into each autoscaled instance, the cache got worse as they scaled, because every machine missed separately. So they split caching from the backend, then sharded it: a first Varnish layer with plenty of CPU and bandwidth, using consistent hashing to route each URL to one machine in a second layer. The hit rate is high enough that the backend can go down for half an hour of database work and nobody notices.

Invalidation is handled by an internal PHP library (open sourced) that maps endpoints to the entities they depend on, so a change purges only the right URLs. He's also a fan of stale-while-revalidate and stale-if-error, which together give you an always-on site.

## Pick the right tool, then change it

Sofascore moved from MySQL to MongoDB (because, in his words, web scale) and regretted it: replication issues, data type errors, collection-level locking, and no foreign keys for a product built on connecting data. They migrated to Postgres live, by timestamping every collection and replicating changes in iterations until the two were in sync. Elsewhere, slow work goes on a Beanstalkd queue with workers scaled independently. Microservices, Josip suggests, you probably don't need without a big team or a complex app.

## Why they left the cloud

The cloud bill eventually had more traffic than compute in it. Moving only the Varnish layer to rented bare metal, where bandwidth is included, cut bandwidth costs tenfold. Their back-of-the-envelope maths said they could over-provision everything twice and still pay a fifth, so they moved the rest. Good caching flattened their peaks: the cache layer sees 20x spikes, the backends about 2x. A team of five now runs infrastructure part-time alongside backend work.

Off the cloud they rebuilt cloud-like capabilities: Kubernetes across multiple data centres after the OVH fire, Longhorn for replicated volumes, NATS for pub/sub at over 800,000 peak connections, and ClickHouse with Apache Superset for 2 petabytes of analytics compressed into 50 terabytes. Geo-distributed caches dropped Australian latency from half a second to 80 milliseconds. Push notifications once looked enough like a DDoS that Cloudflare's protection blocked real users until they visited Cloudflare's engineers.

Josip still says cloud should be the default. Keep your options open if the bill is high.

## Who should watch

Anyone running read-heavy traffic with sharp peaks, and teams looking at a cloud bill that grows faster than their user base.

## Related Conf42 talks

- Sylvain Combraque's [What's next in the HTTP caching world](https://www.conf42.com/Cloud_Native_2023_Sylvain_Combraque_http_caching_world) covers the headers Sofascore relies on.
- Shailin Saraiya's [Building Self-Healing Cache Infrastructure: How Platform Engineering Reduced Latency by 83% While Scaling to Millions](https://www.conf42.com/Platform_Engineering_2025_Shailin_Saraiya_cache_millions_latency) is another cache-first scaling story.
- Maksymilian Kalek's [Ultra-Budget AWS: Running Scalable Apps for Pennies](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency) argues the opposite route to a small bill.

[Watch Josip Stuhli's talk](https://www.conf42.com/DevOps_2025_Josip_Stuhli_scaling_users_performance)

[Watch the talk on YouTube](https://youtu.be/XrpCdRDMAWQ).

## Watch the talk

[Scaling: from 0 to 25 million users](https://www.conf42.com/DevOps_2025_Josip_Stuhli_scaling_users_performance) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
