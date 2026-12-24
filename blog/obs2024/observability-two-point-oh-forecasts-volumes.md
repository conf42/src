# Observability 2.0 starts with one database and ends with a full-disk forecast

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/observability-two-point-oh-forecasts-volumes

In short: Swapnil Kulkarni (Kloudfuse) at Conf42 Observability 2024 on a unified, context-rich signal store that makes forecasts and dynamic alerts possible

Plenty of teams took their old monitoring setup, bolted on a few dashboards and declared themselves observable. At Conf42 Observability 2024, Swapnil Kulkarni, Customer Success Engineer at Kloudfuse, explains why that doesn't hold up, and what he calls observability 2.0: one store for every signal, enriched with context, so alerts and forecasts can reason about the data instead of comparing it with a fixed number.

This is a short, high-level talk, closer to a map of the territory than a tutorial. Its best moment is a concrete Kubernetes use case near the end.

## What is wrong with monitoring plus dashboards?

Swapnil starts from the textbook definition: observability is the ability to determine a system's internal state by examining its outputs. The usual pipeline collects metrics, events, logs and traces, aggregates them in a time-series store, then visualizes and alerts on thresholds.

He lists what strains that pipeline. Cloud-native components appear with a click and immediately start emitting metrics and logs nobody has modeled. Users expect end-to-end visibility of every request, not just errors. Downtime is expensive, and so is the observability platform itself if nobody knows how much data is being ingested. Security and compliance add their own questions; his example is a TLS certificate and who renews it before it expires. As he put it, "the observability stack needs to understand the increasing complexity of your systems."

## Why one database for every agent?

The heart of the proposal is a poly agent and a unified database. Data arrives from Datadog and New Relic agents, from Prometheus, from OpenTelemetry, each in its own format. Grafana can put many data sources side by side, but mixing them in one panel gets awkward because the shapes differ.

Normalize it all into one store and you can attach context to every signal: for a log line, the Kubernetes cluster, namespace and pod, or the host name, cloud and AWS region. Where the application doesn't send that context, the agent or platform enriches it. Then a question like which services are failing in one availability zone becomes a query.

He is firm on one constraint. Swapnil said at Conf42 Observability 2024 that "we should not go into the same space where we were while trying to solve the problem", meaning the new platform has to sit on open standards such as Prometheus and OpenTelemetry so the data can leave if you do.

## Dynamic thresholds, and a volume that never fills up

With correlated data, alerts can watch rates of change instead of static lines. His example: a utilization metric that climbs 20% within five minutes triggers an alert, whatever its absolute level.

The use case that makes the talk worth the time is predictive maintenance for stateful sets. Kubernetes volumes don't grow themselves, and the cloud provider won't resize them for you. Kloudfuse applied a forecasting algorithm to volume usage to predict when each volume will fill, three or five days ahead, so the volume gets resized before the application starts throwing errors. The same approach extends to capacity planning for nodes, replicas and hosts beyond what the autoscaler covers, plus automated incident routing to PagerDuty or Jira.

## It needs developers too

Swapnil closes on observability-driven development: new applications and infrastructure designed to emit the right signals with the right context, development and operations working on instrumentation together, and continuous improvement because nobody gets it right in the first pass.

## Who should watch

Engineers and managers new to the monitoring versus observability debate, or anyone who needs a framework for explaining it upward. Experienced practitioners will find little new beyond the volume-forecast example.

## Related Conf42 talks

- Adnan Rahic on [observability-driven development](https://www.conf42.com/Observability_2023_Adnan_Rahic_observabilitydriven_development) at Conf42 Observability 2023.
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability).
- Leonid Yankulin on [alerts you can actually act on](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix).

[Watch Swapnil Kulkarni's talk](https://www.conf42.com/Observability_2024_Swapnil_Kulkarni_observability_what_be)

[Watch the talk on YouTube](https://youtu.be/XQvSwJetf54).

## Watch the talk

[Observability, what it is & what it can be!](https://www.conf42.com/Observability_2024_Swapnil_Kulkarni_observability_what_be) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
