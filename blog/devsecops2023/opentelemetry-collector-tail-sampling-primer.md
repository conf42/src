# OpenTelemetry's collector is where the savings live

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/opentelemetry-collector-tail-sampling-primer

In short: Siddhartha Khare (New Relic) at Conf42 DevSecOps 2023 on OpenTelemetry basics, the collector, tail-based sampling and who is adopting it

Siddhartha Khare, Technical Account Manager at New Relic, gave Conf42 DevSecOps 2023 a compact primer on OpenTelemetry: what it standardises, how instrumentation works, and why the collector, with tail-based sampling, is the piece that turns telemetry from a cost into something you can afford to keep.

It's an introductory talk, about 15 minutes, and it says so. If you have never configured an OTel pipeline, it's a good first stop. If you run one, the sampling section is the part to watch.

## Why does anyone need a standard?

He opens with a number: companies typically use four to six tools to collect telemetry. Monitoring tells you red or green, up or down; observability, built on metrics, logs and traces, lets you understand the internal state of a system from its outputs. He walks through who uses it: developers to debug and find bottlenecks, DevOps and SREs for health and reliability, product managers to see how users actually interact with features.

OpenTelemetry, then a CNCF incubating project, came from merging OpenCensus and OpenTracing. If you've used Jaeger or Zipkin, he notes, you've already tasted the OpenTracing side. He credits its rise to four traits: ubiquity across languages, vendor neutrality, interoperable SDKs built on the same specification, and configurability. He cites Gartner's prediction that by 2025, 70% of cloud-native application monitoring would use open source instrumentation, and CNCF activity data placing OpenTelemetry second only to Kubernetes.

## Start automatic, then add context

The building blocks are semantic conventions for common operations like HTTP calls and database queries, APIs and SDKs per signal, automatic instrumentation, and OTLP, the protocol that ships data to whichever backend you choose. His advice for teams starting out is automatic instrumentation first, since it takes far fewer lines than manual spans.

His closing caution is the line to keep. "Only collecting the telemetry data is not useful. The instrumentation should be including the contextual data to make more sense," Khare said at Conf42 DevSecOps 2023.

## What does the collector actually do?

The collector runs as a standalone process and gives you one place to receive, process and export telemetry. It is built from three component types: receivers, processors and exporters, and the contrib repository already has many of each. Processors do the useful work: filtering, batching, adding attributes. It can also scrape infrastructure metrics, and his example pulls CPU, memory and network data from a host. Prometheus and Grafana integration was still experimental at the time.

## Head, tail or probabilistic sampling?

Head-based sampling decides at the root span, before anything interesting has happened. Tail-based sampling waits, groups spans by trace ID, checks error status and duration, and forwards only the high-value traces. His demo config keeps only traces slower than 5,000 milliseconds, and the throughput and ingestion graphs drop the moment that policy kicks in, which in a metered backend means real money. Probabilistic sampling, keeping a fixed percentage, rounds out the options.

Exports in the demo go to Zipkin, Prometheus and New Relic's OTLP endpoint, the vendor-neutral promise in practice.

## Who is adopting it?

His case study is Skyscanner, which paired open standards with observability and retired 12 internal and external systems, cut about 15 minutes from each merge request in its mobile build pipeline, and could build SLOs from any metric or event, back end or front end. He also lists AWS's distro (ADOT, usable as a Lambda layer), native support in .NET and on Azure, and Next.js shipping OpenTelemetry export out of the box.

## Who should watch

Engineers about to pick an observability stack, and anyone whose tracing bill grows faster than their traffic. The tail-sampling config alone is worth the quarter hour.

Related Conf42 talks:

- Roni Dover on [using OpenTelemetry while you code](https://www.conf42.com/DevSecOps_2023_Roni_Dover_opentelemetry_code_prod) at the same event.
- Nočnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry).
- Shubham Srivastava on [observability for microservices with open source](https://www.conf42.com/DevOps_2023_Shubham_Srivastava_observability_microservices_open_source).

[Watch Siddhartha Khare's talk](https://www.conf42.com/DevSecOps_2023_Siddhartha_Khare_opentelemetry_path_observability)

[Watch the talk on YouTube](https://youtu.be/oN5SkGPmMwc).

## Watch the talk

[The Road Ahead: OpenTelemetry's Path to Observability's Future](https://www.conf42.com/DevSecOps_2023_Siddhartha_Khare_opentelemetry_path_observability) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
