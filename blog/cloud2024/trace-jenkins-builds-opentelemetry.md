# Your Jenkins pipeline is a distributed system, so trace it

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/trace-jenkins-builds-opentelemetry

In short: Siddhartha Khare (New Relic) at Conf42 Cloud Native 2024 on tracing Jenkins builds with the OpenTelemetry plugin, stage by stage

A failed build usually means scrolling through console output until something red appears. Siddhartha Khare, Technical Account Manager at New Relic, showed a shorter route at Conf42 Cloud Native 2024: install the Jenkins OpenTelemetry plugin, point it at an OTLP endpoint, and every pipeline run becomes a trace, with each stage as a span you can time, compare and click into.

It is a short talk: a quick recap of OpenTelemetry and CI/CD, the case for watching the pipeline itself, and a demo on New Relic as the backend. Any OTLP-compatible backend would take the same data.

## Why watch the pipeline and not just the app?

His argument is that the CI/CD pipeline is mission-critical infrastructure, and nobody runs mission-critical infrastructure blind. With observability on the pipeline you catch problems before they escalate, spot anomalies, performance regressions and misconfigurations, and get the data to make decisions about resource allocation or tool consolidation.

The benefits he lists are the classic ones applied to the build system: fault isolation (limit the blast radius of a failure), faster MTTR on broken builds, faster release rates, and more transparency and accountability across teams that would otherwise work in silos.

## How much setup does it take?

Very little, which is the point of the demo. His Jenkins job is a typical one: clean the workspace, check out the code, build a Docker image, push it to Docker Hub, delete local images, update a Kubernetes deployment file and deploy. To instrument it:

1. In Manage Jenkins, install the OpenTelemetry plugin.
2. In the system configuration, set the OpenTelemetry endpoint to your backend. His was New Relic's OTLP endpoint on port 4317.
3. Authenticate with a header carrying the ingest license key, then save.

Jenkins then shows up as a service in New Relic's APM view with response time, throughput and error rate, plus a service map of what it talks to. Each job appears as a transaction; in his demo one section took 93% of the time, which is the kind of thing you want to know before buying faster runners.

## What does a build look like as a trace?

Open a trace and the stages unfold as spans: the agent initialising, the checkout at 1.65 seconds, the Docker build at 3 seconds, the push. The anomaly detection flagged one span as 3.79 seconds slower than its average, without anyone writing an alert rule.

Then he filtered for errors. The red trace pointed at the first failure, a clone from the wrong repository, and the exception opened with its full stack trace. "These are the information which you will start getting once you instrument it right," Siddhartha Khare said at Conf42 Cloud Native 2024. Logs come along too, including which build changed and its Jenkins URL.

For the days you don't want to open traces, there are out-of-the-box dashboards: number of builds and failures, executed jobs, average job duration, the longest and most-failing steps, the most common errors and queue time.

## Who should watch?

Teams running Jenkins who already have an OpenTelemetry backend and have never pointed their build server at it. It is a vendor demo and an introduction, not an advanced session: no custom spans, no sampling discussion, no cost talk. As a ten-minute proof that pipeline tracing is a plugin and a header away, it does the job.

## Related Conf42 talks

- Siddhartha Khare's earlier [OpenTelemetry path to observability](https://www.conf42.com/DevSecOps_2023_Siddhartha_Khare_opentelemetry_path_observability) at Conf42 DevSecOps 2023.
- Nicolas Frankel on [tracing with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing).
- Bruno Ferreira on [the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector).

[Watch Siddhartha Khare's talk](https://www.conf42.com/Cloud_Native_2024_Siddhartha_Khare_tracing_triumph_o11y)

[Watch the talk on YouTube](https://youtu.be/4SZfN52ymmE).

## Watch the talk

[Tracing Triumph: O11Y in CI/CD](https://www.conf42.com/Cloud_Native_2024_Siddhartha_Khare_tracing_triumph_o11y) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
