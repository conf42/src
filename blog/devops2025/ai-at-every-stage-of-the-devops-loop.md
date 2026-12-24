# AI at every stage of the DevOps loop, plus a Kubernetes Alexa skill

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/ai-at-every-stage-of-the-devops-loop

In short: Alejandro Mercado of KMMX at Conf42 DevOps 2025 tours AI tools across plan, code, test and operate, and demos an Alexa skill that manages Kubernetes.

Somewhere between AI replacing engineers and AI as glorified autocomplete sits the practical view: there is now an AI-assisted tool for every box on the DevOps infinity loop, and the job is picking where it actually helps. At Conf42 DevOps 2025, Alejandro Mercado, Sales and DevOps Engineer at KMMX, walked that loop phase by phase and showed a side project of his own: an Alexa skill that manages a Kubernetes cluster by voice.

This is an overview talk, and Alejandro is upfront about it. He prefers "perspective" to "prediction", since he does not own a crystal ball.

## The loop, with an assistant at each step

The frame is the classic cycle: plan, code, build, test, release, deploy, operate, monitor, repeat. Alejandro's argument is that systems have outgrown human attention. Cloud, on-premises, hybrid and multi-cloud, microservices next to monoliths, containers and several databases: there is not enough human power to watch all of it, so engineers need help to do more with less.

His examples per phase:

- **Planning**: Jira, Asana and Notion adding AI features to project management.
- **Code**: assistants such as GitHub Copilot, which he compares to pair programming, replacing the trip to Google or Stack Overflow for a forgotten method. You keep the steering wheel.
- **Testing and quality**: static analysis, unit testing, code coverage and mutation testing with tools from JetBrains, Snyk and SonarQube.
- **Infrastructure as code**: Terraform-style tooling that uses AI to catch inconsistencies at provisioning time, and Ansible for automated provisioning.
- **Incident response and monitoring**: Splunk, Datadog and ServiceNow, plus log-based root cause analysis on platforms like CloudWatch.

## AIOps is about failing before the user notices

The operations section is the most useful. Alejandro frames AIOps as moving from monitoring to observability: correlate patterns in resource use, latency and duration to spot a failure in the making, find the root cause before anything breaks, and ideally before a user notices. Logs are the raw material, which is why he insists you need good ones before any AI tooling can do root cause work for you. He ties it back to SRE practice too: service level objectives remain the measurable way to define and improve service quality, and AI tooling should move those numbers.

## Hey Alexa, how is my cluster?

The fun part is his experiment, built on Alexa because, in his words, he has an Alexa. Say "open Kubernetes manager" and the skill can create or destroy a cluster, ask for help, report a failing node, or raise an alarm when something goes down. It is a work in progress, and he pitches the idea rather than the code: hands-free operations while driving, better accessibility, and voice as one more input next to the keyboard. Whether you want `kubectl delete` to be one misheard sentence away is a question the talk leaves to you.

## Honest about the numbers and the hurdles

Alejandro quotes Gartner-attributed figures of mean time to recovery down 25% and deployment frequency up 30%, and then admits he does not know how they were calculated, which is more candour than most AI slides offer. He also notes that the impact is hard to measure because AI is often built into tools you already use.

The challenges list is realistic: hallucinated or misleading answers, data quality, integration that takes time and experimentation. His closing point is the right one for a DevOps audience: automation is a consequence of DevOps rather than its purpose, maturity is an ongoing journey, and the metrics to watch are still deployment frequency, response time, change failure rate and customer satisfaction.

## Who should watch

Engineers and managers who want a map of where AI tooling plugs into each DevOps phase, or a starting point for a team discussion. If you already run AIOps in production, the Alexa skill is the new bit.

## Related Conf42 talks

- [Birol Yildiz on AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- [Susanta Kumar Sahoo on copilots for SRE remediation](https://www.conf42.com/Large_Language_Models_LLMs_2026_Susanta_Kumar_Sahoo_copilots_sre_remediation).
- [Doug Sillars on pairing with a chatbot to build DevOps automations](https://www.conf42.com/Cloud_Native_2023_Doug_Sillars_pairing_chatbot_building_devops_automations).

[Watch Alejandro Mercado's talk](https://www.conf42.com/DevOps_2025_Alejandro_Mercado_ai_devops_efficiency)

[Watch the talk on YouTube](https://youtu.be/XwoRmHaxecg).

## Watch the talk

[Leveraging AI in DevOps: Next-Generation Strategies for Enhanced Efficiency and Innovation](https://www.conf42.com/DevOps_2025_Alejandro_Mercado_ai_devops_efficiency) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
