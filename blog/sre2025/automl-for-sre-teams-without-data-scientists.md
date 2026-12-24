# AutoML for SRE teams that do not have a data scientist on call

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/automl-for-sre-teams-without-data-scientists

In short: Swapna Anugu at Conf42 SRE 2025 on using AutoML for incident prediction, alert tuning and capacity planning, with a pilot-first rollout plan.

Most SRE teams have years of metrics and logs and nobody with time to train a model on them. Swapna Anugu's pitch at Conf42 SRE 2025 is that AutoML closes that gap. Anugu, a cloud architect, lead data engineer and data scientist at Manasi Information Technologies, explains how automated machine learning turns operational data into predictions about failures, noisy alerts and capacity, and lays out a pilot-first path for adopting it.

## The pipeline you no longer hand-build

The core contrast is with traditional ML. There, someone works through data exploration, preparation, feature engineering, model selection, training, hyperparameter tuning and evaluation by hand. With AutoML, you supply the data and the target metric, optionally a time or cost budget, and the platform tries algorithms and parameters, evaluates them on train and test splits, and returns a ranked list with accuracy scores. You pick the winner. If you know which features or algorithms you want, you can pin them; if not, the platform proposes them.

Anugu names Azure AutoML plus the Google Cloud and AWS equivalents as the main platforms, and says they work in broadly similar ways, so the choice usually follows your existing cloud.

## Five places it earns its keep

The SRE use cases she lists:

- **Incident prediction**: spot server failures or traffic and error spikes in advance.
- **Root cause analysis**: correlate metrics, log patterns and recurring events so the fix is found faster.
- **Capacity planning**: forecast surges and overloads, scale ahead of them and scale down when demand drops, which is where cloud money is saved.
- **Automated alert tuning**: learn which alerts are real and which are noise, so engineers only see the meaningful ones.
- **Self-healing**: rules that, for example, restart a service once a threshold is reached, without a human.

She also walks through domain examples: market-hours load in financial services, Black Friday spikes and failed payments in e-commerce, IoT device and patient record systems in healthcare, and outage detection and bandwidth forecasting in telecom.

## Pilot it next to the humans

The rollout plan is sensible and conservative. Assess your SRE maturity and document current processes, prepare monitoring data with quality baselines and labels for supervised learning, choose a platform, then run a modest pilot and compare automated results with manual ones before scaling. She quotes outcome figures for organisations that have done this, including a 91% alert accuracy rate and detection time down 68%, without detail on where they come from.

The challenges section is the most practical part. Inconsistent monitoring data needs validation pipelines before it reaches a model. SRE teams are reluctant to trust automated decisions, so start with non-critical systems and run side-by-side comparisons. Integration with existing monitoring tools is messy, so use standard APIs and loosely coupled integration points.

## Who should watch

SRE leads curious whether AutoML could take some prediction work off their plate, and teams that already store good telemetry but have no ML engineers. It is a conceptual walkthrough with no live demo or platform screens. Her conclusion is the right frame: AutoML does not replace SRE, it takes over routine analysis so engineers can focus on the strategic work.

## Related Conf42 talks

- Suresh Kumar Maddala on [AutoML in the enterprise](https://www.conf42.com/Machine_Learning_2025_Suresh_Kumar_Maddala_enterprise_automl) at Conf42 Machine Learning 2025.
- Indika Wimalasuriya on [AIOps for maintenance on AWS](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance).
- Savi Grover on [turning alerts into answers](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_Savi_Grover_alerts_answers_modern).

[Watch Swapna Anugu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Swapna_Anugu_reliability_scale_how)

[Watch the talk on YouTube](https://youtu.be/LTMRLjQ_q_A).

## Watch the talk

[Reliability at Scale: How AutoML is Transforming Enterprise SRE Practices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Swapna_Anugu_reliability_scale_how) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
