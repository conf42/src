# Predictive network maintenance should tolerate misses, not false alarms

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/predictive-networks-hate-false-positives

In short: Akshat Kapoor (Alcatel-Lucent Enterprise) at Conf42 Prompt Engineering 2024 on building ML models that predict network faults, and why false positives hurt most.

Networks have been fixed the same way since the early internet: something breaks, you detect it, you reroute. At Conf42 Prompt Engineering 2024, [Akshat Kapoor](https://www.conf42.com/Prompt_Engineering_2024_Akshat_Kapoor_predictive_network_failures), Director of Product Line Management at Alcatel-Lucent Enterprise, laid out how to build a model that predicts network failures instead, and made one counter-intuitive call: tune it to accept missed faults before you accept false alarms.

Despite the event name, this isn't a prompting talk. It's a clear, practical overview of machine learning for network operations.

## What actually breaks networks?

He opens with the failure mix from a study he cites: link failures (a fibre cut or a misconfigured link) at about 32%, operating system failures and software bugs around 18%, human misconfiguration another 18%, then hardware reaching end of life, and cyber attacks. The price tag is the Gartner figure of $5,600 per minute of downtime, and for telecom operators globally the annual cost can exceed $60 billion.

The case study is the 2022 Rogers outage in Canada: a day-long outage that left about 12 million people, a quarter of the population, without internet, emergency and payment services included. The root cause, a software update that took the routers down, took far too long to find. Then there are the wholesale SLAs: every extra minute of downtime is money owed to the smaller networks riding on the big operator.

## Why isn't reactive good enough any more?

Two reasons. Gray failures: a path that is technically up but can't meet the quality-of-experience requirements still looks healthy to reactive routing, so traffic keeps going down it and users get jittery video. And complexity: IoT devices onboarding every day, multi-cloud, and OT networks (factory automation, train networks) merging with IT networks. Reactive systems also have, in his words, "zero ability to learn from the faults or errors that have happened in a network."

He cites studies putting predictive fault detection accuracy at up to 95%.

## How do you build a fault-prediction model?

The steps are the familiar ML pipeline, with the network-specific choices spelled out:

- **Define the problem first.** Gray faults or black faults (a total link outage)? Hardware or software? Short-term forecasting within a month, or a longer horizon?
- **Collect data.** Historical fault records with the network state at the time (public datasets exist, but mostly outdated), plus real-time monitoring from routers, switches, servers and applications: packet logs, alarms, flow telemetry, packet traces, device configuration, topology.
- **Engineer features against the KPI.** For fault detection that means alarms, packet loss spikes, jitter, packet errors, latency and degrading user experience, plus seasonality.
- **Train.** A 70/30 train/test split with spatial and temporal diversity. No single best algorithm, but long short-term memory networks, decision trees and random forests cover most use cases. Supervised learning on labelled faults, unsupervised for unusual patterns, and usually a hybrid wins.

## Why minimise false positives?

Because a predicted failure that never happens still triggers action, such as rerouting traffic that was fine. Every forecaster makes errors, so you choose which ones. "In short, accept imperfections," Akshat Kapoor said at Conf42 Prompt Engineering 2024: aim for minimum or zero false positives, even if that means not catching every fault.

That works because predictive and reactive aren't rivals. Reactive mechanisms still catch what the model misses or gets wrong; if traffic is rerouted in anticipation of a fault, the networking gear can detect the bad prediction and revert to the original route.

## What's the payoff?

He quotes studies showing predictive maintenance reduces downtime by about 50% and cuts maintenance costs by around 30 to 40% in some cases, with root-cause hints that let teams fix the underlying issue rather than the symptom. The hard parts are messy, inconsistent data, knowing which features actually correlate with faults, picking a technique per problem, and getting models to learn across networks that are not built uniformly. Further out he sees autonomic self-healing networks reacting to faults in seconds.

## Who should watch

Network engineers and SREs who own infrastructure and want a structured way to think about ML for fault prediction. There is no demo or code, and the numbers come from cited studies rather than his own deployments, but the problem-definition checklist and the false-positive argument are worth the time.

## Related Conf42 talks

- [Nagarjuna Malladi](https://www.conf42.com/Prompt_Engineering_2024_Nagarjuna_Malladi_reliability_engineering_promptengineering) of Oracle on prompt engineering for reliability engineering, from the same event.
- [Ravitej Veeramachaneni](https://www.conf42.com/Prompt_Engineering_2024_Ravitej_Veeramachaneni_performance_ai_it) of Oracle on AI for IT performance.
- [Hari Yerramsetty](https://www.conf42.com/Prompt_Engineering_2024_Hari_Yerramsetty_cloud_efficiency_promptengineering) of Flexport on cloud efficiency.

[Watch the talk on YouTube](https://youtu.be/XcU30sOUymw).

## Watch the talk

[Predictive Network Maintenance: How AI Forecasts System Failures](https://www.conf42.com/Prompt_Engineering_2024_Akshat_Kapoor_predictive_network_failures) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
