# Observability in distributed systems, and the four traps to skip

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/observability-pillars-pitfalls-paypal

In short: Hardik Patel of PayPal at Conf42 SRE 2025 on metrics, logs and traces, the signals that matter, and pitfalls from alert fatigue to vanity metrics.

Distributed systems hide their bugs at production scale, which is exactly where your test environment isn't. At Conf42 Site Reliability Engineering (SRE) 2025, Hardik Patel, Manager of Software Development at PayPal, gave a compact introduction to observability for large distributed systems: the three pillars, the metrics worth tracking, a roadmap for rolling it out, and the pitfalls that turn observability into noise and cost.

It is a concise, well-organised overview from someone with roughly 20 years across Yahoo, Symantec, Groupon and PayPal. Good for setting shared vocabulary on a team; light on implementation detail.

## Why monitoring alone runs out

Patel lists three reasons traditional monitoring falls short. Distributed systems present one system view over tens or hundreds of interconnected services. They change constantly with continuous deployment, so yesterday's baseline is stale. And some issues only surface at scale, which test systems usually cannot mimic. If you cannot reproduce the bug, you have to be able to see it where it happens.

## Three pillars, four signals

The pillars are standard and explained crisply. Metrics are numeric data points at regular intervals, good for trends and catching bottlenecks early. Logs are timestamped records of discrete events, good for context and forensics. Traces follow one request end to end across services, good for latency and dependency problems.

The four metrics he says matter most:

- **Latency** across service boundaries, tracked at P95 and P99.
- **Error rates,** with thresholds that depend on business impact: tighter for mission-critical services, looser elsewhere.
- **Resource utilisation** (compute, memory, network IO, storage), watched to prevent exhaustion before it happens.
- **User experience** metrics, to connect backend performance to what users actually feel.

His tracing example walks a request from a frontend interaction with a correlation ID, through context propagation into downstream microservices, to a database span that flags a 200 ms query exceeding its threshold. Simple, but a good picture to show anyone who has never opened a trace view.

## A roadmap in four steps

The implementation path is short: define key metrics tied to business outcomes, instrument code with standard conventions, centralise collection so signals from different services can be correlated, then build dashboards and alert rules and keep pruning noise and false positives. Above it sits an alerting pyramid that starts from capacity trends at the bottom, moves through early-warning thresholds and critical infrastructure health, and ends with alerts on business metrics that affect customers.

## The four pitfalls

This is the slide to screenshot:

1. **Alert fatigue.** Too many alerts, and the critical ones get ignored. Keep alerts actionable, with a clear corrective action.
2. **Cost overruns.** Collecting and storing everything is expensive, in storage and in code that computes metrics next to business logic. Sample high-volume telemetry.
3. **Tool overload.** Too many disparate tools are hard to adopt; consolidate where possible.
4. **Vanity metrics.** Tracking everything because everything feels important. Track what ties to business outcomes.

The business-impact numbers on root-cause time, MTTR and uptime are given as general expectations rather than PayPal measurements, so read them as the case for investing, not as a benchmark. His closing point is cultural and right: train teams to actually use the signals, or the dashboards just decorate the wall.

## Who should watch

Engineers and managers starting an observability programme, or teams that have metrics and logs but no tracing yet. Experienced observability folks will find it familiar; the pitfalls list still makes a tidy review checklist.

## Related Conf42 talks

- [Observability 2.0: much more than just logs, metrics and traces](https://www.conf42.com/Observability_2025_Neel_Shah_logs_metrics_traces) by Neel Shah argues for moving past the three-pillar model.
- [Practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) by Nicolas Frankel turns the tracing slide into running code.
- [Observability Maturity Model for AWS](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model) by Indika Wimalasuriya gives a way to measure where you are on Patel's roadmap.

[Watch Hardik Patel's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Hardik_Patel_optimizing_system_performance)

[Watch the talk on YouTube](https://youtu.be/JDNbTUYLt0M).

## Watch the talk

[Optimizing System Performance: The Power of Observability in Distributed Environments](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Hardik_Patel_optimizing_system_performance) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
