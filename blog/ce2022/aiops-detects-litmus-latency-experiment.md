# Can your AIOps tool tell a chaos experiment from an outage?

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/aiops-detects-litmus-latency-experiment

In short: Michele Dodic (Accenture) at Conf42 Chaos Engineering 2022 on testing an AIOps setup with Litmus latency injection and Splunk Observability

If you've bought into AIOps to predict failures, the obvious test is to cause one on purpose. At Conf42 Chaos Engineering 2022, Michele Dodic, SRE DevOps Engineer at Accenture, does exactly that: inject 4,000 milliseconds of network latency into one microservice with LitmusChaos and check whether Splunk Observability's anomaly detection notices, and whether it can see that a chaos experiment is running at all.

The talk pairs two ideas usually kept apart, AIOps and chaos engineering, and argues observability is where they meet.

## What is AIOps here?

The definition used is a practical one: machine learning and analytics applied to IT operations to prevent degradation and failure. The model ingests historical and real-time logs, metrics and text, and produces actionable insights such as anomaly detection, root cause identification and reduced alert noise, ideally with auto-remediation and self-healing on top. The setup is familiar to anyone who has been on call: an SRE buried in tools, tickets, incidents and mail, wondering why it has to be like that.

Chaos engineering comes in through the security chaos engineering definition, adapted from Netflix's: experimenting on a distributed system to build confidence in its capability to withstand turbulent and malicious conditions. The loop is steady-state posture from observability, hypothesis, continuous verification, lessons learned and mitigation, then round again.

## The hypothesis: AIOps will notice

Two questions drive the demo. How does AIOps react to a chaos experiment? And can it recognise that an experiment is running, through observability alone? The hypothesis: run an experiment and AIOps will detect it, and the experiment will either fail or stay under control.

The test bed runs in minikube:

- **Online Boutique**, Google's microservices demo shop, with around ten to eleven services.
- **Splunk Observability**, fed through the OpenTelemetry Collector, with its AIOps component on top.
- **Locust**, simulating 30 users with a spawn rate of two.
- **LitmusChaos**, injecting the faults.

Of the golden signals, latency is the target. Even before the experiment, Splunk's service map shows its root-cause tracing at work, following trouble from the front end down to the payment service: shoppers can browse and fill baskets but may fail at checkout.

## The alert arrives before the spike

The experiment is a Litmus workflow with network latency on the cart service: 200 seconds of chaos, 4,000 milliseconds of added latency, and the cleanup option enabled to restore the environment afterwards (the tip worth remembering from the demo). On the Splunk side the detector uses the sudden change condition for unexpected latency increases; a historical anomaly condition would instead learn from past latency patterns.

As Locust's failure count climbs, the latency dashboard shows a red alert triangle and a critical alert email arrives: latency over the last eight minutes is more than three deviations above the norm. On the chart, the alert lands before the largest latency peak. The speaker reads that as the model predicting trouble before the error, and points to the runbook field in the alert settings, where Splunk can be told to remediate, for instance by resetting the failing node. Michele Dodic said at Conf42 Chaos Engineering 2022 that "we're shifting from a proactive to a predictive paradigm".

## Recognising the experiment itself

For the second question there's a simple dashboard counting pod launches in the Litmus namespace, which lists every chaos experiment run in the past week. The talk concludes the hypothesis is proven. A skeptical viewer will note this half is a counter on observability data rather than machine learning, though it does show the experiments are visible in the same pane where incidents land.

## Who should watch

SREs evaluating or running an AIOps platform who want a repeatable way to check that it reacts to real degradation. It's a single-vendor demo (Splunk Observability with Litmus) on a toy shop, so treat it as a pattern to copy rather than a benchmark. The closing advice is sensible for any of this: "start simple and scale fast".

## Related Conf42 talks

- Birol Yildiz on [AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- Francesco Sbaraglia and Michele Dodic on [accelerating resilience with eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) at Conf42 Chaos Engineering 2024.
- Narmatha Bala on [observability for chaos testing](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices), from the same event.

[Watch Michele Dodic's talk](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops)

[Watch the talk on YouTube](https://youtu.be/5Q5_vuHdOkI).

## Watch the talk

[Chaos Experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
