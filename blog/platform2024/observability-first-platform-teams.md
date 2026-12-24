# Platform teams can't right-size what they can't see

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/observability-first-platform-teams

In short: Neel Shah (Middleware) at Conf42 Platform Engineering 2024 on why observability is the platform team's tool for scaling, cost, troubleshooting and developer experience

A platform nobody can see into is a platform you scale by guesswork and debug by rumour. At Conf42 Platform Engineering 2024, Neel Shah, Developer Advocate at Middleware, gives a short, introductory tour of why observability belongs at the centre of a platform team's work: correlated logs, metrics and traces are what let you scale ahead of demand, stop paying for idle resources, find root causes and give developers something better than a guess.

It is a 101 talk and a brisk one. If you already run OpenTelemetry in production, this is a refresher; if you're the person trying to convince a new platform team to invest in telemetry, it is a tidy list of arguments.

## What are the three signals for?

He frames the core objectives in the usual three parts. Log management collects application and service logs to understand behaviour and performance impact. Metrics give the graphable view of performance over time, which is how you catch problems before users do. Traces follow a request across services and show where the bottleneck actually lives, rather than where you assumed it was.

## Five things a platform gets out of it

The bulk of the talk walks through the benefits, each with a concrete scenario:

- **Resource allocation.** Correlate usage data with demand and you know when to scale up, when to scale down and when the peaks are, instead of reacting after the fact.
- **Cost.** If monitoring shows only 10-20% of a resource is used while you pay for all of it, you have found your downsizing target. His point is that over-provisioning is invisible without the metrics.
- **Troubleshooting.** Trace an issue back to its origin, whether that is a misconfiguration or code, and get real-time alerts to Slack, email or Teams so the outage window shrinks.
- **Developer experience.** Developers see how their changes behave in production, which means less time troubleshooting and more time shipping features.
- **Data-driven decisions.** His example is a Black Friday sale: if you monitored the last one, you know how far traffic and purchases rose compared to a normal day, and you can plan capacity for the next.

## Where does it go wrong?

He names three challenges. Data overload: collecting everything is not a strategy, and he argues for selective collection tied to business objectives, with rules, flags and alerts on the logs that actually matter, such as security events and performance-impacting errors. Integration complexity: multi-cloud estates scatter logs, traces and metrics across different tools. And skill gaps, especially around applying AI and ML to operations.

His answer to the second problem is consolidation. "We need a single platform where logs, traces, monitoring, everything could be possible," Neel Shah said at Conf42 Platform Engineering 2024. This is where his employer's product appears: he uses Middleware as the example of one platform connecting databases and cloud providers. It is a brief mention, not a demo.

## What's next for observability?

The closing section points at three trends: AI and ML for anomaly detection and troubleshooting, observability moving out to edge computing, and the steady growth of OpenTelemetry as the open standard that keeps instrumentation portable. The best-practice list is short and sensible: start with clear objectives, implement end-to-end tracing, automate, keep improving, and make observability a shared habit across the company rather than one team's dashboard.

## Who should watch

Engineers new to platform work, or managers building the case for telemetry spend. Practitioners looking for implementation detail, sampling strategies or OpenTelemetry Collector configuration will want one of the talks below instead; this one is about the why.

## Related Conf42 talks

- Henrik Rexed on [event-driven observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry).
- Sameer Paradkar on [going beyond monitoring](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring).
- Indika Wimalasuriya, at the same event, on [AWS observability as code with Datadog](https://www.conf42.com/Platform_Engineering_2024_Indika_Wimalasuriya_aws_observability_datadog).

[Watch Neel Shah's talk](https://www.conf42.com/Platform_Engineering_2024_Neel_Shah_observability_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/x3NJBn-W0To).

## Watch the talk

[Importance of Observability in Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Neel_Shah_observability_platform_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
