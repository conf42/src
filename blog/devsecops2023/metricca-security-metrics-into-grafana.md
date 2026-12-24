# Quarterly security assessments are too slow, so MetricCA automates them

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/metricca-security-metrics-into-grafana

In short: Timo Pagel (OWASP) at Conf42 DevSecOps 2023 on MetricCA, which turns DevSecOps maturity activities into Grafana dashboards and alerts

A security assessment that lands once a quarter tells a product team how it did three months ago, which is roughly as motivating as a gym that only weighs you at Christmas. At Conf42 DevSecOps 2023, Timo Pagel, leader of the OWASP DevSecOps Maturity Model (DSOMM), introduced [MetricCA](https://www.conf42.com/DevSecOps_2023_Timo_Pagel_metricca_software_metrics_collection_analysis), the Metric Collector and Analyzer: an open source tool that pulls evidence of security activities from YAML files and from tools such as Jira and Confluence, checks it against maturity thresholds, and pushes the result to Grafana dashboards with alerts.

It is a short talk about a project that was still in draft and implementation, so expect architecture and intent rather than a finished product demo.

## Why do teams need faster security feedback?

Timo frames maturity models as a way to prioritise when there are too many security options, and likes to split them into two DevOps strategies: harden your DevOps processes and technologies, and use the ones you already have (a build pipeline that runs security tests, a Prometheus and Grafana stack that can alert on security incidents).

The problem is the assessment cadence. He runs assessments quarterly, yearly or biannually, but teams want feedback on the activity they just finished. Timo Pagel said at Conf42 DevSecOps 2023: "But as a product team I want fast feedback for my performed security activities to stay motivated." His example metric is mean time to respond to vulnerabilities: if a team did well, it should see that, and if it is slipping, it should hear about it.

## How does MetricCA work?

Two kinds of input. Manual assessments live in YAML: activities per team and per application, plus a configuration file with the maturity model definitions, levels and thresholds. Team activities are inherited by that team's applications, a one-to-many relationship, so having a security champion per team counts for every app the team owns.

Manual entries lag, though. A team that documents threat modelling in Confluence should not have to document it again in YAML. That is the collector's job: it reads sources such as Confluence, Jira, OWASP Dependency-Track and even Azure Active Directory. In his example, a Confluence page labelled threat modelling, carrying the date, the participants and the application ID, is picked up automatically.

The analyzer combines both sources, checks each team against its thresholds at a given level (mean time to patch, for example) and generates the Grafana security dashboard, with the thresholds baked in. If a team is supposed to threat-model every quarter and hasn't in three months, Grafana can warn it before the auditor does. The dashboards are generated from the Java application so the project is not tied to Grafana.

## Who changes the YAML?

Pull requests. A product owner edits the YAML in the repository or through a web UI (say, confirming the team has read the required security policies), opens a pull request, and a security architect approves or rejects it. A schema for the YAML is planned so mistakes surface in the pull request itself. The activity model is meant to be generic, with typed components behind an interface so organisations can define their own activities.

## What doesn't it fix?

Timo is upfront that it is not a silver bullet. Teams still have to perform the activities and record them, which is cultural work. His recommendation is to keep YAML for the static things you can't automate and push everything else through the collector. At the time of the talk the project was in draft, with implementation estimated for the end of 2023, and he invited ideas through the OWASP Slack DSOMM channel.

## Who should watch

AppSec and security champions leads who already use DSOMM or a similar model and are tired of spreadsheet assessments, and platform teams with a Grafana stack wondering what security data belongs on it. It is a compact architecture overview, not a hands-on demo.

## Related Conf42 talks

- Sandeep Panghal and Juan Antonio Conde on [automated DevSecOps maturity assessment](https://www.conf42.com/DevOps_2023_Sandeep_Panghal_Juan_Antonio_Conde_automated_devsecops_maturity_assessment_nextgen).
- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development), the activity MetricCA's collector picks up from Confluence.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments).

[Watch the talk on YouTube](https://youtu.be/VQqepKa4Dis).

## Watch the talk

[MetricCA: Revolutionizing Software Security Metrics Collection & Analysis](https://www.conf42.com/DevSecOps_2023_Timo_Pagel_metricca_software_metrics_collection_analysis) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
