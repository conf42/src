# A field guide to where AI fits in an SRE's week

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/where-ai-fits-the-sre-workflow

In short: Asutosh Mourya (Trilitech) at Conf42 SRE 2024 on mapping AI tools onto five SRE jobs, from alert filtering to toil, and the six reasons adoption stalls

If you have been asked to add AI to your SRE practice and don't know where to start, Asutosh Mourya, in engineering management at Trilitech, gives you the map at Conf42 SRE 2024. His short talk takes five things SREs do every week (alerting, anomaly detection, incident analysis, capacity planning and toil) and names the technique and the tools that apply to each, then lists what makes adoption fail.

It is a survey, not a war story. There are no before-and-after numbers and no demo. What you get is a well-organised checklist you can hold your own stack against in under half an hour.

## What is the SRE job AI is supposed to help with?

He starts from the classic definition: reliability, scalability, performance and response time, at lower cost. Asutosh Mourya said at Conf42 SRE 2024: "A good SRE generally automates themselves out of a job". AI, in this framing, is the next layer of that automation, not a replacement for the engineer.

## Train on your own past incidents to cut alert noise

The first and most practical idea is supervised learning on historical incident data. A model that has seen which alerts turned into real incidents can learn to tell genuine alerts from false ones and to estimate severity from patterns that correlate with major disruptions. Fewer pages, and the loud ones are the right ones.

Next to that sit dynamic thresholds. Static thresholds flood you at peak load and miss early warning signs in quiet periods. A forecasting model that predicts load lets alert sensitivity move with it. His example of the next step: an AI system notices a service's response time climbing and triggers auto-scaling or a restart without waiting for a human. Grafana's dynamic alerting and metric forecasts are his tool of choice here.

## Anomaly detection starts with boring statistics

Before any machine learning, establish a baseline with plain statistics (mean, median and friends) and flag numeric outliers. Only then reach for heavier tools: principal component analysis to reduce high-dimensional metrics to the variations that matter, and DBSCAN clustering to group similar behaviour and isolate the points that belong to no cluster. The tools he lists are the Splunk Machine Learning Toolkit, Grafana Machine Learning outlier detection, Davis AI in Dynatrace and Datadog's Bits AI.

The order is the useful part. Teams that skip the baseline end up with a clever model nobody can explain at 3am.

## GenAI earns its keep during the incident

Generative AI shows up where humans are slowest under pressure: reading. Models that condense logs, metrics and user reports into a short incident summary help a team grasp scope and impact quickly, and the same summaries feed post-mortems and keep stakeholders informed. He points to Amazon DevOps Guru for automated root cause analysis and Grafana's Incident auto-summary for the write-up.

## Capacity planning and toil

For capacity, he describes machine-learning-assisted performance and capacity planning: combine ML with load testing, simulate load scenarios from past performance data and see where capacity runs out before production does. Seasonal spikes and promotions are the obvious use. Splunk's ML toolkit, Dynatrace baselining and Datadog's predictive monitoring all cover parts of it.

For toil: Pulumi's AI assistant for infrastructure as code, Mabl and Testim for tests that maintain themselves as the application changes, and Sonar and CodeClimate in CI to stop technical debt piling up.

## Why do AI rollouts in SRE stall?

The closing section is the one to bookmark. His list of blockers: missing skills on the team, poor data quality, resistance to change, integration with existing systems, high costs, and compliance and security concerns. The remedies are unglamorous and correct: train people, fix data governance first, roll out gradually, pick tools with flexible APIs, and calculate ROI before buying. Start small and scale the spend as the value shows up.

## Who should watch

SRE leads who need a structured overview to plan an AI roadmap, or to sanity-check a vendor pitch against the categories that matter. Engineers who already run anomaly detection in production will find it introductory.

## Related Conf42 talks

- Birol Yildiz on [cutting alert noise with AIOps](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- Mandi Walls on [tackling alert fatigue](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue) at Conf42 SRE 2025.
- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) at Conf42 DevSecOps 2024.

[Watch Asutosh Mourya's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Asutosh_Mourya_futureproofing_integrating_resilience)

[Watch the talk on YouTube](https://youtu.be/ULbguBen10E).

## Watch the talk

[Future-Proofing SRE: Integrating AI for Resilience and Efficiency](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Asutosh_Mourya_futureproofing_integrating_resilience) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
