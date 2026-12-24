# Your 10-second average just ate the alert - observability is a data problem

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/observability-sampling-hides-the-outlier

In short: Dave McAllister (NGINX) at Conf42 Cloud Native 2022 on how sampling, aggregation, drift and skew quietly hide the data observability depends on

A 10-second average of 13.9 requests per second looks calm. The individual measurement that crossed 30, exactly where the alert was set, is gone. At Conf42 Cloud Native 2022, Dave McAllister, Senior OSS Technical Evangelist at NGINX, used examples like that to argue that observability is first a data problem: sample, aggregate or collect too slowly, and you build your own blind spots.

It is a talk about the statistics underneath your dashboards rather than any particular tool, delivered by someone who has been an open source geek since before it was called open source.

## Why does cloud native make this harder?

McAllister frames it with the Cynefin framework (credit to Kevin Brockhoff for the drawing). A monolith is a simple system: categorise, respond, fix. Microservices add complication, elastic and ephemeral infrastructure adds a second dimension, and together they land you in a complex system where you probe before you can sense and respond. Things you want to inspect may already have scaled away, failures seldom repeat exactly, and multitenancy hurts.

Monitoring watches the known failure modes; observability is the data that lets you ask about the ones you didn't predict. Both depend on how much of that data you actually keep. His sizing example: hundreds of services, kilobytes of metadata per transaction, and a single application can produce megabytes per second, or 300 GB a day.

## Rule one: use all of your data to avoid blind spots

Metrics, traces and logs overlap: logs and traces yield metrics, metrics point you at the right trace or log. Cardinality matters, so a CPU figure can be sliced down to a core on a specific VM. He wants streaming rather than batch, full-fidelity data, and open standards so you are not locked in.

The usual ways of taming volume all throw something away. Filters smooth sharp edges or remove outliers, and trace sampling routinely misses edge cases and intermittent failures. The arithmetic is blunt: keep 5 of 100 traces at random and you have a 95% chance of missing the outlier. Sampling that decides after seeing a trace catches known errors, but you are hunting unknown unknowns.

His side-by-side shows it. The sampled run of an application put trace durations in the one-to-two-second range with one exception. The unsampled run of the same app showed a trace taking around 29 seconds. "And in an ecommerce world, 29 seconds is known as a lost sale," Dave McAllister said at Conf42 Cloud Native 2022.

Metrics are not a full escape hatch. Infrastructure metrics are usually unsampled, but metrics derived from traces (rate, errors, duration) inherit the sampling, and duration is probably the most important signal for user experience. His answer to noise is better visualisation, not less data.

## Rule two: operate at the speed and resolution of your app and infrastructure

He borrows the von Neumann bottleneck as an analogy: how fast data arrives is usually lower than the resolution the data has, and both limit what aggregation, analysis and visualisation can tell you.

That is where the alert-eating average comes from. Over ten seconds of requests per second, the 10-second average is 13.9 and the 95th percentile 27.5. Split into two 5-second windows, the averages are 16.4 and 11.4. None of these numbers shows the point above 30. Multiply that by hundreds of thousands of requests.

His guidance:

- **Accuracy and precision are different.** Accurate means the number is correct; precise means it is consistent from one measurement to the next. Aggregation can damage both.
- **Keep the raw points.** Native (collection) resolution and chart resolution will rarely match. If you throw away data points, you cannot reconstruct what happened.
- **Granularity is a trade-off.** Finer granularity gives more potential precision, and more data.
- **Watch drift and skew.** On VMs and networks you don't control, data sources run ahead or behind. Drift keeps growing; skew is a one-off out of line. Keeping all the data is again the easiest way to see them.

## Can you trust your predictions?

Most alerting is predictive, and predictions are only as good as the data. Stationary signals suit static thresholds; otherwise look for sudden change, linear trends (resources running out), or seasonal patterns compared against history. Expect false positives and negatives whichever you choose. For historical baselines, use the median, not the mean, because outliers drag the mean around.

He closes with Brian Kernighan's 1979 line about careful thought and judiciously placed print statements being the most effective debugging tool, and his own update: "observability is the new print statement."

## Who should watch

SREs tuning trace sampling or alert windows, and anyone who has trusted a p95 panel without asking what it aggregated. No product pitch, just the maths behind the graphs.

## Related Conf42 talks

- Dave McAllister on [OpenTelemetry for production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps) at Conf42 SRE 2022.
- Yosef Arbiv on [OpenTelemetry and Epsagon](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon) at the same event.
- Nicolas Frankel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.

[Watch Dave McAllister's talk](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition)

[Watch the talk on YouTube](https://youtu.be/rltT5BiKyP8).

## Watch the talk

[Rules of Observability: The Data Edition](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
