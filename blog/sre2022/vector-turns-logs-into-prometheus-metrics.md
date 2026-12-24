# Prometheus doesn't take logs, so parse them into metrics first

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/vector-turns-logs-into-prometheus-metrics

In short: Samuel Arogbonlo (O(1) Labs) at Conf42 Site Reliability Engineering 2022 on turning logs into Prometheus metrics with Vector, and actionable alerts

Your logs know why the server crashed; Prometheus only understands numbers. At Conf42 Site Reliability Engineering 2022, Samuel Arogbonlo, Senior Infrastructure Engineer at O(1) Labs (the team behind Mina Protocol), walked through using Vector, the open source observability data pipeline, to turn log lines into metrics Prometheus can scrape - and argued that the metrics you choose and the alerts you set matter more than the plumbing.

This is a short introductory talk: a good first look at the log-to-metric pattern, not a deep configuration walkthrough.

## Why bother with log metrics at all?

Arogbonlo lists the use cases he sees: cutting total observability cost, improving performance and reliability of the observability stack, switching vendors without disrupting workflows, better data quality, and consolidating agents so you are not running one per tool.

His case for logs in SRE is the crash you cannot catch live. When a server dies before you can log in, restart it, tail the logs, and wait: the last line before it falls over often names the culprit, whether that is the image, the config or memory. Metrics are the other half, with a firm rule borrowed from the SRE literature on his slides: each exposed metric should serve a purpose, and you should resist exporting metrics just because they are easy to generate.

## The pipeline in five steps

Vector sits between your servers and Prometheus. "Prometheus does not accept logs, it accepts metrics," Arogbonlo said at Conf42 Site Reliability Engineering 2022, and Vector is the converter. His best practices, in order:

1. Set up the source and web server configuration in vector.toml; a handful of lines in the docs gets it running.
2. Parse the logs before transforming them. Unparsed lines cannot become metrics, and he has seen people skip this step and wonder why nothing arrives.
3. Count deliberately. Decide what you actually want - request status, service status, how many 200s versus 404s - and count those components and strings, rather than shipping everything and drowning in it.
4. Expose the result with Vector's Prometheus exporter sink so Prometheus can scrape the URL.
5. Check the scrape on a dashboard before trusting it.

## Alert on what needs a human

The last practice is the one with the most opinion in it. A Kubernetes pod that restarts and recovers by itself should not page anyone; a crash loop or a down service should. Set thresholds that catch problems before users feel them without causing alert fatigue, and route notifications to the team that can act, in time, including whoever is on call. His closing line, from the slides: a good monitoring system pays dividends, and it is worth iterating until you get it right.

## Who should watch

Engineers new to Prometheus or to Vector who want the shape of a log-to-metrics pipeline in one sitting. If you already run Vector in production, the alerting section is the part to keep; the rest will be familiar.

## Related Conf42 talks

- Piyush Verma on [choosing which metrics to emit with openmetrics-exporter](https://www.conf42.com/Site_Reliability_Engineering_2022_Piyush_Verma_openmetrics_exporter), also at SRE 2022.
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- Phil Wilkins on [logs with Fluentd](https://www.conf42.com/Cloud_Native_2021_Phil_Wilkins_logs_fluentd) at Conf42 Cloud Native 2021.

[Watch Samuel Arogbonlo's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus)

[Watch the talk on YouTube](https://youtu.be/hQXBC2F8Lig).

## Watch the talk

[Exposing Log-Metrics To Prometheus With Best Practice](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
