# Conf42 Observability 2024: OpenTelemetry pipelines, telemetry bills and 3am logs

Conf42 Blog, 2024-06-14. https://www.conf42.com/blog/obs2024/observability-2024-roundup-otel-cost-and-3am

In short: The Conf42 Observability 2024 roundup: 22 sessions on the OpenTelemetry Collector, where metrics should live, actionable alerts, AI on both ends and data centres.

[Conf42 Observability 2024](https://www.conf42.com/obs2024) went out on June 13 with 22 sessions, and two questions ran under most of them. How do you collect telemetry once, in a vendor-neutral way, and send it anywhere? And how do you stop paying for data nobody queries while still having the signal you need at 3am? The OpenTelemetry talks answered the first; a cluster of talks from Netdata, VictoriaMetrics, Scarf and others argued about the second. Around them sat practical sessions on logs, alerts and event-driven systems, plus a strand on AI that looked both ways: AI helping observability, and observability for AI.

The day included a panel discussion where practitioners compared how they got into observability, why incident skills are so hard to teach, and why they expect the field to keep moving towards tracing. The [panel recording](https://www.conf42.com/Observability_2024__panel_discussion) is a good place to start the day's playlist.

## OpenTelemetry, from the first span to the Collector

[Zameer Fouzan](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) of New Relic gave the beginner's version: traces, metrics and logs wired into a Koa app with a wrapper file and automatic instrumentation, then sent through the OpenTelemetry Collector. [Steve Flanders and Curtis Robert](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration) of Splunk took the Collector itself apart, with live demos of receivers, processors, exporters and pipelines, from host metrics to the OpenTelemetry demo app. If your Collector config is a YAML file copied from three blog posts, this is the talk.

[Justin Scherer and Justin Snyder](https://www.conf42.com/Observability_2024_Justin_Scherer_Justin_Snyder_restifying_traces_tracing) of Northwestern Mutual pushed tracing past application code. Their REST service turns CI jobs and human steps in a process into OpenTelemetry traces, so legacy systems and manual work show up in the same backend as everything else.

## Where should the data live, and who pays for it?

Netdata brought two talks with one argument. [Costa Tsaousis](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges) described a distributed design that collects everything per second and queries it where it lives, because most metrics are never queried at all. [Shyam Sreevalsan](https://www.conf42.com/Observability_2024_Shyam_Sreevalsan_decentralized_monitoring_matters) listed the sins of centralised monitoring, where cost and fidelity rise together, and why the data should stay on the node.

[Roman Khavronenko](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql) of VictoriaMetrics showed how to measure what a PromQL or MetricsQL expression really costs, by the series and samples it selects, and why subqueries are the most expensive thing you can write. [Swapnil Kulkarni](https://www.conf42.com/Observability_2024_Swapnil_Kulkarni_observability_what_be) of Kloudfuse argued that a unified, context-rich store for all signals is what makes forecasting and dynamic alerts possible. [Michael Levan](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability) installed both kube-prometheus and Datadog on EKS and made the honest point that open-source monitoring is never actually free, you just pay in a different currency.

[Avi Press](https://www.conf42.com/Observability_2024_Avi_Press_billion_downloads_learnings) of Scarf brought the strangest dataset of the day: what a billion open-source downloads reveal. Around 100 downloads per user, a large share of them from automated systems, and most users never download a second version, which says a lot about how rarely anyone upgrades.

## Signals that help at 3am

[Shyamkumar Kalariya](https://www.conf42.com/Observability_2024_Shyamkumar_Kalariya_logs_3AM) of Zenduty covered the logging mistakes that hide incidents and the structured logs with trace IDs that don't. [Leonid Yankulin](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) of Google designed alerts around when, what and how to alert, then automated the response through Pub/Sub on Google Cloud. [Divine Odazie](https://www.conf42.com/Observability_2024_Divine_Odazie_metrics_tsunami_troubleshooting) of Severalnines swapped a tsunami of database graphs for advisors, alarms and auto-recovery in ClusterControl, and [Srijan Rastogi](https://www.conf42.com/Observability_2024_Srijan_Rastogi_smooth_unlock_sailing) of gofr.dev showed the GoFr framework giving Go services metrics, logs and tracing by default.

On AWS, [Urmila Raju](https://www.conf42.com/Observability_2024_Urmila_Raju_modern_event_applications) started event-driven observability from business SLAs before reaching for CloudWatch and X-Ray, and [Indika Wimalasuriya](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws) of Virtusa mapped log, metric and trace anti-patterns to AWS services, with the missing plan as the worst of them. [Preetham Vemasani](https://www.conf42.com/Observability_2024_Preetham_Vemasani_dynamic_resource_allocation) of Uber compared predictive and reactive autoscaling and the thresholds that keep it cheap.

## AI on both sides of the dashboard

[Omotayo Alimi](https://www.conf42.com/Observability_2024_Omotayo_Alimi_machine_frontier_systems) of Ceedees Investments covered observability for ML systems: data drift, performance degradation, hallucinations, and explanation tools like SHAP and Grad-CAM. [Pratik Thantharate](https://www.conf42.com/Observability_2024_Pratik_Thantharate_secure_observable_devops) of Paycor went the other way, using AI and ML for threat detection and monitoring in DevSecOps. [Satyanand Kale and Gayathri Shivaraj](https://www.conf42.com/Observability_2024_Satyanand_Kale_Gayathri_Shivaraj_leveraging_large_language) of Amazon showed LLMs and RAG cutting infringement audit work by 80%, [Giriprasad Manoharan](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection) of Atyeti covered AI fraud detection in banking, and [Raj Kollimarla](https://www.conf42.com/Observability_2024_Raj_Kollimarla_navigating_challenges_maximizing) of Block argued that fighting deepfakes takes detection, provenance, regulation and media literacy together.

## Below the whole stack

[Egor Karitskiy](https://www.conf42.com/Observability_2024_Egor_Karitskiy_data_developers_insights) of Wildberries gave the talk most observability conferences forget: power, cooling and connectivity, the three pillars of any data centre. Every watt a server draws turns into heat that someone has to remove, and developers of critical systems should know how that works before the dashboard goes dark for reasons no trace will explain.

## Thanks to the sponsors

[SREday](https://www.sreday.com/) was the gold sponsor, with [StarterAI](https://www.starterai.dev/) as newsletter partner and [HockeyStick](https://www.hockeystick.show/) as podcast partner, alongside media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [Media 7](https://media7.com/).

Every talk is on the [Conf42 Observability 2024 page](https://www.conf42.com/obs2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrC-PX2FgCC65tF4cYubwqxj). The series continued with [Conf42 Observability 2025](https://www.conf42.com/obs2025).
