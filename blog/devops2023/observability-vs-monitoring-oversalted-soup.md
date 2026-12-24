# Monitoring tells you the soup is salty, observability says who did it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/observability-vs-monitoring-oversalted-soup

In short: Sarah Morgan (TelemetryHub by Scout APM) at Conf42 DevOps 2023 on how observability differs from performance monitoring, and where OpenTelemetry fits

Cooking at home, you know exactly who put the salt in. In a restaurant kitchen, with an order passing through half a dozen stations, a too-salty soup is a mystery. At Conf42 DevOps 2023, Sarah Morgan, Senior Product Manager at TelemetryHub by Scout APM, uses that analogy to separate performance monitoring from observability: monitoring answers the questions you knew to ask, observability lets you answer the ones you did not, and buying a tool gets you neither by itself.

It is an introductory talk from a vendor that builds on OpenTelemetry, and she is clear that OpenTelemetry is not the only route.

## Why did monitoring stop being enough?

Morgan starts with why anyone should care: her figures put debugging at around 25% of a developer's time and downtime at roughly $5,600 per minute, and nobody takes a job hoping to be woken at night. Performance monitoring was born in the data center, for monoliths you could run locally and step through with a debugger. It answered three questions well: what is the current state, what do the trends say, and when should I be alerted. She still remembers the exact pager model she carried.

Distributed systems broke that model. They bring scalability, faster deploys and smaller pieces that new hires can learn quickly, but understanding a request from start to finish gets hard. Ephemeral resources make it worse: "So you can't set a monitor for something that you can't see." And a container that shuts down to save money should not page anyone.

## Is observability just monitoring with a new name?

Partly, and she is relaxed about it. Monitoring is one aspect of observability. The term itself comes from R. E. Kalman's 1960 work on the general theory of control systems: how well a system's internal states can be inferred from its external outputs. Her rules of thumb are that observability is never done, it is not all or nothing, it is a spectrum from opaque to transparent, and "the outcomes are more important than the labels," Morgan said at Conf42 DevOps 2023.

The real difference is the unknowns. Monitoring answers a known question, like average response time. Observability, with high-cardinality data, lets you ask why only one customer is having a problem. Logging everything is not the answer either; that builds a haystack that leaves you data rich and information poor.

## What do you need to know at 3am?

Her nightmare scenario is a page where the runbook just says restart the service. To actually fix things you need to know who is impacted (a canary in production can wait, your biggest customer onboarding new users cannot), whether you have what you need to resolve it, where the problem is, when it started, and how you got there. She also tells the story of Bob, the one engineer who understood a legacy part of the platform. If Bob leaves, nobody can see inside it.

## Metrics, traces and logs

- **Metrics** are aggregate, low-cardinality data: cheap to store, good for alerting and autoscaling, bad for diagnosis because the connective detail is gone.
- **Distributed traces** follow a request across services, made of spans, held together by propagated trace and span IDs. Her checkout example hops through customer IDs, SKU lookups and inventory checks.
- **Logs** hold the high-cardinality detail (user ID, organisation ID) and become much more useful once they carry trace IDs.

"Just because you have purchased an observability platform or tool doesn't mean that your system is observable," she says. Pick tools for your size: no need to buy a Ferrari when a Smart car will do.

## Where does OpenTelemetry come in?

She calls it the second most active CNCF project after Kubernetes, backed by more than 130 companies, with a shared definition of signals, a shared protocol, per-language SDKs and auto-instrumentation. Getting a Python app instrumented takes a few lines. The collector receives, processes and exports data, and can send it to several back ends at once. The main payoff is vendor neutrality: if you outgrow a back end, you point the data elsewhere instead of ripping out proprietary agents.

## Who should watch

Engineers and managers who hear observability and monitoring used interchangeably and want a clear mental model, and teams weighing OpenTelemetry before choosing a vendor. Practitioners already running tracing will know most of it.

## Related Conf42 talks

- Nocnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) at Conf42 DevOps 2023.
- Sameer Paradkar on [the rise of observability platforms](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring) at Conf42 Observability 2023.
- Bruno Ferreira on [budget-friendly observability with the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.

[Watch Sarah Morgan's talk](https://www.conf42.com/DevOps_2023_Sarah_Morgan_observability_vs_performance_monitoring)

[Watch the talk on YouTube](https://youtu.be/BG81dl4WGFA).

## Watch the talk

[Observability vs. Performance Monitoring: What's the difference and why should I care?](https://www.conf42.com/DevOps_2023_Sarah_Morgan_observability_vs_performance_monitoring) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
