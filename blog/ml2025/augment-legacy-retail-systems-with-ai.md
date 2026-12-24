# Augment the legacy retail system instead of ripping it out

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/augment-legacy-retail-systems-with-ai

In short: Rajkumar Chindanuru of Tailored Brands presents at Conf42 Machine Learning 2025 a framework for layering AI onto legacy retail systems instead of replacing them.

The 15-year-old merchandising system that everyone wants to replace is also the only place that knows how the business actually works. At Conf42 Machine Learning 2025, Rajkumar Chindanuru, Senior Software Engineer at Tailored Brands with around 20 years of legacy modernisation work behind him, argued for keeping that system and wrapping AI capabilities around it, and showed a grocery chain case study where that beat the rip-and-replace estimate by a wide margin.

## Why the usual playbooks disappoint

Chindanuru starts with the numbers that make retail CIOs wince. Citing research and his own survey, he says around 70% of major retailers still run on systems more than 20 years old, 70 to 80% of IT budgets go to maintaining them, and only 20 to 25% of the data they hold feeds decisions.

He then names three failure modes of conventional modernisation. Rip-and-replace carries high risk because mission-critical business logic can get lost in translation. Lift-and-shift produces migration without transformation, a legacy system on newer hardware. And phased rewrites without a clear vision drift into incremental improvements that never add up to an integrated picture.

## Four layers on top of the old core

His Cognitive Retail Transformation framework adds four layers to the existing system rather than rebuilding it:

1. **Cognitive layer integration**: pull data out of the legacy system through APIs and streams so it can be processed at all.
2. **Predictive analytics**: run machine learning on that data for forecasting and decision support.
3. **Hyper-personalisation**: use the results to tailor how the business reaches and converts customers.
4. **Intelligent process automation**: automate the processes the new insights show can be refined, without re-engineering the core.

The rollout runs in phases: a cognitive foundation (data pipelines and core infrastructure), intelligent augmentation (wiring predictions into operational systems), and autonomous optimisation (closed-loop systems that tune themselves). The abstract adds a fourth phase, continuous learning, and the talk returns to that idea when describing how predictive accuracy improves over time.

## The grocery chain numbers

The case study is a regional grocery chain with a 15-year-old merchandising management system and the usual problems: out-of-stocks, overstock and promotions of uncertain value. Chindanuru reports an implementation cost of about $3.2 million, roughly 0.4% of the retailer's annual revenue, against an estimated $12 to 15 million for a conventional replacement. First-year benefits came to about $5.8 million, a 181% return on investment, with positive ROI inside eight months. He breaks that down into about $3.5 million from inventory (lower carrying costs, less shrinkage, better availability), $1.2 million from marketing and promotion efficiency, and $1.1 million from operational efficiency.

Whatever you think of the exact figures, the comparison is the argument: same business outcome, a fraction of the risk, and the institutional knowledge in the old system survives.

## The risks he does not skip

Chindanuru is clear that augmentation brings its own problems. Poor data quality produces poor predictions. Integrating AI platforms with legacy systems adds complexity. Skills are scarce in a fast-moving field. Change management is needed because people's workflows change. And technical debt accumulates when the AI layer is added without architectural discipline. His mitigations follow directly: clear architecture standards, data governance with master data management, a talent strategy (build or hire), and change management as a first-class workstream.

## Who should watch

Enterprise architects and engineering managers in retail or any industry sitting on a decades-old system of record. It is a strategy talk with a case study, not a code walkthrough, and it pairs well with Chindanuru's own talk on legacy modernisation strategies at Conf42 Golang 2025.

## Related Conf42 talks

- Rajkumar Chindanuru on [strategies and trends for modernising legacy applications](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies).
- Asif Mehboob on [modernising legacy systems with .NET and microservices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Asif_Mehboob_revolutionizing_legacy_systems).
- Anandakumar Kumaravelu on [AI-driven personalisation for customer retention](https://www.conf42.com/Incident_Management_2024_Anandakumar_Kumaravelu_4_ai_retention_personalization).

[Watch Rajkumar Chindanuru's talk](https://www.conf42.com/Machine_Learning_2025_Rajkumar_Chindanuru_modernization_legacy_decisions)

[Watch the talk on YouTube](https://youtu.be/luFtLO7R6hk).

## Watch the talk

[AI-Powered Cognitive Retail Transformation: Enhancing Legacy Systems & Customer Engagement](https://www.conf42.com/Machine_Learning_2025_Rajkumar_Chindanuru_modernization_legacy_decisions) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
