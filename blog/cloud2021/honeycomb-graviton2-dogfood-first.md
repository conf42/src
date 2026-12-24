# How Honeycomb moved to Graviton2 by testing on its dogfood first

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/honeycomb-graviton2-dogfood-first

In short: Shelby Spees (Honeycomb.io) at Conf42 Cloud Native 2021 on how SLOs and a dogfood environment made Honeycomb's Graviton2 migration safe and 40% cheaper

Honeycomb cut the AWS bill for its highest-volume service by 40% by moving it to ARM, and the interesting part is how they knew the move was safe. At Conf42 Cloud Native 2021, [Shelby Spees](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service), Developer Advocate at Honeycomb.io, told the story of one of the early production adoptions of AWS Graviton2: the measurement first, then a gradual A/B rollout, then one change that went wrong.

Her first rule is not to do it because it is new and shiny. Have a measurable outcome.

## Why would a startup risk changing CPU architecture?

Because, as she put it, infrastructure is Honeycomb's second biggest expense after people, and it scales with traffic. Landing large customers means more traffic, so cost per event matters. Shelby Spees said at Conf42 Cloud Native 2021: "Technical decisions are business decisions."

But only if reliability holds. Honeycomb already ran on service level objectives (the home page loads quickly with data, queries return fast, ingested data is stored fast and successfully) with error budgets and burn-rate alerts. A stable stretch of SLOs is what gave them room to experiment, and the same SLOs are how they judged the experiment.

## Dogfood, then kibble, then prod

The setup is the best idea in the talk. Honeycomb runs the same git hash in three environments. Production takes customers' telemetry. Dogfood takes production's telemetry, so Honeycombers query real production data the way customers do; it is not staging. Kibble observes dogfood. The services are dog-themed too: Shepherd for ingest, Retriever for the columnar store and query engine, Poodle for the web front end.

They started with Shepherd: the highest traffic, stateless, scales on CPU only, optimised for throughput then latency. Being a Go shop helped. The port was mostly setting arm64 as a compile target and adding a build step to the CircleCI config. Her teammate Liz started it as a side project and saw compelling results within a few idle afternoons.

## What did the A/B test show?

One Graviton2 instance in the dogfood Shepherd autoscaling group, then more via Terraform as confidence grew. At 20% they let it sit for a couple of weeks. The Graviton instances had lower latency and less tail latency, with median latency about 10% faster. CPU utilisation topped out around 60% on the old architecture and closer to 85% on Graviton, so they got more work per vCPU. After the cutover and some tuning, the cost graph was, in her words, her favourite graph so far.

Production Shepherd followed with a similar saving. For Retriever, the goal was speed, not savings: they spent a little more to get double the cores, and with each arm64 core handling 50% more load than the Intel equivalent, ended up with triple the performance. Since then traffic on Retriever has approached triple, with P99 latency holding steady.

## The snags

Spot capacity ran out: scaling up in production used every available Graviton2 spot instance of the type they needed. They paused, reached out to the Graviton2 team, and capacity was shifted within a few hours.

The bigger lesson was Kafka, which sits between Shepherd and Retriever. They tried Graviton2 for Kafka before even Confluent had, while also moving to Confluent tiered storage and AWS Nitro. Shelby Spees said at Conf42 Cloud Native 2021: "we ended up changing too many variables at once." They reverted it and published a blog post and a full incident report. At the time of the talk, four of the five biggest services were fully on Graviton2.

## Take care of the people running the migration

The closing section is about humans. Encourage people to escalate when they are tired, push them to take time off after off-hours incident work, and write the unspoken rules down. One that came out of these incidents: people handling incidents can expense meals for themselves and their families. "One of our values at honeycomb is that we hire adults, and adults have responsibilities outside of work." Isolate variables, keep feedback loops tight, and accept that some migrations, like Kafka, take longer than planned.

## Who should watch

Teams weighing an ARM migration, and anyone planning a big infrastructure change who wants a template for doing it safely. The dogfood-observes-prod setup alone is worth stealing.

## Related Conf42 talks

- Marco Coulter on [why you will spend more on cloud native](https://www.conf42.com/Cloud_Native_2021_Marco_Coulter_spend_more_on_cloud_native), at the same event.
- Michael Sickles on [telemetry in a polyglot environment](https://www.conf42.com/Cloud_Native_2021_Michael_Sickles_telemetry_polyglot_environment), also at Conf42 Cloud Native 2021.
- Tom Granot on [the on-call developer](https://www.conf42.com/Cloud_Native_2021_Tom_Granot_on_call_developer).

[Watch Shelby Spees's talk](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service)

[Watch the talk on YouTube](https://youtu.be/kq07tygRWAk).

## Watch the talk

[Graviton2: How Honeycomb Reduced Infra Spend by 40% on Its Highest-Volume Service](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
