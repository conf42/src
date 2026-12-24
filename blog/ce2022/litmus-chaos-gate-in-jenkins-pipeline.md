# Make the chaos experiment the gate before production

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/litmus-chaos-gate-in-jenkins-pipeline

In short: Akram Riahi (WeScale) at Conf42 Chaos Engineering 2022 on running Litmus 2 chaos workflows in Jenkins and promoting only images that pass

QA tests check the failures you already thought of. At Conf42 Chaos Engineering 2022, Akram Riahi, SRE and chaos engineer at WeScale, shows how to catch some of the others: a Jenkins pipeline that injects a LitmusChaos workflow into every build on Kubernetes, promotes the image to production only if the experiment passes, and reports the verdict to Slack.

He is upfront that this is a talk about the how, not the why, and most of it is a demo built from work he did with a client to test application resilience before promotion.

## Why put chaos in the pipeline at all?

His framing is a choice teams face: write custom scripts and tests, which costs time, money and often consultants, or adopt chaos engineering's hypothesis-and-experiment approach. The worry is whether developers and SREs can realistically do that every day while shipping lots of code. His answer is to make injecting chaos as easy as a push or a pull request, so developers can do it as often as they like.

## What is a Litmus chaos workflow?

LitmusChaos is an open-source, Kubernetes-native chaos framework (a CNCF sandbox project that had moved to incubation). Its ChaosHub collects ready-made experiments for Kubernetes, AWS and more: CPU hog, memory hog, network latency, pod delete, with a blast radius that can grow from a pod to a node.

A chaos workflow chains experiments together with whatever preconditioning steps they need, in parallel or in series. His example: if your app is sensitive to CPU and memory, run CPU hog and memory hog in parallel, then add network latency in series after them. Workflows can be written as code or built in the Litmus ChaosCenter portal, which also handles teams, connected clusters, Grafana observability and a GitHub integration that pushes new workflows into your repository.

## The pipeline, stage by stage

The demo stack is AWS EKS built with Terraform, Grafana and Prometheus for monitoring, Jenkins triggered from GitHub pull requests, Docker Hub as the registry, and Slack for notifications. A push or pull request runs:

1. Prepare, with a Slack message that the pipeline has started.
2. Build the image and push it to dev.
3. QA tests (skipped over in the talk).
4. Update the deployed app with the new image.
5. Inject chaos by applying the workflow, a Kubernetes custom resource, from a script.
6. Pass: tag the image for prod, push it and promote the deployment. Fail: the app isn't resilient, and Slack hears about it.
7. Clean up the workflow and the ChaosResult resources, then send Slack the QA and chaos reports.

Communication is a theme he keeps returning to. Akram Riahi said at Conf42 Chaos Engineering 2022 that "communication in chaos engineering is very important", so that nobody is surprised by an injection and teams can work on resilience together.

## What does the demo show?

The app is a deliberately tiny PHP and Apache page saying hello. The workflow has three steps: install the experiment, run pod CPU hog, and revert by removing the runners and resources it created. The chaos engine targets the app's namespace, label and deployment kind, with a 60-second chaos duration on one CPU core. In ChaosCenter he rebuilds the same workflow, notes where a steady-state probe (HTTP, command or Prometheus) would go, and gives the experiment a weight of 10 out of 10 for the resilience score because CPU matters most for this app.

A pull request run ends with Slack reporting the pod CPU hog experiment with a Pass verdict and a resilience score of 100. He then edits the greeting, pushes to master and walks the pipeline again, watching the Litmus runners appear in their namespace while the experiment runs. A laggy connection delays the final Slack message, a small reminder that notification paths need watching too.

## Who should watch

Teams already on Kubernetes and Jenkins who want a concrete template for chaos as a pipeline gate. It's a beginner-friendly, demo-heavy walkthrough; one CPU experiment on a hello-world app shows the pattern but not how to pick thresholds for a real service. His closing advice: start injecting, automate more, and keep improving alerting and monitoring, because the experiments will expose things you forgot.

## Related Conf42 talks

- Saranya Jena and Sarthak Jain on [the power of CD pipelines for resilience](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines) at Conf42 Chaos Engineering 2024.
- Jintao Zhang on [testing the Apache APISIX ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) at Conf42 Chaos Engineering 2023.
- Uma Mukkara on [cloud-native chaos engineering at scale](https://www.conf42.com/Chaos_Engineering_2021_Uma_Mukkara_cloud_native_at_scale) at Conf42 Chaos Engineering 2021.

[Watch Akram Riahi's talk](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins)

[Watch the talk on YouTube](https://youtu.be/yRpmKmeaweU).

## Watch the talk

[Chaos Engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
