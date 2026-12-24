# Monitoring AI in production: watch what goes in and what comes out

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/monitoring-ai-models-data-and-concept-drift

In short: Muddassar Sharif of Virtuans.ai at Conf42 Chaos Engineering 2025 on data drift, concept drift and alerting for ML models and LLM apps in production.

Every AI system in production is a bet that tomorrow's inputs look like yesterday's. At Conf42 Chaos Engineering 2025, [Muddassar Sharif](https://www.conf42.com/Chaos_Engineering_2025_Muddassar_Sharif_ai_model_systems), Co-Founder and CTO of Virtuans.ai, boiled model monitoring down to two buckets: track the data going into the model, track the predictions coming out, and alert when either drifts past a threshold your business can live with.

It's a high-level talk aimed as much at engineering managers and executives as at ML engineers. Sharif says up front that he skips the maths of drift metrics; the value is the mental model and the LLM-specific examples.

## Start from the KPI, not the tool

Monitoring begins at design time. You decide how the system should behave and which KPIs prove it, then check whether production meets them. His examples: a bank's card-fraud classifier is judged on how well it separates fraudulent from legitimate transactions; an LLM answering customer-support tickets is judged first on whether it gives accurate information. Everything else is a sub-KPI hanging off that main one.

## Two kinds of drift, one goal

The core of the talk is the input/output split that he says has held for the last decade of ML practice:

- **Data drift**: the inputs change. His LLM example is a support agent built for refund and change-of-address tickets that starts receiving complaints about product quality instead. Same model, different world.
- **Concept or prediction drift**: the outputs change. A model that always predicted above 50 now predicts between 30 and 60, or an LLM that averaged a few hundred output tokens suddenly doubles its answer length.

For LLM systems he adds concrete signals: the topic mix of incoming queries, the sentiment of incoming tickets, hallucination rates, and token counts on the output side. Each one is cheap to track and each one tells you something changed before a customer does.

The end goal goes beyond a dashboard: a system that detects the anomaly and triggers a fix, whether that's retraining a classical model or revising the prompt in an LLM pipeline.

## How much drift can you afford?

The best section is about thresholds, because there is no universal number. In healthcare or finance, regulation and the cost of a wrong answer keep the tolerance tight. In retail demand forecasting, teams already overstock as a buffer, so they can absorb a large swing in predictions without much pain. Sharif's point: the threshold is a business decision, and the monitoring system just enforces it.

## The tools he mentions

For LLM apps he mentions LangSmith as widely used, plus an evaluation platform he runs in his own companies; both log every inference so you can track token changes and build custom evaluations such as hallucination checks. For classical ML, he points to Evidently AI, the open-source library many teams use for drift reports.

The abstract pitches this through a chaos engineering lens (simulating failures to stress-test alerts); in the recording the focus is the monitoring design itself. That's still the right foundation, since you can't chaos-test an alert you never defined.

## Who should watch

Engineering managers putting their first LLM feature into production, and data scientists who need to explain drift to stakeholders. Experienced MLOps engineers will know the concepts and may want something with more statistics in it.

## Related Conf42 talks

- [Observability for Large Language Models](https://www.conf42.com/Large_Language_Models_LLMs_2025_Ankush_Sharma_observability_models_predictions) by Ankush Sharma at Conf42 Large Language Models 2025.
- [How to evaluate your Evals?](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals) by Hilik Paz at Conf42 Large Language Models 2025, for when the hallucination check itself needs checking.

[Watch Muddassar Sharif's talk](https://www.conf42.com/Chaos_Engineering_2025_Muddassar_Sharif_ai_model_systems) or the [YouTube recording](https://youtu.be/6nGzSs1lxYY).

## Watch the talk

[AI Model Monitoring: Building Reliable Alert Systems](https://www.conf42.com/Chaos_Engineering_2025_Muddassar_Sharif_ai_model_systems) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
