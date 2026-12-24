# Tail sampling with the OpenTelemetry Collector keeps the bill sane

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/otel-collector-tail-sampling-budget

In short: Bruno Ferreira (TheyDo) at Conf42 DevOps 2024 on cutting trace volume with OpenTelemetry Collector tail sampling and tamer auto-instrumentation

Most of your traces are boring, and you are paying to store them anyway. At Conf42 DevOps 2024, Bruno Ferreira, Senior DevOps Engineer at TheyDo, explained [how his team got their OpenTelemetry volume under the vendor's daily limit](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector): trim the auto-instrumentation, then let the OpenTelemetry Collector keep only errors, slow requests and a few traces they always want.

It's a compact, practical talk with real collector config, aimed at teams who adopted OpenTelemetry and then met their first invoice.

## Why did they need to cut data at all?

After adopting OpenTelemetry for metrics, traces and logs, TheyDo was fine on weekends and over the daily ingest target on every weekday. Depending on the backend, that means paying per ingested byte or, in their case, getting throttled and having events rejected. He sets the scene with the $65 million observability bill a cryptocurrency company made headlines with, as the outcome to avoid.

The question they asked themselves was simple: do we need all this data? The answer was probably not.

## Auto-instrumentation is generous with spans

"The first tip I can give you is to be careful with the auto instrumentation," Bruno Ferreira said at Conf42 DevOps 2024. Defaults in the popular Node.js and Python libraries send far more than you need. Two examples bit them:

- **AWS SDK**: internal instrumentation isn't suppressed by default, so one S3 `PutObject` comes with four extra child spans: the HTTP PUT, the DNS lookup, the TLS connection and the TCP connection. Handy when you suspect DNS, noise the rest of the time; switch it on when you need it.
- **Koa**: a span for every middleware on every request. They told the instrumentation to ignore the middleware layer type, and suggest manual spans inside a middleware if you suspect it of latency.

That helped, but it wasn't enough.

## Which collector should you run?

Tail-based sampling decides after all spans of a trace have completed, and the collector is the usual place to do it. They tried the AWS Distro for OpenTelemetry (ADOT) first. Loading config from S3 instead of baking it into the image is nice, but ADOT lacked the transform processor (he opened an issue for it) and, at the time, didn't support logs, which they needed to enrich. So they moved to upstream: the core image carries the components the core team maintains, contrib carries nearly everything. They run contrib, and he points to Martin's blog post on building a slimmer, more secure custom collector with only the components you use. Honeycomb's Refinery is mentioned as a vendor alternative, a separate sampling proxy rather than a collector.

## The pipeline: errors, slow, and things you care about

The collector runs as a sidecar. The app sends spans to it, the collector scrapes the app's Prometheus metrics endpoint, and a Fluent Bit sidecar tails logs into it. The collector enriches all three signals with attributes such as the running task's identity and ships them over OTLP to whichever backend you use. Traces were the signal generating the most data, so the trace pipeline is where the work is:

1. **Batch** processor, for compression and fewer outgoing connections.
2. A tail sampler named **default**, with three OR'd policies: keep any trace with an error span, any trace over 100 ms, and any trace containing the GraphQL operation they always want (a resync operation; a new feature you're watching is the other example).
3. A second tail sampler, **synthetics**, for the CloudWatch synthetic monitors that hit the API every minute from several regions. Keep errors and anything over 1 second, keep 1% of successful synthetic calls (an AND of two sub-policies) for a latency baseline, and a failover policy with `invert_match` that keeps 100% of traffic without the CloudWatch user agent. Forget that last one and the processor drops every real trace.
4. A **filter** processor that drops individual trivial GraphQL field spans.

He flags the danger in step 4. Tail sampling drops whole traces; a filter drops spans, and dropping a parent leaves orphans. Only drop spans you know are childless, which those few-millisecond GraphQL field spans were.

The rule of thumb he closes on, borrowed from Reese Lee's post on the OpenTelemetry blog: keep high-latency and error traces, keep traces with attributes you care about, and the other 99% can be discarded or randomly sampled if the budget allows.

## Who should watch

Anyone running OpenTelemetry on a metered backend, especially Node.js shops on AWS. If you've never written a `tail_sampling` block, this is a good, concrete first one to copy. If you need sampling across many collector replicas, that isn't covered here; this is the sidecar setup.

## Related Conf42 talks

- Prathamesh Sonpatki's [handbook to OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics), also at Conf42 DevOps 2024.
- Pranay Prateek on [scaling OpenTelemetry with Kafka](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pranay_Prateek_scaling_opentelemetry_kafka) at Conf42 SRE 2024.
- Nicolas Frankel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.

[Watch the talk on YouTube](https://youtu.be/AbnD9lsHStU).

## Watch the talk

[Optimizing Observability with OpenTelemetry Collector for Budget-Friendly Insights](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
