# AI-driven SRE, briefly: predict the outage, skip the page

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/ai-driven-sre-predict-before-pages

In short: Sidhartha Velishala of Humana at Conf42 SRE 2025 gives a short intro to AI-driven SRE via anomaly detection, predictive maintenance and forecasting.

Most on-call pain comes from finding out about a problem at the same moment as your users. At Conf42 SRE 2025, Sidhartha Velishala, Technical SME at Humana, gives a compact introduction to AI-driven SRE: machine learning that watches metrics and logs, spots the pattern before the outage, and turns firefighting into scheduled work. His one-line version: "It's going from putting fires out to building systems that do not catch fire in the first place."

The talk is listed as "SRE and Healthcare Data Compliance: Balancing Security and Reliability". The session as recorded is a short, general overview of AI in SRE practice, without a healthcare or compliance angle, so treat it as a primer.

## Reactive ops doesn't scale

Sidhartha starts with the situation every SRE knows: things break out of nowhere, alerts don't make sense, root cause analysis takes forever, and the team is always playing catch-up. His point is less about tooling than about fatigue. Working that way is stressful, tiring and, as he puts it, it doesn't scale.

AI-driven SRE in his definition is the usual SRE toolkit (monitoring, alerting, reliability work) combined with machine learning for anomaly detection and forecasting. The system learns what normal looks like and gives you a heads-up when a familiar bad pattern starts to form, before users notice.

## Three techniques carry most of the value

The middle of the talk names the three building blocks:

- **Anomaly detection.** Watching thousands of metrics and logs at once and collapsing them into one clear signal, instead of a hundred alerts that all describe the same symptom. This is the part that attacks alert noise directly.
- **Predictive maintenance.** Using history and behaviour to estimate when a component is about to fail, with remaining useful life estimation and condition-based monitoring, so a disk or a misbehaving server gets replaced in a maintenance window you chose rather than one the outage chose.
- **Demand forecasting.** Reading past usage, traffic patterns and seasonality such as holiday spikes, so capacity is planned ahead and you neither under-provision and fall over nor over-provision and pay for idle machines.

Put together, he argues, you get more uptime, fewer outages and a calmer rota. The best outcome is the one customers never see: they don't know there was almost a problem.

## One case study, one number

He backs the pitch with a single story from a tech company he worked with. The team trained models to spot problems early, built dashboards and gave engineers more visibility. He reports that downtime dropped by over 60% in eight months, with fewer late-night incidents. The talk doesn't go into which models, which signals or how false positives were handled, so take it as a direction rather than a recipe.

He closes with where the field is heading: faster anomaly detection, better predictions, self-healing infrastructure, and systems that help keep SLOs on track automatically.

## Who should watch

Engineers and managers new to the idea of applying ML to operations who want the vocabulary in under ten minutes: anomaly detection, remaining useful life, condition-based monitoring, forecasting. Experienced SREs already running AIOps tooling won't find new techniques here, and anyone who came for healthcare data compliance should look elsewhere; the related talks below go deeper on prediction in production.

## Related Conf42 talks

- [Predictive Observability: Prevent Supply Chain Outages Before They Break Your Production](https://www.conf42.com/DevOps_2026_Raghu_Bhupatiraju_predictive_analytics_outages) by Raghu Bhupatiraju at Conf42 DevOps 2026.
- [AI-Powered Predictive Analytics for Multi-Cloud Management](https://www.conf42.com/Cloud_Native_2025_Veda_Swaroop_Meduri_predictive_analytics_management) by Veda Swaroop Meduri at Conf42 Cloud Native 2025.
- [Autonomous Cloud Infrastructure with Go: Building Self-Healing Systems](https://www.conf42.com/Golang_2026_Sudhakar_Pallaprolu_autonomous_cloud_infrastructure) by Sudhakar Pallaprolu at Conf42 Golang 2026.

[Watch Sidhartha Velishala's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sidhartha_Velishala_sre_healthcare_data) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/1j_byywYEGo).

## Watch the talk

[SRE and Healthcare Data Compliance: Balancing Security and Reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sidhartha_Velishala_sre_healthcare_data) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
