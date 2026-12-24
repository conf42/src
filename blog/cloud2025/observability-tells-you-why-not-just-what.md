# Observability answers why, monitoring only says something's wrong

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/observability-tells-you-why-not-just-what

In short: Software engineer Muhammad Ahmad Saeed at Conf42 Cloud Native 2025 on building logs, metrics and traces into cloud-native apps in five steps.

Monitoring tells you the CPU is high; observability tells you why. At Conf42 Cloud Native 2025, software engineer Muhammad Ahmad Saeed gave a clear introduction to building observability into cloud-native applications: the three pillars, a five-step rollout, the tools for each step, and a worked example of chasing a periodic slowdown to its real cause.

This is a first talk on the subject, and says so by starting from definitions. If your team is new to distributed systems or still arguing about whether dashboards count as observability, it is a good one to watch together.

## Ephemeral infrastructure eats your evidence

Muhammad's case for observability in cloud-native systems rests on three properties. They're distributed, so microservices talk over a network that adds latency and failure points. They're dynamic, with Kubernetes spinning resources up and down as demand changes. And they're ephemeral: by the time you start investigating, the instance that misbehaved may no longer exist. Without telemetry collected while it was alive, you're flying blind.

## The wrong suspect problem

His best example is about misdiagnosis. An endpoint's response time climbs. Without traces, the team concludes the endpoint is slow and starts optimising its code. In reality the database got slower at that moment, and the endpoint was just waiting. Without metrics and traces, he argues, performance work becomes a guessing game, and you end up fixing the innocent service.

The other costs of missing observability follow from that: longer mean time to resolution, and reliability that gets harder to reason about as the number of services grows.

## Five steps, in order

The rollout he proposes is sequential, and the order matters:

1. **Instrument** the code for metrics, logs and traces, using libraries built for your language.
2. **Centralize** collection and storage: Prometheus for metrics, Elasticsearch or Loki for logs, Jaeger or Zipkin for traces.
3. **Visualize and alert**, typically with Grafana.
4. **Contextualize** by connecting metrics, logs and traces so events correlate across the system.
5. **Automate** the pipeline so nobody has to assemble data by hand when something breaks.

For teams that don't want to wire it all together, he surveys platforms: Datadog, New Relic, and Honeycomb, which he singles out for high-cardinality, event-level analysis (one login, one API call, one query).

## Practices worth pinning to the wall

Instrument early and often, because retrofitting is painful once things scale. Pick metrics that matter to the business and filter out the rest. Structure your logs with a consistent format (timestamp, system name, application ID) and use the same format across services, since they all end up in one place. Correlate the three signals. Automate the pipeline so the data is already on the dashboard when you open it. And manage cost with retention policies and tiered storage, because logging millions of events an hour is not free.

## The case study: three pillars, one slow query

The closing scenario ties it together. An e-commerce application slows down periodically. Logs show rising error rates in one microservice, metrics show high CPU on a node, and traces pinpoint a slow database query. Fix the query, scale the service, and latency drops. Each pillar alone would have given a partial story; together they name the culprit.

## Who should watch

Developers and new SREs who want the vocabulary and a sensible order of operations. Experienced observability folks will find it familiar, but it's a handy talk to send to the team before you introduce tracing.

## Related Conf42 talks

- [Sarah Morgan on observability vs performance monitoring](https://www.conf42.com/DevOps_2023_Sarah_Morgan_observability_vs_performance_monitoring), the same distinction argued at more length.
- [Indika Wimalasuriya on an observability maturity model](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model), for working out where your team sits today.
- [Nicolas Frankel on OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing), a hands-on start on step one.

[Watch Muhammad Ahmad Saeed's talk](https://www.conf42.com/Cloud_Native_2025_Muhammad_Ahmad_Saeed_observability_application_visibility)

[Watch the talk on YouTube](https://youtu.be/wmsUJAW9uAk).

## Watch the talk

[Building Observability into Cloud-Native Applications](https://www.conf42.com/Cloud_Native_2025_Muhammad_Ahmad_Saeed_observability_application_visibility) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
