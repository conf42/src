# Perses wants to be Prometheus's Grafana, with dashboards in Git

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/perses-dashboards-as-code-gitops

In short: Erwin de Keijzer (TrueFullstaq) at Conf42 Kube Native 2024 on Perses, the GitOps-native CNCF dashboard tool: live demo, CUE and Go, and honest gotchas.

Most dashboards are ClickOps that someone later regrets. At Conf42 Kube Native 2024, Erwin de Keijzer, DevOps Engineer at TrueFullstaq, walked through Perses, the dashboard tool that went into the CNCF sandbox with the explicit goal of being GitOps-native: dashboards defined as data, applied with a CLI, diffed in Git and generated from CUE or Go. His verdict is enthusiastic but fair. Perses already looks good and versions cleanly; Grafana still wins on features.

He is upfront that he has no affiliation with the project, just a fondness for it, which makes the list of gotchas at the end more useful than a maintainer's pitch would be.

## What is Perses trying to be?

Erwin read out the project's goals and was careful to call them goals, not achieved milestones. Perses wants to be the standard dashboard tool for Prometheus, GitOps-compatible from the start, and Kubernetes-native, adopting the Kubernetes data model and eventually shipping CRDs, so you could deploy a dashboard right next to the ServiceMonitor that feeds it. It wants static validation of the dashboard format, so a CI pipeline can reject a broken dashboard before it ships, and plugin support. The odd one out is publishing npm packages, which turns out to be about sharing its visualisations with the wider ecosystem, the Prometheus UI included.

## What does the demo show?

The first demo runs Prometheus and Perses from a Docker Compose file, with Perses on the latest tag "because YOLO". Variables, data sources and secrets exist at a global level and at a project level. Erwin creates a project called ClickOps, adds a Prometheus data source, and builds a time series panel of goroutines that, in his words, looks good by default. Every dashboard can show the JSON behind it.

The second half is the part GitOps people came for: percli, the Perses CLI. Erwin admits he is not sure how to say it and settles on "Berkeley", because that's funnier. He applies a numbered set of files (project first, since everything depends on it, then data source, then dashboard), opens a blackbox-exporter dashboard with variables populated from Prometheus label values, edits a panel group in the UI, pulls it back with the CLI and shows the Git diff. The first diff is noisy with whitespace changes; after a second round trip it shrinks to the width and alignment he actually changed.

## How does it compare with Grafana?

His scorecard: customisation goes to Grafana by a distance, and he misses the Explore tab most. Style goes to Perses, whose defaults he thinks look better. Ease of use is a draw; after ten years on Grafana he found Perses quick to learn. GitOps-friendliness goes clearly to Perses. The future is bright but, as he put it, still a bit murky.

## Dashboards as code, in CUE or Go

Perses pushes dashboards-as-code (DaC) with two options: CUE or the Go SDK. Erwin's description of CUE is the best line of the talk: "It's like YAML and toml and Python and Go had a four way and this is the very odd baby". The practical value is the logic. CUE types are generated from Perses's Go types, so definitions stay aligned with the code, and if statements and for loops let one definition produce consistent dashboards for development, acceptance and production even when labels or naming conventions differ. Both CUE and the Go SDK export the YAML that percli applies.

## What will bite you today?

The gotchas list is why this talk is worth watching before you adopt Perses:

- "Dashboards and panels don't save unless you click save." It is not obvious that you are in edit mode, and a refresh throws away your work.
- Names created in the UI do not match the CLI: spaces and special characters turn into underscores.
- Units are cloud-native only (bytes, time, rates). No currencies, no SI units, so his power usage dashboard cannot show kilowatt-hours.
- The Kubernetes integration does not exist yet; the operator repository has activity but nothing usable.
- Ephemeral dashboards with a TTL sound great for CI/CD, but do not work with percli yet.
- Documentation is limited, and the percli DaC setup fails on macOS because of fixable permission issues.

He closes with an invitation to contribute, and a promise of a personal thank-you note to anyone who does.

## Who should watch

Platform and observability engineers who keep Grafana dashboards in Git with a lot of glue, and anyone curious whether Perses is ready for them. The demo is hands-on and the caveats are specific.

## Related Conf42 talks

- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.
- Siri Varma Vegiraju on [simplifying multi-cloud observability](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification) at the same event.
- Debosmit Ray on [GitOps automation for efficient platforms](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms) at Conf42 DevOps 2024.

[Watch Erwin de Keijzer's talk](https://www.conf42.com/Kube_Native_2024_Erwin_de_Keijzer_gitops_perses_dashboard_visualization)

[Watch the talk on YouTube](https://youtu.be/sw7e0TExJJg).

## Watch the talk

[A deep dive into Perses, the GitOps Native dashboard visualization tool](https://www.conf42.com/Kube_Native_2024_Erwin_de_Keijzer_gitops_perses_dashboard_visualization) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
