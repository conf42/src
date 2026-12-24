# Epsagon forked OpenTelemetry, regretted it, and became a distribution

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/epsagon-opentelemetry-forks-to-distribution

In short: Yosef Arbiv (Cisco) at Conf42 Cloud Native 2022 on Epsagon's path from proprietary tracing SDKs via OpenTelemetry forks to an OpenTelemetry distribution

Forking an open source project feels like a shortcut right up to the moment upstream ships its next release. At Conf42 Cloud Native 2022, Yosef Arbiv, R&D Team Leader at Cisco and lead of the SDK team at Epsagon, told the story of how Epsagon went from proprietary tracing SDKs to forks of OpenTracing and OpenTelemetry, and finally to building on OpenTelemetry as a distribution and contributing upstream, with a lesson at the end of each act.

It is a short, honest talk about how a vendor should use open source, and the mistakes are the useful part.

## What did Epsagon build?

Epsagon gave teams with many cloud services and frameworks a view of who talks to whom, where the errors are and how to troubleshoot. Customers imported Epsagon's SDKs without changing their code, and the SDKs, built by Arbiv's team, instrumented the application, created traces and sent them to Epsagon's backend.

## Act one: build your own, then open it

Epsagon started about four years before the talk, aimed at the then-new serverless market. There was no industry standard for distributed tracing; most customers had logs or non-distributed traces. OpenTracing was on the table, but it was backed by a single company that happened to be a competitor, and it lacked automatic instrumentation. Epsagon wanted minimal code changes, so it wrote its own auto-instrumenting libraries.

The plan to ship them closed-source didn't survive customers, who refused to install closed packages in their code and wanted to read and fix it. So the libraries went open source, with hopes of a small community around them.

Lessons: decide carefully which parts of a product should be closed, because defending the wrong part is a problem. And building an open source community is hard work. "It is much easier to join a community than to create one on your own," Yosef Arbiv said at Conf42 Cloud Native 2022.

## Act two: fork fast, maintain forever

Serverless made Epsagon popular but the market was too small to build a big business on. Moving into Kubernetes meant a Java agent, which was too complex to write from scratch, so Epsagon took OpenTracing code, added what its backend needed, and shipped a working Java agent.

Then OpenTelemetry arrived, built from OpenTracing and OpenCensus, and caught on quickly. Epsagon did the same trick again: take the OpenTelemetry libraries, change them a bit, add the Epsagon-specific features. New libraries appeared fast. Maintaining them did not go so well, because the community kept moving and the forks kept falling behind.

Lessons: "So I really suggest not to use forks when possible," Arbiv said. And tech debt is a tool, not a sin, as long as you keep it under control; growing it without control is the problem.

## Act three: become a distribution, then a contributor

With the fork overhead no longer scaling, and customers wanting their own OpenTelemetry traces shown alongside Epsagon's, the team ran an experiment with a new Java agent. This time OpenTelemetry was a dependency, not a copy: Epsagon packaged it as a distribution, collected the extra data it needed through an extension, and kept the OpenTelemetry trace structure. The agent was quick to build, easy to update, and the backend could now accept plain OpenTelemetry traces too.

Just as they were about to rebuild more libraries that way, Cisco announced it was acquiring Epsagon. The Epsagon product stopped, and the team moved to a new full-stack observability product that supports OpenTelemetry natively, with Epsagon's libraries as distributions on top.

They also joined the community properly: contributing features and fixes, working with maintainers, and learning from the AppDynamics team and other Cisco groups already deep in OpenTelemetry. Arbiv says being part of something bigger has been good for his developers too.

## Who should watch

Anyone at a company building a product on top of an open source project, especially in observability. The fork-versus-distribution choice applies well beyond OpenTelemetry. There is no code on screen; it is a story with lessons, not a tutorial.

## Related Conf42 talks

- Dave McAllister on [the data rules of observability](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition) at the same event.
- Bruno Ferreira on [observability with the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.
- Nocnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) at Conf42 DevOps 2023.

[Watch Yosef Arbiv's talk](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon)

[Watch the talk on YouTube](https://youtu.be/RJKrm4SSpZ0).

## Watch the talk

[OpenTelemetry and Epsagon - A Love Story In Three Acts](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
