# Your CI/CD platform is production too, so trace it and predict it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/observe-cicd-platform-predict-failures

In short: Michele Dodic and Francesco Sbaraglia (Accenture) at Conf42 DevOps 2023 on tracing Jenkins with OpenTelemetry and predicting CI/CD health with ML

The moment you most need your pipeline is the outage, when a hotfix has to ship now. At Conf42 DevOps 2023, Michele Dodic, SRE DevOps Specialist at Accenture, and Francesco Sbaraglia, SRE Tech Lead at Accenture, treat the CI/CD platform as the critical system it is: instrument Jenkins with OpenTelemetry, define KPIs for the platform itself, and train a model to predict its health half an hour ahead.

It is a vendor-specific demo (Splunk Observability Cloud and Splunk IT Service Intelligence on top of the OpenTelemetry collector), but the KPI list and the architecture carry over to any stack.

## Why watch a pipeline at all?

Sbaraglia lists the challenges: SRE and DevOps teams need a CI/CD platform that is reliable with predictable failures, data for proactive capacity management, and a working path to deploy hotfixes and bugfixes during outages. And yet, "Most of the time the CI CD platform is black box," Sbaraglia said at Conf42 DevOps 2023.

## Which KPIs describe a CI/CD platform?

Their architecture is a standard one: a commit triggers Jenkins, which spins up a dynamic agent pod on Kubernetes and deploys to production. What they add is telemetry from every run, and a KPI set for the platform:

- Speed of the CD pipeline, and hotfix/bugfix deployment speed in particular. A faster hotfix deploy is directly a lower MTTR.
- Build and test success rate.
- Deployments per month, per pipeline and per application.
- Lead time from commit to deployment.
- Change success rate: successful builds or deployments over the total.
- Availability of the CI/CD platform itself.

A side benefit: the engineer deploying no longer opens Jenkins to check on a release, because the status lives in the observability platform. In a light moment, they also asked ChatGPT to suggest SLIs for a CI/CD platform and compared its list with theirs.

## One agent on the controller, not one per worker

Dodic walks through the OpenTelemetry side: logs, metrics and traces (their golden triangle) next to the golden signals of latency, traffic, errors and saturation. The collector enriches all three signals uniformly, so they carry the same attribute names describing the Kubernetes pod they came from. The practical win is that OpenTelemetry is attached to the Jenkins controller, and "we don't have to install anything on each single Jenkins agent."

In Sbaraglia's part of the demo, each pipeline run becomes a trace with a span per stage. Pod allocation comes first, which is where a saturated Kubernetes cluster shows up as a slow start. Checking out the Jenkinsfile took around 16 seconds, compiling the deployment YAML 47 seconds, and both are visible as candidates for trimming. One stage is an SRE gate: if the production service has already consumed its error budget, the pipeline blocks the deployment. Out of the box they also get request rate, latency and error rate for the Jenkins controller.

## Can a model see a pipeline outage coming?

Their AI-driven approach runs in three stages: observe, engage, act. Two service health KPIs feed it: CI/CD pipeline reliability and an end-to-end score from a scheduled smoke-test pipeline that exercises every stage of a fake build. In Splunk ITSI, the KPIs roll up into a service tree (Vault for secrets, the Kubernetes cluster, Jenkins) with a health score.

Dodic then trains a random forest regressor on 14 days of KPI data with a 70/30 train/test split, checks predicted average and worst-case health on the test set, and applies the model to predict the Jenkins reliability service's health score for the next 30 minutes. From there the plan is predictive alerting and zero-touch automation: scripts that fix the platform or add resources before the disruption lands. The automated remediation was out of scope for the demo.

## Who should watch

Platform teams who own Jenkins or another shared CI system and get blamed when it is slow, and SREs curious what tracing a pipeline looks like. Expect a guided demo, not a deep look at model accuracy. Their closing advice fits the scope: "start simple and scale fast."

## Related Conf42 talks

- Nicolas Frankel with a [practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Pawel Piwosz on [planning CI/CD at enterprise level](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level) at Conf42 DevOps 2023.
- Francesco Sbaraglia and Michele Dodic again, on [resilience with AI and eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) at Conf42 Chaos Engineering 2024.

[Watch Michele Dodic and Francesco Sbaraglia's talk](https://www.conf42.com/DevOps_2023_Michele_Dodic_Francesco_Sbaraglia_aidriven_devops_cicd_pipelines)

[Watch the talk on YouTube](https://youtu.be/Xi6bZ4tl-Qk).

## Watch the talk

[AI-driven DevOps CI/CD pipelines](https://www.conf42.com/DevOps_2023_Michele_Dodic_Francesco_Sbaraglia_aidriven_devops_cicd_pipelines) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
