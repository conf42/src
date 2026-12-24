# CloudWatch ships zero alarms. SLIC Watch writes them at deploy time

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/slic-watch-cloudwatch-alarms-for-free

In short: Diren Akkoc (fourTheorem) at Conf42 Observability 2023 on SLIC Watch, which generates CloudWatch dashboards and alarms for serverless apps on deploy

Open the CloudWatch console on a freshly deployed serverless app and you'll find plenty of metrics and exactly zero alarms. At Conf42 Observability 2023, Diren Akkoc, Junior Cloud Software Developer at fourTheorem, showed SLIC Watch, the company's open-source plugin that reads your CloudFormation template at deploy time and adds sensible dashboards and alarms for every resource in the stack.

It's a short talk and an honest one about scope: CloudWatch is powerful, but it's a kit you have to assemble. SLIC Watch assembles a sensible default version for you. Diren maintains the plugin, and she also used the stage to encourage more women to speak at technical events.

## What does CloudWatch give you out of the box?

The AWS-native observability stack covers logs with Logs Insights, metrics, dashboards, alarms, canaries and distributed tracing with X-Ray. The good: metrics are generated automatically for every service. The less good: dashboards are organised by service, not by your application, and there are no alarms, which she says is fair, since what to alert on depends on your application's context. "Cloudwatch is already a super powerful tool, but it's a toolkit," Diren Akkoc said at Conf42 Observability 2023.

## Why doing it by hand hurts

The manual route: research the available metrics, decide thresholds, write infrastructure as code for application dashboards and for every service metric alarm, then update it all whenever you add a service or even a single Lambda function, for every stack. One Lambda throttles alarm in CloudFormation is a screenful of JSON with a metric math expression for throttles as a percentage of invocations; now multiply by every function.

The AWS Well-Architected Framework's operational excellence pillar and the Serverless Lens tell you which metrics matter, and the four golden signals (latency, traffic, errors, saturation) frame them. They still don't pick thresholds for you. Her advice is to treat observability like unit tests: maintain it and keep it current, and it pays you back.

## How does SLIC Watch work?

Most AWS infrastructure-as-code tools (Serverless Framework, AWS SAM, CDK) end up as CloudFormation stacks. On `sls deploy` or `sam deploy`, your YAML becomes a very big JSON template. SLIC Watch hooks into the framework's deploy lifecycle, inspects that template for each resource type, and adds dashboards and alarms, so the very big JSON becomes an even bigger one, and that is what gets deployed.

It comes with sane defaults, and everything is configurable: change the thresholds, or disable specific dashboards and alarms. Point it at an SNS topic and every alarm is delivered there, ready to wire into AWS Chatbot, Opsgenie or PagerDuty. The before-and-after is the point of the demo: an empty alarms page becomes a list of relevant alarms, plus one dashboard covering the whole stack, so you scroll one page instead of hopping between console tabs.

## Who should watch

Teams on Serverless Framework or SAM who have been meaning to set up CloudWatch alarms, and anyone who has copy-pasted the same alarm block across twenty functions. Her one takeaway: "observability is your friend from day one." If you already have a mature alerting setup, the talk mostly confirms you did the work SLIC Watch automates. The plugin lives at fth.link/slic-watch.

## Related Conf42 talks

- Ozioma Uzoegwu on [observability for serverless applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application) at Conf42 SRE 2021.
- Aviad Mor on [observability for serverless and asynchronous managed services](https://www.conf42.com/Cloud_Native_2021_Aviad_Mor_observability_serverless_asynchronous_managed_services) at Conf42 Cloud Native 2021.
- Luciano Mammino, also of fourTheorem, on [writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.

[Watch Diren Akkoc's talk](https://www.conf42.com/Observability_2023_Diren_Akkoc_slic_watch)

[Watch the talk on YouTube](https://youtu.be/NPC_gR_gkCc).

## Watch the talk

[Observability and SLIC Watch](https://www.conf42.com/Observability_2023_Diren_Akkoc_slic_watch) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
