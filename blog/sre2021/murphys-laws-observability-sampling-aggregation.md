# Murphy's laws of observability, and why your sampled traces lie

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/murphys-laws-observability-sampling-aggregation

In short: Dave McAllister (Splunk) at Conf42 Site Reliability Engineering 2021 on ten Murphy's laws for observability, from sampling blind spots to OpenTelemetry

Dave McAllister, Senior Technical Evangelist at Splunk, opens his Conf42 Site Reliability Engineering 2021 talk with the law everyone knows and the corollary that makes it hurt: whatever can go wrong will go wrong, at the worst possible time. He then hangs a tour of modern observability on ten Murphy's laws of his own. The most useful lesson sits at law six: sampled data told him latency was one to two seconds, while the full data showed 95th percentile traces at 29 to 40 seconds.

## The fifth way to fail

Law one is the cleanest description of SRE work going. Dave McAllister said at Conf42 Site Reliability Engineering 2021: "So far I have yet to hear a better description of the life of an SRE." The law: if you see four ways a procedure can go wrong and guard against them, a fifth, unprepared for, will promptly develop. The job is to mitigate the four and be ready for the fifth.

That readiness is data. His framing is the familiar one (metrics tell you whether you have a problem, traces where it is, logs why) with an important widening: observability should use any data that helps you infer what the system is doing, and it works as a proxy for customer happiness.

## Why monitoring stopped being enough

Law two, every solution breeds new problems, gets a Cynefin framework walk-through. We moved from monoliths to microservices and, at the same time, onto elastic and ephemeral cloud infrastructure. In his words, we changed two variables at once, something you'd never do in math class. Failures stop repeating exactly, debugging gets painful, and the system lands in the complex domain: probe, sense, respond.

Law three, you never run out of things that can go wrong, maps to the known/unknown grid. Monitoring covers the things you know to watch, such as disk or memory running out. Observability is what lets you do forensics on an unknown unknown, then move it into the known categories so the next person doesn't start from scratch.

## Scale, drift and the 30-millisecond Lambda

Law four (nothing is as easy as it looks) and law five (things get worse under pressure) are about complexity and scale. A front page for a single product on a major ecommerce site can touch around 43 microservices, each calling four to eight more, and then 100,000 transactions arrive at once. No one holds that in their head, which is why service maps and the RED pattern (rate, errors, duration) matter: RED shows him a 25% error rate, the service map shows where transactions stop.

Ephemeral compute makes it worse. A warm-start AWS Lambda can start in about 30 milliseconds and finish in about 1.2 seconds, gone before you look. Correlating across VMs, containers and pods depends on timestamps, so clock drift and skew become observability problems. And his demo environment has 2,247 instances, which nobody watches by eye.

## Sampling and averages hide the incident

Law six, if it's not in the computer it doesn't exist, is the heart of the talk. He compares the same environment with head-based sampling and without. Sampled: latency of one to two seconds and about one error. Unsampled: 95th percentile traces between 29 and 40 seconds and plenty of errors, against a 3.7-second threshold he cites as the point where people abandon carts. Saving data only when you see an error doesn't help either, because with an unknown unknown you don't yet know what counts as an error.

Law seven, availability is a function of time, separates accuracy (the measurement is correct) from precision (it is consistent with the others), with an archery example. Then the numbers: ten seconds of requests average 13.9 per second with a 95th percentile of 27.05; split into two five-second windows that becomes 16.4 and 29.2, then 11.4 and 19.4. Look only at the aggregates and you miss the single second that crossed his alert trigger.

## OpenTelemetry is the thing you do first

Law nine, whenever you set out to do something, something else must be done first, comes with a hardware-store confession about PVC glue and plumber's putty. The thing to do first is correlation. Observability 1.0 meant a separate agent and back end per signal; the 2.0 version he describes is built on OpenTelemetry, the merger of OpenTracing and OpenCensus. The collector takes in data in whatever protocol you have, processes it (sampling included), and exports OTLP, Jaeger or Prometheus, so existing setups don't need to be torn out.

He closes with axioms: numbers are tools, not rules; prediction is only as good as its data; Baker's law (misery no longer loves company, now it insists on it) as the case for sharing data rather than just results; and his corollary to Hill's commentaries: if it doesn't matter, it does not matter, until it does.

## Who should watch

Anyone deciding how much telemetry to sample or how to set alert windows. It is a vendor-neutral talk, light on product and heavy on the reasons full-fidelity data matters.

## Related Conf42 talks

- Dotan Horovits on [performance issues in microservices with distributed tracing](https://www.conf42.com/Site_Reliability_Engineering_2021_Dotan_Horovits_performance_issues_Microservices_Arch_Distributed_T), from the same event.
- Dave McAllister on [observability, the data edition](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition).
- Prathamesh Sonpatki's [handbook for OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics).

[Watch Dave McAllister's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Dave_McAllister_murphys_law_observability)

[Watch the talk on YouTube](https://youtu.be/qNL1mFxcoOA).

## Watch the talk

[The Murphy's Laws of Observability](https://www.conf42.com/Site_Reliability_Engineering_2021_Dave_McAllister_murphys_law_observability) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
