# AI self-healing infrastructure and the SRE 3.0 job description

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/ai-self-healing-infrastructure-sre

In short: Vijaybhasker Pagidoju at Conf42 SRE 2025 on AI that detects, predicts and remediates failures, the risks it brings, and how the SRE role shifts as a result.

If your infrastructure can restart, drain and scale itself, what is left for the person holding the pager? In his keynote at Conf42 Site Reliability Engineering (SRE) 2025, Vijaybhasker Pagidoju, a Lead Site Reliability Engineer, argued that AI-driven self-healing is the next stage of SRE, and that it turns engineers from firefighters into the people who design, train and govern the systems that respond on their own.

He frames the history in three versions. SRE 1.0 was mostly manual: on-call, basic monitoring, reactive response, and the arrival of error budgets. SRE 2.0 brought infrastructure as code, scripted remediation, chaos engineering and the move from monitoring to observability. SRE 3.0, in his telling, is autonomous: predictive healing, with engineers architecting systems that respond themselves.

## Detect, predict, remediate, learn

The core of the talk is a four-stage loop. **Detection** watches logs, metrics and signals for anomalies a human would miss, like slowly building patterns that never quite break. **Prediction** trains models on historical data and live telemetry to forecast failures, sometimes days ahead. **Remediation** triggers corrective workflows without a human: restart a service, drain traffic from a failing node, scale a region. **Optimisation** feeds postmortem data back in to sharpen predictions and cut noise. Each stage builds on the one before, which is also a hint about rollout order: there is no point automating remediation for anomalies you can't yet detect reliably.

## The case studies, and how to read them

He walks through three examples. Netflix's ChAP (Chaos Automation Platform) uses risk models to choose where to inject faults instead of breaking things at random, which he summarises nicely as chaos with intent. Meta is described as migrating workloads off servers once a model is confident a failure is coming. Microsoft Azure is presented with big gains in noise reduction and auto-resolution. The talk quotes sizeable percentages and savings for each without citing sources on screen, so check the companies' own engineering write-ups before putting those numbers in a slide deck of your own.

## The risks get equal billing

The section on what can go wrong is the most useful part for practitioners. Explainability: AI remediation that acts like a black box creates accountability gaps exactly when an incident needs clarity. Human oversight: too little automation wastes the opportunity, too much creates over-reliance that fails at the edge cases. Security: an agent with infrastructure-level access is a new attack surface, and model poisoning is a real threat. Bias: a model trained on skewed history will give some systems worse reliability than others.

## Start small, keep humans in the loop

His timeline runs from today's assistive phase (anomaly detection and noise reduction) through auto-healing of known failure patterns in the next two to three years, towards AI-native platforms where SREs train models, review critical decisions and set governance. His bottom line: "AI doesn't replace us. It needs us." And his practical advice is the right one: pick your biggest pain point (observability, remediation or capacity) and start there, because "It's a force multiplier, not a substitute."

## Who should watch

SRE leads drafting an AIOps roadmap, and engineers who want a vocabulary for what self-healing actually involves. It is a vision keynote, not an implementation guide, so pair it with something hands-on.

## Related Conf42 talks

- [Nick Hodges on self-healing systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems) at Conf42 Chaos Engineering 2022.
- [Leonid Belkind on chaos engineering plus generic mitigations](https://www.conf42.com/Chaos_Engineering_2021_Leonid_Belkind_generic_mitigations_self_healing_systems) as a path to self-healing.
- [Yogesh Pugazhendhi Duraisamy Rajamani on self-healing streaming pipelines with Go and AI](https://www.conf42.com/Golang_2026_Yogesh_Pugazhendhi_Duraisamy_Rajamani_building_self_healing).

[Watch Vijaybhasker Pagidoju's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vijaybhasker_Pagidoju_selfhealing_infrastructure)

[Watch the talk on YouTube](https://youtu.be/C2eR1SedXDw).

## Watch the talk

[AI-Driven Self-Healing Infrastructure: The Next Evolution of SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vijaybhasker_Pagidoju_selfhealing_infrastructure) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
