# More observability data can mean fewer answers

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/observability-uncertainty-in-space-and-time

In short: Mahesh Venkataraman (Accenture) at Conf42 Chaos Engineering 2021 on treating failure prognosis and diagnosis as a spatio-temporal-causal problem

Every observability tool promises more data, and more data is exactly the problem. Mahesh Venkataraman, Managing Director at Accenture, argued at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Mahesh_Venkataraman_spatio_temporal_causal_uncertainty_observability) that the job of observability is two decisions, predicting failures and explaining them, and that both are best modelled as uncertainty spread across time, across architecture layers and along causal chains.

"The more data you have, the less insights you can discover due to noise and nondeterminism," Venkataraman said at Conf42 Chaos Engineering 2021.

Honest scope: this is a short, conceptual talk. It proposes an approach and names the techniques; it doesn't show an implementation or results.

## What is observability actually for?

The textbook definition is how well you can infer a system's internal state from its outputs. Venkataraman makes it practical with two objectives. Diagnosis infers the cause from the effects after a failure. Prognosis gives early warning of a failure that is coming, from current behaviour and likely failure pathways. Combined with chaos engineering, the experiments inject the conditions and observability is meant to make the results interpretable and actionable.

In practice, he says, dashboards and logs produce a data deluge and a decision dilemma. The signal-to-noise ratio is low because many systems interact, reconciling and correlating their data is hard, and third-party components make it worse.

## Why is the timing of an alert a trade-off?

After a fault or anomaly, events can go three ways: it leads to a failure, it's transient and fades, or it was never a fault at all. Deciding which, and when, is the uncertainty. Decide early, long before the expected failure, and you get more false alarms and alert fatigue. Decide late, close to the failure, and the warning is probably too late to act on. The longer the causal chain between the original cause and the later effect, the more uncertain the call.

There's space as well as time. If CPU and memory spike alongside other events, will a service fail at the end of a long chain, and where: which layer, which component, when?

## Can't data analysis just find the cause?

Not on its own, he argues. Cause, correlation, consequence, confounder and coincidence are easy to mix up, and a failure is rarely one chain of events; it is a network of conditions. He calls the assumption that analysis alone will settle causality a common underestimate.

His inspiration comes from fields that already model problems in space and time: city traffic, weather, epidemiology, social networks, and cancer prognosis, where doctors reason about where a tumour started and how it spread.

## What does the proposed approach look like?

Data from the system under normal conditions and under fault injection goes into a spatio-temporal-causal database. On top sits a mix of techniques: statistics, time-series analysis, association rules, Bayesian networks, Markov models, pattern recognition and cluster analysis, all applied in both time and space. A knowledge graph adds qualitative reasoning from text outputs such as logs, which matter for causal chain analysis.

The output is recommendations, not verdicts: likely fault pathways, anomaly alerts, imminent failures and time to failure, event correlation and recovery suggestions. He's explicit that the engine should complement human experts, not replace them, and that aiming for 100% automation is the wrong goal.

## Who should watch

SREs and observability leads drowning in dashboards who want a vocabulary for why their alerts are either early and noisy or late and useless. It's a short framework talk, so pair it with something hands-on.

## Related Conf42 talks

- Narmatha Bala on [observability practices that build confidence](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices) at Conf42 Chaos Engineering 2022.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).
- Quintessence Anx on [sensory-friendly monitoring](https://www.conf42.com/Chaos_Engineering_2021_Quintessence_Anx_monitoring_sensory_friendly) at the same event.

[Watch Mahesh Venkataraman's talk](https://www.conf42.com/Chaos_Engineering_2021_Mahesh_Venkataraman_spatio_temporal_causal_uncertainty_observability)

[Watch the talk on YouTube](https://youtu.be/QrdhysXUiJQ).

## Watch the talk

[Taming the spatio-temporal-causal uncertainty in Chaos Engineering and Observability](https://www.conf42.com/Chaos_Engineering_2021_Mahesh_Venkataraman_spatio_temporal_causal_uncertainty_observability) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
