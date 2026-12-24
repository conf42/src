# A framework for moving infrastructure monitoring from reactive to predictive

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/predictive-monitoring-framework-sre-scale

In short: Jena Abraham of Intel at Conf42 SRE 2025 on a reliability framework of dynamic thresholds, alert consolidation and ML anomaly detection for fast-growing systems.

Most outages that drag on are outages nobody could see properly. At Conf42 Site Reliability Engineering (SRE) 2025, Jena Abraham, Senior Design Verification Engineer and Technical Program Manager at Intel Corporation, laid out a modern reliability framework for high-speed infrastructure whose goal is to catch degradation before it becomes an incident, and to stop drowning on-call engineers in duplicate alerts while doing it.

She opens with three problems. Monitoring gaps, which in her figures are behind 68% of extended service outages. Slow service degradation that stays invisible until it crosses a critical line. And detection delay: on average, she says, 42 minutes pass between an incident starting and an alert firing. That is a long time for a small fire to find the curtains.

## Static thresholds are the first thing to go

The framework's anomaly detection rests on dynamic thresholds that follow traffic patterns and system behaviour, so expected load swings stop paging people. On top of that sit ML-based analysis for subtle deviations and predictive alerts that warn on emerging patterns before a hard threshold is hit. SLOs are the backbone: she cites 93% of system components covered by SLOs, tracking of CPU, memory and IO, pre-production bottleneck detection and capacity forecasts 30 days ahead.

## One incident should produce one page

The section most teams can act on tomorrow is about multi-service noise. When one fault ripples through several services, alert consolidation folds the duplicates together (she reports a 75% reduction in duplicate notifications). Intelligent filtering ranks alerts by context. Automatic dependency mapping draws the service graph for you, and a correlation engine ties incidents across services into a single view of health, which is what you need to find the actual root cause instead of the loudest symptom.

## Stopping the cascade

Cascading failures get their own toolbox, and it is a solid list of classics: real-time anomaly detection to catch the first deviation, circuit breakers to isolate failing components, load shedding to protect mission-critical paths when capacity is short, and graceful recovery that brings services back in dependency order instead of all at once.

## Where AI fits, and how to roll it out

The AI-for-observability slide makes ambitious claims: anomaly classification at 90% accuracy, failure forecasts 24 to 48 hours ahead, 70% less root-cause investigation time and 60% fewer unnecessary escalations. The talk presents these as framework results without naming the systems or the measurement method, so read them as targets rather than benchmarks you can compare against.

The rollout plan is more grounded: an assessment phase (gap analysis of current monitoring, SLO workshops, forming the team), a deployment phase (core observability platform, service instrumentation, training the models), and an optimisation phase (tuning alerts until they are precise and actionable, and automating runbooks).

## Who should watch

Teams whose infrastructure has grown faster than their monitoring, and anyone building the business case for SLOs plus alert correlation. It's a concise, slide-driven overview at framework level, without tool names or configs, so treat it as a checklist to compare against your own stack.

## Related Conf42 talks

- [Birol Yildiz on AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- [Yoav Nordmann on anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye), a hands-on take with real tools.
- [Indika Wimalasuriya on how AIOps drives operational resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws).

[Watch Jena Abraham's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Jena_Abraham_reliability_scale_sre)

[Watch the talk on YouTube](https://youtu.be/pSmWD9NQ3qw).

## Watch the talk

[Reliability at Scale: SRE Principles for High-Speed Infrastructure Monitoring and Incident Prevention](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Jena_Abraham_reliability_scale_sre) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
