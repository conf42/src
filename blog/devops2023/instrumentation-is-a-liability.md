# The real bill for instrumentation is distraction, not Datadog

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/instrumentation-is-a-liability

In short: Prathamesh Sonpatki (Last9.io) at Conf42 DevOps 2023 on the hidden cost of instrumentation and why emitting less telemetry is the fix

Everyone knows telemetry costs money. Prathamesh Sonpatki, Community and Dev Evangelist at Last9, used his Conf42 DevOps 2023 talk to argue that the money is the visible part: the hidden cost of instrumentation is the engineering attention it eats, and the fix is to emit less, on purpose.

It is a short, opinionated talk, closer to a checklist you can take to a planning meeting than a tooling tour.

## Why instrument at all?

He starts with the case for it: you need to know the application runs as expected, you may owe customers proof against an SLA, and SREs need to sleep. Prathamesh Sonpatki said at Conf42 DevOps 2023: "Hope cannot be the strategy." Reliability starts with instrumentation because you can only improve what you measure.

Then the complication. Your application is not standalone, it is a burger: the bun is the cloud or VM, the patty is your code, the mayo is RDS and the other data stores, the ketchup is third-party services. Often you run several burgers that talk to each other. Monitoring only the patty misses requests dropped at the load balancer or database IOPS stuck below threshold, which is how you end up with full stack observability, on infrastructure that scales up and disappears on its own schedule.

## Six pillars, and nobody uses them all

Beyond logs, metrics and traces, he adds the three extra pillars from Yuri Shkuro's six pillars of observability: profiling, external events and exceptions. Logs are easy to adopt but inconsistent across services. Metrics give the aggregate view and benefit from standards like OpenTelemetry and OpenMetrics. Traces follow a workflow, say a payment from authentication to the notification job, but left unchecked they behave like debug logs in production. Continuous profiling has an overhead you pay all year for the two or three times you use it. External events (deployments, config changes, a cloud instance being reprovisioned) are rare and need precise capture. Exceptions go to tools like Sentry and Rollbar.

His informal survey: most teams use three or four of the six at a time, never all of them.

## C.O.S.T., and the cost hiding behind it

The apparent costs get an acronym: Cardinality and churn, Operations, Scale, Tuning and toil. The cardinality number is the one to remember: a three-node Kubernetes cluster with Prometheus ships around 40k active series by default, before a single custom metric. The instrumentation stack is one more system to run, and it has to scale with the app, because being blind on New Year's Day or during an India against Pakistan World Cup final is a business problem, not just an engineering one.

The hidden cost is distraction. He lists the messages every team has received: cut the Datadog bill before next month, treat the log pile-up as a P0 or the vendor charges double, ignore the release because Prometheus is missing metrics and we are blind. Teams may emit huge volumes and use 10% to 20% of it, but they pay for all of it. Then comes fatigue: duplicate alarms, logs that contradict each other mid-incident, dashboards nobody reads.

## What does less look like?

His model is the Apple Watch: it shows vitals such as heart rate and sleep, and you go for the X-ray or the ECG only when a vital is off. Focus on the smallest set of data that gives early warnings, then dig deeper when needed.

The plan of action: plan what to measure and why, emit only what you need, observe and track usage, prune unused metrics aggressively, store less for less time, and spend where the value is. Then make it organisational: access policies (full detail for a window, aggregates after), data storage policies such as one-day log retention, and shared standards. Prathamesh Sonpatki said at Conf42 DevOps 2023 that "instrumentation is not just instrumenting, it is actually a liability that we have to worry about as builders of software."

## Who should watch

SREs and platform engineers facing an observability bill or a cardinality problem, and engineering managers who need language for why telemetry work keeps landing on the roadmap.

## Related Conf42 talks

- Prathamesh Sonpatki's own [handbook to OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics) at Conf42 DevOps 2024.
- Nocnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) at the same event.
- Nicolas Takashi on [observability strategies that do not overload engineering teams](https://www.conf42.com/Platform_Engineering_2023_Nicolas_Takashi_observability_strategies_to_not_overload_engineering_teams).

[Watch Prathamesh Sonpatki's talk](https://www.conf42.com/DevOps_2023_Prathamesh_Sonpatki_cost_instrumentation)

[Watch the talk on YouTube](https://youtu.be/bgF9cO750_A).

## Watch the talk

[The Hidden Cost of Instrumentation](https://www.conf42.com/DevOps_2023_Prathamesh_Sonpatki_cost_instrumentation) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
