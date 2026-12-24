# Running LLMs in Production Needs the Same SRE Playbook, Plus Traces

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/sre-playbook-for-llm-observability

In short: Ankush Sharma at Conf42 LLMs 2025 maps SLOs, metrics, logs, traces and runbooks onto large language models in production.

A language model in production is still a service: it has latency, an error rate, a capacity limit and somebody who gets paged. At Conf42 Large Language Models 2025, engineering leader Ankush Sharma, whose career runs from big tech to startups, gave a compact introduction to applying SRE practice and observability to LLM systems.

Set expectations correctly: this is a short primer, not a deep tooling session. It is useful precisely because it is short, and because it argues that you do not need a brand-new discipline to run models, just the existing one applied with care.

## What makes LLMs awkward to observe

Ankush named four problems. LLMs run on enormous data sets, which makes performance monitoring heavy. Their behaviour is dynamic and non-deterministic: the same input can produce different outputs. They are black boxes, so you cannot easily see why a response came out the way it did. And monitoring them needs infrastructure that scales with them. None of that makes the old pillars obsolete, but it changes what you log and what you alert on.

## A four-step implementation

The practical core of the talk is a step-by-step sequence:

1. **Define key metrics**: prediction latency, throughput and error rates.
2. **Add richer logging**: capture inputs, outputs and model behaviour, not just HTTP status codes.
3. **Use distributed tracing** to map end-to-end interactions and pinpoint where a request failed.
4. **Deploy real-time dashboards**, with Grafana as the example.

Step two is the one teams skip, and the one they regret skipping. When a user reports a bad answer, a 200 OK in the access log tells you precisely nothing.

## SRE responsibilities, translated

On the SRE side, Ankush mapped the familiar duties onto models: 24/7 availability through automated failover, runbooks for common incident scenarios, automatic scaling during high-demand periods, and toil reduction. He added one that matters more for ML systems than for most services: a feedback loop with the AI team, so model performance data from production flows back into iteration. SLIs, SLOs and error budgets frame all of it, with the usual goal of balancing reliability against speed.

## Case studies in brief

The case studies are sketches rather than war stories: monitoring response latency for an AI chatbot, keeping a healthcare AI within medical guidelines, and continuously tracking prediction accuracy for fraud detection in banking, where false positives cost real customers. Each one picks a different primary signal, which is a quiet lesson in itself: the right SLI depends on what failure means for that product.

He closed with reading recommendations, starting with Google's SRE book, free to read online.

## Who should watch

SREs who have just been handed an LLM-backed service, and ML engineers who have never written a runbook. If you already run OpenTelemetry traces through your model gateway, you can skip to the related talks for more depth.

## Related Conf42 talks

- Christine Yen of Honeycomb on [SRE and observability techniques for building on LLMs](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms) at Conf42 Incident Management 2023.
- Indika Wimalasuriya of Virtusa on [observability maturity for LLMs on AWS](https://www.conf42.com/Large_Language_Models_LLMs_2024_Indika_Wimalasuriya_aws_observability_maturity) at Conf42 LLMs 2024.
- Srinivas Pagadala Sekar of Karsun Solutions on [AI-powered observability with LLMs in cloud-native PaaS](https://www.conf42.com/Kube_Native_2025_Srinivas_Pagadala_Sekar_observability_llms_paas) at Conf42 Kube Native 2025.

[Watch Ankush Sharma's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Ankush_Sharma_observability_models_predictions)

[Watch the talk on YouTube](https://youtu.be/YgzqnyrThzw).

## Watch the talk

[Observability for Large Language Models](https://www.conf42.com/Large_Language_Models_LLMs_2025_Ankush_Sharma_observability_models_predictions) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
