# Ship your SLOs to staging before production does it for you

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/datadog-observability-as-code-aws

In short: Indika Wimalasuriya (Virtusa) at Conf42 Platform Engineering 2024 on managing Datadog monitors, dashboards and SLOs for AWS as Terraform code

If your dashboards and SLOs only exist in production, your developers meet them for the first time during an incident. At Conf42 Platform Engineering 2024, Indika Wimalasuriya, Associate Director and Senior Systems Engineering Manager at Virtusa, argues for treating the whole Datadog setup for AWS workloads (integrations, log pipelines, monitors, synthetics, SLOs, access control, maintenance windows) as Terraform code that moves through every pre-live environment on its way to production.

## Why do platform teams need this?

He opens with two figures from the Catchpoint SRE Report 2024: 66% of organisations use between two and five monitoring or observability tools, and 24% breached a contractual SLA in the previous 12 months. More tools, still missing commitments.

His platform engineering picture is familiar to anyone in a large company: three lines of business, many application teams, each picking its own alerting, logging and dashboard tooling. Over time there is no single source of truth, onboarding a new service is a project, and nobody can compare one team's reliability with another's. The platform team's job is a unified observability strategy with self-service access for developers, and code is how you make it repeatable.

## What goes into the repo?

The talk walks through a Terraform layout with a `main.tf`, the Datadog provider configuration, variables, and YAML definitions for monitors, SLOs, dashboards and maintenance windows. The modules he lists:

- **Integration.** The AWS-Datadog integration automated end to end, agents for EC2 and containers, the Lambda library for serverless. Datadog and AWS keys read from AWS Secrets Manager rather than sitting in the code.
- **Log shipping.** CloudWatch logs forwarded to Datadog with filters by level and regex. His warning is practical: Datadog is paid and log volume gets expensive, so filter before you ship.
- **Synthetic monitors** that mimic real user journeys, with retries configured.
- **Alerts** correlated with SLOs, layered across caching, middleware, service and end-to-end journeys, using fixed thresholds or Datadog's anomaly and forecast monitors with team routing and tags.
- **Common metrics and dashboards.** EC2, container and Lambda services tend to need the same views, so build them once and give a new team a Git repo to plug into instead of a blank Datadog account.
- **APM, RBAC and accounts**, including read-write privileges and cost views.

## SLOs written by developers, not by the ops team at go-live

This is the sharpest part of the talk. Datadog supports SLOs as good events over total, monitor-based uptime, or time slices, and all of them can be code. Instead of defining SLOs after launch, "we want our developer community to think about SLOs, service level objectives, when they're designing, developing, testing," Indika Wimalasuriya said at Conf42 Platform Engineering 2024.

Ship them with the service and they exist in pre-live environments too. Then the performance, soak and stress tests you already run tell you how the SLOs behave under spike traffic, before real users do it for you.

## Maintenance windows from the pipeline

A small idea that saves a lot of pages: define Datadog maintenance windows as code and have the CI/CD pipeline open one for the deployment, suppress the relevant alerts, and close it afterwards. He also mentions Datadog webhooks calling remediation code in Lambda as a route to self-healing.

## How do you know it worked?

He wants the programme measured: MTTD, MTTR, MTBF, SLO trends, and the DORA metrics (lead time, deployment frequency, change failure rate). His best practices are the unglamorous ones: protect the API keys, version everything in Git, modularise instead of a big-bang rollout, run it through the pipeline, keep it centralised, and use Datadog's direct integrations where they save time.

## Who should watch

Platform and SRE teams running Datadog on AWS with many application teams, especially if every team's dashboards look different. It is an architecture and practices talk with snippets, not a step-by-step Terraform tutorial.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- Uma Mukkara on [continuous SLO validation with chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Uma_Mukkara_continuous_SLO_validation_using_chaos_engineering).

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Platform_Engineering_2024_Indika_Wimalasuriya_aws_observability_datadog)

[Watch the talk on YouTube](https://youtu.be/kSm8FWnOU30).

## Watch the talk

[AWS Observability as Code: Leveraging Datadog for Advanced Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Indika_Wimalasuriya_aws_observability_datadog) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
