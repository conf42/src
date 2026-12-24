# Move Kubernetes troubleshooting into the chat where the team already is

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kubernetes-troubleshooting-in-chat-botkube

In short: Maria Ashby (Kubeshop) at Conf42 Kube Native 2023 on five Kubernetes troubleshooting practices and running them from Slack with Botkube

Maria Ashby, Developer Advocate at Kubeshop working on the open source Botkube project, argued at Conf42 Kube Native 2023 that Kubernetes troubleshooting is slow less because of the bugs and more because of the workflow: alerts in one tool, kubectl in another, context in somebody's head and a teammate in a different time zone. Her five best practices boil down to putting the alerts, the commands and the history in one shared place, and her demo puts that place in Slack.

It is a vendor talk for an open source tool, short and practical: five principles, then a live setup.

## Why does a five-step fix take a day?

Her example is OOMKilled. The textbook procedure has five steps: identify the terminated pod, check its memory usage, read its logs, update the image, raise the memory limit. Five steps sounds manageable, she says, until each one fans out into sub-steps, and then you multiply it across several clusters, several observability tools and a team with uneven Kubernetes experience. That is how minutes become hours or days.

Her framing of the developer experience problem is the line many platform teams will recognise: "nowadays if you're a developer working with kubernetes, you're almost forced to be kubernetes expert just to know the status of your applications," Maria Ashby said at Conf42 Kube Native 2023.

## What are the five practices?

1. **Centralise monitoring and observability**, so everyone works from one shared context and source of truth.
2. **Keep incident response and collaboration in one place**, not split across an alerting channel and a separate war room.
3. **Establish a feedback loop**: keep a record of past incidents and commands so you learn from them. Ashby's background is industrial and systems engineering, and she puts it in those terms: "you can't have continuous improvement without having data to back it up."
4. **Streamline command execution**, so one command can run against multiple clusters instead of being repeated per cluster.
5. **Automate observability and delivery**, so the routine first moves of every investigation happen without a human typing them.

None of these need Botkube. They are worth stealing whatever chat tool and bot you use.

## How does Botkube map onto them?

Botkube connects a cluster to Slack, Microsoft Teams, Discord or Mattermost. Sources (Kubernetes events, Prometheus, plus a plugin system) push alerts into channels; executors (kubectl, Helm, plugins) let you act on them from the same thread. You can route alerts per channel, so the front-end channel doesn't drown in everything the platform channel needs to see. A hosted web app keeps an audit log of events and commands across clusters, which is her feedback loop, and handy for spotting whose command ran just before things fell over.

Actions handle the automation: her example runs kubectl logs automatically whenever an error event arrives, so the logs are already in the thread when someone looks. With alerting and actions in place, she says, the five-step OOMKilled routine shrinks to two.

## What does the demo show?

A fresh instance created in the web app, added to a Slack workspace and a production channel, installed into the cluster with a copy-paste Helm command. Then, in Slack: a ping, the help listing, kubectl get pods built with interactive buttons instead of typing, a failing pod's alert, a describe, log output filtered down to the lines that matter, a Helm list, and an automation that runs describe whenever a resource such as an Ingress is created. Executors can be trimmed in the web app if you want a read-only channel. The last trick is a ChatGPT-backed plugin called Doctor, asked what a Kubernetes Ingress is, as documentation without leaving the chat.

The intro promises a Microsoft Teams and Azure setup; the demo itself runs on Slack.

## Who should watch?

Platform teams supporting developers who don't want to learn kubectl, and on-call engineers tired of copying logs into chat by hand. If your team already runs mature ChatOps, the five practices are the reusable part.

## Related Conf42 talks

- Spiros Economakis on [building a platform with self-serve powers using ChatOps](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_) at Conf42 Platform Engineering 2023.
- Itiel Shwartz on [troubleshooting Kubernetes independently](https://www.conf42.com/Site_Reliability_Engineering_2021_Itiel_Shwartz_troubleshoot_K8s_independently) at Conf42 SRE 2021.
- Amir Krayden on [decoding incidents and troubleshooting](https://www.conf42.com/Kube_Native_2024_Amir_Krayden_decoding_incidents_troubleshooting) at Conf42 Kube Native 2024.

[Watch Maria Ashby's talk](https://www.conf42.com/Kube_Native_2023_Maria_Ashby_troubleshooting_demystified_workflow)

[Watch the talk on YouTube](https://youtu.be/oSSLtK6BLHY).

## Watch the talk

[K8s Troubleshooting Demystified: Five Best Practices to level up your troubleshooting workflow](https://www.conf42.com/Kube_Native_2023_Maria_Ashby_troubleshooting_demystified_workflow) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
