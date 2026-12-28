# Lean Observability: stop storing telemetry nobody needs

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Nikola Petkovic](https://www.conf42.com/speaker_Nikola_Petkovic) (Founder @ LeanSignal), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Nikola_Petkovic_observability_telemetry_lean

## Abstract

Most observability setups work like a factory that produces on forecast: everything the systems emit is shipped to a backend and stored, and its value is judged later, usually when the invoice arrives. A cost-cutting round follows, the bill drops, and then it climbs again with every new service. I call this loop the Observability Pain Cycle.

Manufacturing had the same problem and solved it decades ago with lean: nothing is produced until someone downstream asks for it. **Lean Observability** applies this to telemetry. The collector next to your workloads receives everything and forwards nothing by default. A dashboard panel, an alert rule or an explicit rule declares a *demand*, and only demanded metrics, logs and traces leave the source and are stored.

In this talk I will:

- map the five lean principles onto an observability pipeline and show at which stages undemanded telemetry is paid for (egress, ingestion, storage, queries)
- answer the usual objection, "you never know which signal the next incident will need", with a short full-fidelity buffer at the source
- show the loop end to end in LeanSignal, a platform built on OpenTelemetry that implements the model: declare a demand, watch the filter at the source follow within seconds, then retire the demand and see its telemetry stop flowing
- explain why this matters more now that AI agents both produce and consume telemetry

You will leave with a test for your own setup, whatever tools you run: for every stored signal, can you name the need it serves?

## How to cite this talk

Nikola Petkovic, "Lean Observability: stop storing telemetry nobody needs", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Nikola_Petkovic_observability_telemetry_lean
