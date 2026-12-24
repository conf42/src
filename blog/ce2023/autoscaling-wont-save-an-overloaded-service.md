# Autoscaling won't save an overloaded service, but load shedding can

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/autoscaling-wont-save-an-overloaded-service

In short: Tanveer Gill (FluxNinja) at Conf42 Chaos Engineering 2023 on graceful degradation with adaptive concurrency limits and prioritized load shedding

Once median latency reaches the timeout, half your requests fail, and a little more traffic takes availability to zero. Tanveer Gill, co-founder and CTO of FluxNinja, used his Conf42 Chaos Engineering 2023 talk to build that result from Little's Law, explain why autoscaling alone cannot fix it, and show how adaptive concurrency limits and prioritized load shedding keep a service useful while it is overloaded.

The last third demos Aperture, the open-source project from his own company. The first two thirds are vendor-neutral load management theory and worth the time on their own.

## What actually happens when a service is overloaded?

Every service has a concurrency limit: thread contention, context switching, garbage collection and I/O contention cap how many requests it can process in parallel. Little's Law, L = λW, ties it together: requests in flight equal average throughput times average response time. If L is capped by resources and W is set by the workload, maximum throughput λ follows. Anything beyond it queues.

So there is an inflection point. Below the concurrency limit, latency is flat. Above it, every extra request adds queueing delay. Gill's chart plots throughput against median latency and availability (requests served within the timeout), and the curve is brutal: when median latency equals the timeout, availability is 50%, and it falls to zero quickly after.

In microservices this spreads. A failing service A drags down service B that depends on it, and failure also spreads laterally: lose a few instances of A and the rest take their load, overload, and fall over in turn.

## Why isn't autoscaling enough?

Gill likes autoscaling for persistent demand changes and cloud costs, but lists three limits:

- It is slow to respond, especially for services that take a while to become available.
- It is capped by resource quotas, often shared across many microservices.
- It can amplify load on dependencies, moving the overload downstream.

The third is illustrated by the Pokémon GO migration to Google Cloud Load Balancer, the case study from the Google SRE Workbook. Scaling the load balancing layer let more traffic through to backends that could not take it, which prolonged the outage. "Auto scaling is not a complete solution on its own, but rather a piece in the larger load management puzzle," Gill said at Conf42 Chaos Engineering 2023.

## Why not just set a concurrency limit?

Cap in-flight requests and shed the rest, and availability for admitted requests stays at 100% even when incoming throughput is far above capacity. The catch is the number. Too low and you reject requests you could have served; too high and the service slows to a crawl. And in a system with constant deployments, autoscaling, new dependencies and changing machine types, any static value goes stale. Hence the need for limits that adapt - which also protect against performance regressions, not just traffic spikes.

## How does Aperture adapt the limit?

An Aperture agent runs next to the service; on each request the service asks it whether to admit or drop. Policies are declarative and drawn as a circuit graph. The one shown queries the service's response time from Prometheus with PromQL, smooths it with an exponential moving average, compares the current value with the long-term trend to detect overload, and feeds an AIMD concurrency controller inspired by TCP congestion control: ramp the limit up gradually, back off multiplicatively when latency deteriorates. It integrates with language frameworks or slots into an Envoy service mesh without code changes.

The demo service handles only 10 concurrent users. A k6 load generator alternates 5 users for two minutes with 30 users for one minute. Without the policy, latency balloons during each burst; with it, Aperture starts dropping requests as response times turn and latency stays in a reasonable range.

## Who gets dropped first?

That is the question that makes this graceful degradation and not just rejection. Borrowing from weighted fair queuing in packet scheduling, Aperture lets you rank workloads: checkout above recommendations, subscribed users above guests. In the demo, with equal numbers of guests and subscribers and subscribers given four times the priority, subscribers got roughly four times the acceptance rate during overload.

## Who should watch

SREs and backend engineers whose overload plan is to add replicas, and anyone who wants a crisp explanation of why latency falls off a cliff. Watch the first half even if you never touch Aperture; watch the second if you want adaptive limits without writing your own controller.

## Related Conf42 talks

- Bryan Barkley and Vivek Deshpande on [Hodor and handling overload at LinkedIn](https://www.conf42.com/Site_Reliability_Engineering_2022_Bryan_Barkley_Vivek_Deshpande_hodor_overload_linkedin) at Conf42 SRE 2022.
- Rehana Sultana Khan on [rate limiting](https://www.conf42.com/JavaScript_2025_Rehana_Sultana_Khan_rate_limiting_cost) at Conf42 JavaScript 2025.
- Pablo Chacin on [chaos testing with k6](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at the same event, the load generator in this demo.

[Watch Tanveer Gill's talk](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong)

[Watch the talk on YouTube](https://youtu.be/nm62d2gYqNk).

## Watch the talk

[Graceful Degradation: Keeping The Lights On When Everything Goes Wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
