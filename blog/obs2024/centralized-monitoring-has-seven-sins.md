# Centralized monitoring builds in low fidelity by design

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/centralized-monitoring-has-seven-sins

In short: Shyam Sreevalsan (Netdata) at Conf42 Observability 2024 on the seven sins of centralized monitoring and why the data should stay on the node

Your infrastructure is spread across clouds, clusters and data centers, yet almost every monitoring tool you run funnels everything into one big bucket. At Conf42 Observability 2024, Shyam Sreevalsan, Senior Technical Product Manager at Netdata, argues that this one design choice is why observability gets expensive and blurry at the same time, and that the fix is to keep the data on the node that produced it.

It is a Netdata talk, and the second half shows Netdata's architecture. The first half, a list of what centralization costs you, holds up whatever you run.

## Why does centralizing make data worse?

Shyam defines fidelity as granularity plus cardinality. Low granularity (one sample every 60 seconds) gives you blurry data; low cardinality (ten hand-picked Postgres metrics out of the hundreds available) gives you blind spots. Combine the two and you have an abstract picture that feels like observability without being it.

The trap is that a central server ties fidelity to cost. Going from one sample a minute to one a second is 60 times the data on the wire and in storage; going from ten metrics to 1,000 is 100 times. So teams trim, and as Shyam put it, "we're building in low fidelity by design."

The trimming is where it hurts. Teams cherry-pick what to collect, then discover the gap during the postmortem and add the missing metric to the dashboard, one incident too late. Shyam said at Conf42 Observability 2024 that "nobody, no matter how much of an expert you are, can anticipate what metric would be useful while you're troubleshooting an outage at 03:00 a.m. in the morning."

## The other six sins

Fidelity is the first of seven. The rest, briefly:

- **Scalability**: the central server is the bottleneck, and scaling your own Prometheus can eat time that should go to the product.
- **Cost**: central storage, central compute and egress, with bills that grow faster than the infrastructure. He cites the press stories about seven-figure observability bills.
- **Accuracy**: generic thresholds applied centrally miss local anomalies, and central anomaly detection needs to know whether a metric came from a Raspberry Pi or an Nvidia H100 rig.
- **Resilience**: one server down means no monitoring at all. He points to the Datadog outage of the previous year that left customers blind for hours.
- **Efficiency**: processing delays, resource overload and the energy cost of the monitoring itself.
- **Data privacy**: one repository concentrates the risk, raises GDPR-style compliance questions, and makes it hard to keep some networks off the grid entirely.

## What does decentralized look like in practice?

The design has three rules: keep the data at the edge, where compute and disk are already spare; replicate it across the network so ephemeral nodes don't take their history with them; and unify everything at query time rather than at ingest.

Netdata's version has three parts. The agent collects every metric per second, stores it in its own time-series database, and runs alerts and anomaly detection locally. Parents are ordinary agents that receive streams from children, so a fragile production box can offload storage, alerting and ML to a neighbor. Netdata Cloud stores no observability data at all; it keeps a map of which node holds what and fans queries out to the parents in real time.

The numbers come from Netdata's own benchmark, so treat them as the vendor's figures: on an empty VM the agent finds 2,000+ time series and 50+ preconfigured alerts, and 3 GiB of disk holds two weeks of per-second, three months of per-minute and two years of per-hour data. In the comparison table, the Netdata agent uses 181 MB of memory against Dynatrace's 1,400 MB, and sends 0.01 GB of egress a month against 11.4 GB.

## The objections, answered

Shyam takes on the usual worries. Heavy agents: see the table. Load on production: each agent serves only its own small dataset, and a parent can shield sensitive nodes from queries entirely. Slow queries: many tiny parallel queries beat one big one. Bandwidth: only the charts on screen get queried, not all 2,000 series.

He is candid about why few vendors do this. Edge resource use has to be minimal, aggregation has to happen invisibly, deployment has to stay simple, and the vendor has to give up control of the data, which is a hard sell if your business model is storing it.

## Who should watch

SREs staring at an observability bill, and anyone running a DIY Prometheus stack who wants principles to steal even without switching tools. Skip it if you want a hands-on demo; the dashboard tour is short.

## Related Conf42 talks

- Costa Tsaousis, Netdata's founder, on [the challenges of a distributed metrics pipeline](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges) at the same event.
- Roman Khavronenko on [how PromQL and MetricsQL measure things](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql).
- Divine Odazie on [troubleshooting a metrics tsunami](https://www.conf42.com/Observability_2024_Divine_Odazie_metrics_tsunami_troubleshooting).

[Watch Shyam Sreevalsan's talk](https://www.conf42.com/Observability_2024_Shyam_Sreevalsan_decentralized_monitoring_matters)

[Watch the talk on YouTube](https://youtu.be/tYjf2t9muFM).

## Watch the talk

[Why Decentralized Monitoring Matters](https://www.conf42.com/Observability_2024_Shyam_Sreevalsan_decentralized_monitoring_matters) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
