# Prometheus and Grafana on EC2 from one GitHub Action call

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/prometheus-grafana-one-github-action

In short: Karamveer Kaur Sangha (Bitovi) at Conf42 DevOps 2024 on hiding Terraform and Ansible behind a GitHub Action so a workflow file is the whole platform

What if the developer-facing side of your platform was a single workflow file, and everything with Terraform in it lived somewhere else? At Conf42 DevOps 2024, Karamveer Kaur Sangha, DevOps Consultant at Bitovi, deploys Prometheus and Grafana to an AWS EC2 instance by committing one change to a repository that calls Bitovi's open source "Deploy Prometheus" GitHub Action, then opens up the action to show where the infrastructure as code went.

It is a short, demo-led talk. The takeaway is the layering: the user writes a workflow, the action holds the opinions, and a framework underneath, Bitovi's Commons, runs the IaC tools so nobody has to install them.

## What does the user actually write?

Very little. The deployment repository holds an observability folder with the Prometheus scrape targets and a Grafana data source, plus a workflow that calls the action. The required inputs are an AWS access key ID and secret access key. Optional ones set the AWS region and the EC2 instance type, and one input points the action at the config folder.

For the demo she comments out a line in the workflow and commits straight to main. That commit is the deployment. By the end of the talk the run is green, Prometheus answers on port 9090 at the instance's IP, and the scrape target shows up and healthy.

## Three repositories, three jobs

While the workflow runs, she walks the stack from the top:

- **Deployment repo**: owned by the user. Workflow plus config, nothing else.
- **Action repo**: Bitovi's Deploy Prometheus action. Its action file exposes the inputs developers may set and defines the steps, such as copying the Prometheus and Grafana configuration to the right destination before calling Commons.
- **Commons repo**: Bitovi's open source framework, a wrapper around BitOps, which has Terraform and Ansible baked in as containers. It merges the deployment and action repositories into the order BitOps expects, runs the tools, and exposes outputs so they can be reused.

The action tells Commons where its Ansible code lives through an input parameter, and the same pattern exists for Terraform and Helm. As she put it, Commons "would make sure that your deployments are ready without you to concern about deploying or installing terraform, ansible or any IAC tools."

That is the platform engineering idea in its smallest form: the golden path is a `uses:` line, and the IaC complexity sits in two repositories the platform team owns.

## Is it only Prometheus?

No. Prometheus is the example; the same structure backs a catalogue of Bitovi actions on the GitHub Actions Marketplace. The ones she lists include deploying Docker to EC2, an EKS or ECS cluster, Helm to EKS, Aurora and RDS databases, a Redis cluster, EFS, a self-hosted GitHub runner, StackStorm on a single VM, and static sites to S3 with a CDN and Route 53.

## Who should watch

Platform and DevOps engineers who want a concrete picture of what self-service can look like without building a portal first, and anyone already living in GitHub Actions who wonders how far `with:` inputs can stretch. It is a quick demo plus a repo tour, not a line-by-line read of Commons, so expect to read the repositories afterwards.

## Related Conf42 talks

- Her Bitovi colleague Leo Diaz Longhi on [GitHub as a platform engineering platform](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering), at the same event.
- Rob Earlam on [multicloud deployments with GitHub Actions](https://www.conf42.com/Cloud_Native_2023_Rob_Earlam_multicloud_deployments_github_actions) at Conf42 Cloud Native 2023.
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.

[Watch Karamveer Kaur Sangha's talk](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus)

[Watch the talk on YouTube](https://youtu.be/Nyj383NOXN0).

## Watch the talk

[Platform Engineering with GitHub Actions: A Prometheus Deployment Example](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
