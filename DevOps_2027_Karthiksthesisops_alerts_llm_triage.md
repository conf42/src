# From 99 Alerts to 3: An LLM Triage Layer for On-Call Without the Hallucination Risk

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Karthiksthesis-ops](https://www.conf42.com/speaker_Karthiksthesisops) (Sr Computer Scientist 5.5 @ Adobe), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Karthiksthesisops_alerts_llm_triage

## Abstract

Every on-call engineer knows the pattern: the models are seasonality-aware, the thresholds are tuned, and the alert channel is still flooded. Low-volume series fire on trivial moves (1 order to 9 is an 800 percent spike), while a real outage in a high-volume series hides inside a small percentage.

This talk shows how to add an AI triage stage to an alerting pipeline without handing control to the model:

- Deterministic detection first: Prophet and a median-based z-score, followed by volume-aware gates (for example, a minimum mean of 50 and a minimum change of 20 per workflow series).
- Auto-resolution from history: Scheduled jobs close anomalies that match patterns operators already labeled as regular traffic or a known release.
- LLM at the alert channel: A low-cost model follows per-workflow instructions through retrieval or a LangGraph agent graph, returns structured output, and routes to a human when uncertain.
- One-click labels: Every operator decision feeds back into the resolver.

In production, about 24,000 anomalies were closed in five days without paging anyone. In one run, 99 candidates were reduced to 3 surfaced alerts, while a drop of about 107,000 in a renewal metric still went out as critical. Attendees leave with a blueprint for quieter on-call and a path toward automated remediation using known workflow definitions.

## How to cite this talk

Karthiksthesis-ops, "From 99 Alerts to 3: An LLM Triage Layer for On-Call Without the Hallucination Risk", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Karthiksthesisops_alerts_llm_triage
