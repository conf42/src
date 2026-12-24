# Predictive scaling, placement and remediation across clouds

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ai-predictive-multi-cloud-management-labcorp

In short: Veda Swaroop Meduri of Labcorp at Conf42 Cloud Native 2025 on using AI to forecast demand, place workloads and fix incidents in multi-cloud setups.

Reactive autoscaling waits for the CPU graph to spike; predictive scaling bets on when it will. At Conf42 Cloud Native 2025, Veda Swaroop Meduri of Labcorp gave an overview of how AI-driven prediction is being applied to multi-cloud management: forecasting resource demand, placing workloads, trimming cost and catching failures before they page someone.

Set expectations first: this is a high-level survey of about fifteen minutes, closer to a strategy briefing than an engineering session. There are no demos or configs. What it offers is a tidy taxonomy of where prediction fits into cloud operations, plus a sensible adoption path.

## Three layers where prediction helps

Veda splits the topic into three areas.

**Resource management.** Dynamic scaling uses historical patterns and real-time metrics to forecast demand and resize ahead of a spike; automated provisioning deploys resources across environments in minutes instead of hours and removes configuration drift. He cites prediction accuracy up to 95% and cost reductions of 30 to 40% during low-utilisation periods.

**Optimisation.** Three jobs here: workload placement (weighing resource needs, network latency and performance metrics when deciding where things run), cost optimisation (spotting under-used assets and recommending instance or pricing changes), and security optimisation (behavioural analysis to flag threats early).

**Operations.** Predictive maintenance forecasts hardware failure, anomaly detection catches deviations from normal behaviour before they escalate, and automated remediation diagnoses and fixes known issues without a human in the loop.

The figures throughout are presented as industry outcomes, not measurements from a named Labcorp system, so read them as direction rather than benchmarks.

## The providers are already doing the plumbing

A short section maps the big three onto this: Amazon SageMaker for building and deploying models at scale, Azure's services spanning language, vision and automated ML, and Google Cloud's pre-trained models and custom AI tooling. His point is that the providers have lowered the barrier enough that teams without deep data science benches can start using predictive analytics.

The rest of the talk widens out to business implications (cost savings at the base, operational excellence above it, competitive advantage on top) and to sector examples in healthcare, transportation and manufacturing.

## Where to start

The closing advice is the most practical bit. Audit your current cloud estate first, including utilisation patterns and performance metrics. Map critical business processes to find the highest-impact automation targets. Benchmark AI-powered tooling against your own needs, then roll out in phases that start with quick wins. That ordering is right: a prediction model fed by an estate you have not measured will mostly predict your own blind spots.

## Who should watch

Managers and architects who want a vocabulary for AI in cloud operations and a sensible order of adoption. Practitioners after implementation detail (which signals feed the forecaster, how remediation is gated) will want to pair it with something more hands-on.

## Related Conf42 talks

- [Arun Pandiyan Perumal (Adobe) on managing multi-cloud complexity with SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Pandiyan_Perumal_managing_multi_cloud) at Conf42 Site Reliability Engineering (SRE) 2025.
- [Raghu Bhupatiraju (Expeditors) on predictive observability](https://www.conf42.com/DevOps_2026_Raghu_Bhupatiraju_predictive_analytics_outages) at Conf42 DevOps 2026.
- [Pradeep Gaddamidi (Evernote) on cost-effective cloud monitoring and logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) at Conf42 DevOps 2025.

[Watch Veda Swaroop Meduri's talk](https://www.conf42.com/Cloud_Native_2025_Veda_Swaroop_Meduri_predictive_analytics_management), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/nPelM5WCB9k).

## Watch the talk

[AI-Powered Predictive Analytics for Multi-Cloud Management](https://www.conf42.com/Cloud_Native_2025_Veda_Swaroop_Meduri_predictive_analytics_management) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
