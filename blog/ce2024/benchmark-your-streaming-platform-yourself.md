# Your vendor's Kafka benchmark is marketing, so run your own

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/benchmark-your-streaming-platform-yourself

In short: Elad Leev (Dojo) at Conf42 Chaos Engineering 2024 on benchmarking Kafka or Pulsar yourself with OpenMessaging Benchmark, at peak traffic plus a buffer

Every streaming vendor has a chart showing their broker beating everyone else's. Elad Leev, Senior Data Platform Engineer at Dojo, argued at Conf42 Chaos Engineering 2024 that those charts tell you nothing about your own cluster, and showed how to find its real limits with the Linux Foundation's OpenMessaging Benchmark (OMB). The takeaway: benchmark on production-identical hardware, aim at your peak traffic plus a buffer, and use the results for capacity planning, alert thresholds and config advice for your developers.

Dojo has a reason to care. It enables 130,000 businesses to take card payments from 4 million consumers a day, mostly in pubs, bars and restaurants across the UK, so a lot of data moves through its streaming platform.

## Why not trust the published numbers?

Leev opens with Jim Gray's 1991 benchmark handbook: no single metric can measure a system's performance across all applications. The same Kafka cluster behaves very differently depending on message size, traffic pattern and producer and consumer configuration. Vendor benchmarks, in his view, are a marketing job with few engineers anywhere near them. As a data-driven team you have to run the test yourself.

Knowing the limits pays off three ways: more accurate capacity planning, preventive maintenance, and less toil. And the limiting factor is almost always one of four things: disk, memory, CPU or network.

## What makes a benchmark worth trusting?

His criteria, in order:

- **Mock your environment, no tricks.** Same machine types, same JVM, same number of nodes as production, even if it costs more. "It's not a game. We are not trying to aim for a better result or getting better numbers or anything like that. We actually aim for an accurate result in the benchmarks," Elad Leev said at Conf42 Chaos Engineering 2024.
- **Aim for the peak.** Collect system and application metrics first, know your SLAs and SLOs, decide whether a latency spike counts as downtime, then test at peak traffic with headroom. He cites Werner Vogels' 2016 line that failures are a given, and suggests testing for N minus one: you should still serve peak load after losing a machine or two.
- **Scalable and portable.** Today it's Kafka or Redpanda, tomorrow it might be RabbitMQ, Pulsar or NATS. The benchmark should move with you and scale its workers up and down like your services do.
- **Simplicity.** If others can't understand and reproduce the test, it loses credibility. Document the process and the key results.

## What should you measure while it runs?

Brendan Gregg's USE method: for every resource, check utilization, saturation and errors. Gregg pitches it as finding 80% of server issues with 5% of the effort, and Leev compares it to a flight attendant's emergency checklist. Concretely: CPU system, user and idle time plus load average; memory buffers, cache and, for JVM systems, heap and GC time; network bytes in and out and dropped packets; disk io-wait and queue length.

## Why OpenMessaging Benchmark instead of kafka-producer-perf-test?

Kafka ships its own performance scripts, RabbitMQ has tools, NATS has its bench utility, and JMeter still works for JVM systems. All of them lock the benchmark to one product. OMB is vendor neutral and has two parts: a driver that assigns tasks, creates topics and orchestrates, and workers that execute the load against the cluster. It installs with a Helm chart on Kubernetes (or runs outside it), and you scale workers to match the pod count of your biggest or most critical service.

A test is a driver config (connection string, IO threads, request timeout, then producer settings such as acks, linger.ms and batch size, then consumers) plus a workload file with message size, randomized payloads and producer rate. Leev's advice is to survey your biggest producers and consumers first and copy their real configurations into the tests, then add edge cases. Results print to the screen, save to a file and can be charted with the project's Python script.

## What do you get out of it?

Five things: end-to-end latency (and which knobs, like a lower linger or batch size, improve it for latency-critical services); a stress test of your Grafana or Datadog dashboards, which should not break exactly when the cluster is overloaded; your bottleneck, so you can lower an alert threshold before a disk hits I/O starvation; a scale-up ballpark from adding brokers mid-test and watching latency; and, with enough runs, a configuration suggestion tool where developers can see the latency cost of a bigger batch size without paying to test it themselves.

## Who should watch

Platform and data engineers who own a Kafka, Pulsar or RabbitMQ cluster and plan capacity by gut feeling. It's a practical method talk, not a tour of results: no Dojo numbers from their own runs, but a clear recipe for producing yours.

## Related Conf42 talks

- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime) at Conf42 Cloud Native 2022.
- Adelina Simion and Andy Kuszyk on [load testing with f1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.
- Hari Krishnan on [shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) at Conf42 SRE 2021.

[Watch Elad Leev's talk](https://www.conf42.com/Chaos_Engineering_2024_Elad_Leev_pushing_streaming_platform)

[Watch the talk on YouTube](https://youtu.be/i5gjmRuBcgQ).

## Watch the talk

[Pushing Your Streaming Platform to the Limit](https://www.conf42.com/Chaos_Engineering_2024_Elad_Leev_pushing_streaming_platform) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
