# One anomaly is noise, a hundred at once is an incident

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/netdata-anomalies-agree-across-metrics

In short: Costa Tsaousis (Netdata) at Conf42 Cloud Native 2024 on unsupervised per-metric ML that ranks what was anomalous instead of paging on it

Machine learning in monitoring has a reputation problem, and Costa Tsaousis, founder and CEO of Netdata, starts his Conf42 Cloud Native 2024 talk by agreeing with it. His answer is narrow and practical: train small models per metric on every node, never page anyone on a single anomaly, and use anomalies that fire together across many metrics to rank where to look during an incident.

The talk opens with Todd Underwood's SREcon19 session from Google, "All of Our ML Ideas Are Bad (and We Should Feel Bad)", in which Google asked SREs what they wanted from ML and found that none of their ideas would work. Costa's pitch is a few ideas that survive contact with production.

## Why can't you train on server A and run on server B?

The core argument is about what a model actually learns. Take two database servers on identical hardware, same OS, same Postgres version, same data. Train a model on A and apply it to B, and you get false positives, because the model has absorbed A's workload: a reporting query B doesn't run, a load balancer that splits traffic slightly unevenly. So shared, pre-trained anomaly models are out.

What is left is modest and useful. "Machine learning is the simplest solution for learning the behavior of metrics," Costa Tsaousis said at Conf42 Cloud Native 2024. Given enough history, a model can say whether the sample you just collected is an outlier: a single bit, true or false.

## Noisy bits become a signal when they line up

A single model is noisy. Netdata reduces the noise by keeping 18 models per metric: per its defaults, one trained every 3 hours on the last 6 hours of data, together covering about 57 hours. A sample counts as anomalous only when all of them agree. That still produces false positives, which is why Costa is blunt that "an anomaly should not be something to wake up at 03:00 a.m."

The useful part comes next. When those imperfect anomaly bits fire together across many metrics over a short window, it is no longer random: something at the system, service or application level is behaving in a way not seen recently. Netdata stores the anomaly bit next to every sample, computes an anomaly rate for any query, and a host-level anomaly score, the share of a host's metrics that are anomalous at the same moment. In the demo, servers spike to around 10% of their metrics anomalous at once, clustered within a short delta of each other.

## From speculating to reading a sorted list

The workflow change is the bit to steal. In most stacks, a latency spike starts a round of guessing: is it the database, the storage, the network? In Netdata you highlight the time window, and the scoring engine walks every metric on the node, scores it for that window and returns a list sorted by anomaly rate, with the aim that your "aha moment" sits in the first twenty or thirty entries. A metric correlation mode does the same by similarity of change, so highlighting a spike can surface the dive that caused it.

Each chart also carries an anomaly ribbon, and the NIDL controls (nodes, instances, dimensions, labels) show which nodes and instances contribute to a chart, their share of the volume and their anomaly rates.

## How heavy is ML on every node?

Netdata's pitch is that the agent runs everywhere, collects per second from 800+ integrations with zero configuration, and keeps data on your servers, with parents (or Netdata Cloud) as optional centralization points. Logs stay in systemd-journal rather than a separate log database. On cost, Costa cites a stress test of a Netdata parent against Prometheus with 500 servers, 40,000 containers and 2.7 million metrics per second: 35% less CPU, 49% less peak memory, 12% less bandwidth and 98% less disk I/O, at about 0.6 bytes per sample on disk for per-second data. The detection is unsupervised and starts flagging within 10 to 15 minutes of installation, before all 18 models exist.

Next on the list are ML profiles (sensitivity, purpose such as security or troubleshooting) and time segmentation, so Monday mornings are judged against Monday mornings.

## Who should watch

SREs burned by anomaly alerts that page on noise, and anyone deciding where ML belongs in an observability stack. It is the founder presenting his own open-source product, so expect Netdata throughout, but the train-locally, alert-never, rank-on-demand argument travels to any tool.

## Related Conf42 talks

- Shyam Sreevalsan (Netdata) on [why decentralized monitoring matters](https://www.conf42.com/Observability_2024_Shyam_Sreevalsan_decentralized_monitoring_matters).
- Birol Yildiz (Ilert) on [AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).
- Yoav Nordmann (Tikal Knowledge) on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye).

[Watch Costa Tsaousis's talk](https://www.conf42.com/Cloud_Native_2024_Costa_Tsaousis_practical_ai_machine)

[Watch the talk on YouTube](https://youtu.be/A5l-K5IunIA).

## Watch the talk

[Practical AI with Machine Learning for Observability in Netdata](https://www.conf42.com/Cloud_Native_2024_Costa_Tsaousis_practical_ai_machine) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
