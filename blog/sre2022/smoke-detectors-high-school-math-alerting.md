# Dynamic alerting needs high school statistics, not machine learning

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/smoke-detectors-high-school-math-alerting

In short: Abhijeet Mishra (last9.io) at Conf42 Site Reliability Engineering 2022 on smoke detectors that alert on rate, spikes, seasonality and missing metrics

Static thresholds made sense when Nagios checks returned 0, 1 or 2 and nobody had written a line of YAML. At Conf42 Site Reliability Engineering 2022, Abhijeet Mishra, Software Engineer on Last9's core data science team, argued that modern systems need dynamic alerting - and that you can build it from standard deviations and percentiles rather than a fleet of machine learning models.

## Why don't static thresholds work any more?

Because the honest answer to every threshold question is that it depends. A handful of 5xx errors is noise at millions of requests and an SLO breach at hundreds. Container restarts matter relative to the desired count. One second of latency is too slow for an e-commerce page, fine for a data crunching job and blazing fast for a video editing pipeline. "There are no sitting ducks anymore. The ducks are armed and dangerous," Mishra said at Conf42 Site Reliability Engineering 2022.

## Aren't SLOs enough?

No, because SLOs are lagging indicators: they tell you how the system did, not how it is about to do. His analogy is weather: a wet car means it rained, clouds and lightning mean it might.

He also separates request-based from window-based SLOs. A shop that serves 99% of requests successfully on a sale day can still have had a 30-minute window where every request failed and customers left for good; the request-based SLO looks fine. A window SLO - at least 99% of one-minute intervals over 24 hours had a success ratio of 95% or more - catches it. Payments care about successful transactions, so request-based fits; a streaming service cares about uninterrupted viewing, so windows fit.

## What does a smoke detector look for?

Machine learning is ruled out on cost: one model per metric, trained and maintained, gets expensive fast as components multiply. Instead, Last9's smoke detector treats an anomaly as a deviation in one of three characteristics.

- **Rate.** Standard deviation over a sliding window flags sudden change. Worth it for a jump in 4xx errors or RDS queue depth; not for CPU going from 20% to 50%, unless it keeps climbing and stays there.
- **Amplitude.** Percentile-based cutoffs on historical data, for example the 95th percentile as an upper bound that adjusts as new values arrive. This stops a sparse-traffic service from paging every time it gets its first request in an hour.
- **Time of day.** The 4 a.m. database backup spikes network I/O every morning and fools both detectors above. Seasonality fixes it: to judge a value at 6:30 p.m., compare it with values from 6 to 7 p.m. in the past week. The window size depends on how predictable traffic is: an hour for a sports stream with known start times, 3 to 5 hours for e-commerce weekends and holidays.

Combining characteristics adds context, and the number of characteristics firing at once gives a severity signal.

## What if the metrics stop arriving?

Every method above assumes data is flowing. Loss of signal is its own alert. For a high-traffic service, any gap is suspicious. For a Lambda that fires roughly hourly, track the time between data points with percentile cutoffs: nothing for 75 minutes is fine, nothing for two hours is a problem.

Mishra ends without a silver bullet, and admits he still uses static thresholds for basics like uptime.

## Who should watch

Anyone whose on-call rotation is drowning in threshold alerts, and teams about to buy an anomaly-detection feature who want to know what is likely inside it.

## Related Conf42 talks

- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies), also at SRE 2022.
- Piyush Verma, Mishra's Last9 colleague, on [openmetrics-exporter](https://www.conf42.com/Site_Reliability_Engineering_2022_Piyush_Verma_openmetrics_exporter).
- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.

[Watch Abhijeet Mishra's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Abhijeet_Mishra_smoke_detectors_large_scale_production_systems)

[Watch the talk on YouTube](https://youtu.be/gWrR1nCT7ew).

## Watch the talk

[Smoke detectors in large scale production systems](https://www.conf42.com/Site_Reliability_Engineering_2022_Abhijeet_Mishra_smoke_detectors_large_scale_production_systems) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
