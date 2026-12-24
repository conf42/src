# When DynamoDB fails at 2:32am, the answer is upstream

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/dynamodb-fails-trace-it-upstream

In short: Erez Berkner (Lumigo) at Conf42 Cloud Native 2022 on tracing managed services end to end so you know which users a failure hurts

PagerDuty fires at 2:32 in the morning and DynamoDB is throttling. Do you wake the team or go back to sleep? At Conf42 Cloud Native 2022, Erez Berkner, CEO and co-founder of Lumigo, argued that you can only answer that if your tracing reaches past the failing service to the customer-facing API that started the request, and he laid out three ways to get there.

The talk is broader than its title. DynamoDB is the example, but the real subject is everything you consume as a service: queues, storage, Snowflake, Stripe, Twilio. You can't install an agent there, you don't own the server and you didn't write the API. Berkner lumps all of it under serverless in the wide sense, and the problem is the same everywhere: the thing that broke is a black box, and the thing you care about (who got hurt) is several hops away.

## What should you be able to see when a managed service breaks?

Berkner's target is what he calls a virtual stack trace. In a monolith you could read the call stack and see which function called which. In a distributed system he wants the same view across services: the inputs, outputs, environment variables, logs and exception for every hop along the failing request. Distributed tracing gets you the path; the virtual stack trace adds the payloads at each step.

With that, the 2:32am question becomes answerable. Trace upstream from the DynamoDB error, find that it sits behind a business-critical, customer-facing API, and you know it can't wait until morning.

## Three ways to build it, with honest trade-offs

**Cloud-native tools.** CloudWatch and friends, plus your own logging of requests, payloads and exceptions around each Lambda and managed call. It's in the same cloud, supported by AWS and fine for dev and early production. It breaks at scale because the only thing joining your logs is the clock. Berkner said at Conf42 Cloud Native 2022: "when you have millions or billions, you can no longer connect the dots via timestamps." AWS X-Ray helps, but in his view it doesn't follow requests well across services such as DynamoDB, S3 and EventBridge.

**Homebrew and open source.** Zipkin, Jaeger and, his recommended starting point, OpenTelemetry. You get a tailored system that isn't tied to one cloud, and OpenTelemetry is a standard many vendors support. The catch is that it's high-touch and doesn't solve managed services: you still have to carry a correlation ID through S3, EventBridge and Kinesis yourself. He points to Yan Cui's writing on passing correlation IDs through microservices as the reference for doing that properly.

**Third-party SaaS tools built for cloud-native.** Low-touch, opinionated, with preconfigured alerts and more than tracing (cost, latency breakdowns). The costs are another platform in your stack, data leaving your account (check their GDPR and ISO 27001 posture), and features you may not need yet.

## The demo: from an empty field to its source

Here the talk turns into a Lumigo walkthrough, and it's his own product, so weigh it accordingly. The dashboard is about cloud-native signals rather than CPU and I/O: failed invocations, cold starts, timeouts, runaway cost, the slowest services among dozens. He opens a live error in a Lambda that posts to social media, has Lumigo rebuild the whole transaction, then clicks through it hop by hop.

The Lambda failed because a run ID was an empty string. The Lambda's input event shows it arrived empty, the EventBridge message that triggered it was already empty, and so on upstream, past a DynamoDB write that failed with a key schema mismatch and then succeeded on retry, out to an SMS sent through Twilio. It's a good illustration of the point: the service that throws is rarely the service that's wrong.

## What to take home

Berkner closed with three points. Expect more than a log aggregator; Berkner said at Conf42 Cloud Native 2022: "Don't settle for what you used to have with having logs out there in a log aggregator and that's it." Build observability in during dev and pre-prod rather than after the first outage. And ask the community, because plenty of teams have already solved what you're facing.

## Who should watch

Teams running Lambda, Step Functions-style event flows or anything heavy on managed services who still debug by grepping CloudWatch log groups. The three-option comparison is useful whatever you pick; the second half is a vendor demo, and he says so.

## Related Conf42 talks

- Aviad Mor on [observability for serverless, asynchronous and managed services](https://www.conf42.com/Cloud_Native_2021_Aviad_Mor_observability_serverless_asynchronous_managed_services) at Conf42 Cloud Native 2021.
- Yosef Arbiv on [OpenTelemetry at Epsagon](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon), from the same event.
- Yan Cui on [patterns for efficient serverless](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless) at Conf42 Cloud Native 2024.

[Watch Erez Berkner's talk](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide)

[Watch the talk on YouTube](https://youtu.be/3FnXPE3cSsI).

## Watch the talk

[What happens when DynamoDB explodes? A practical guide for developers](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
