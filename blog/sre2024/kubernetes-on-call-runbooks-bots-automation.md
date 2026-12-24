# On-call for Kubernetes clusters is a runbook and automation problem

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/kubernetes-on-call-runbooks-bots-automation

In short: Pravar Agrawal (IBM) at Conf42 SRE 2024 on debugging common Kubernetes cluster issues on call, with runbooks, ChatOps bots and in-cluster scripts

SSH-ing into worker nodes one by one is not an on-call strategy. Pravar Agrawal, Senior DevOps Engineer at IBM working on the IBM Cloud Kubernetes Service, used his Conf42 SRE 2024 talk to walk through the cluster issues that keep paging Kubernetes SREs, a debugging order for them, and the automation that turns a long investigation into a single command.

It is a compact talk, pitched at engineers who are new to on-call or about to join a rotation, and it says so.

## What does being on call actually involve?

Agrawal defines on-call plainly: for a set period you are available to respond to production incidents with urgency, and every company implements it differently. The rules are the same everywhere: acknowledge and verify the alert, analyse the impact, communicate with the teams involved through the proper channels, then apply a corrective action or a fix. He lists PagerDuty, Jira, Opsgenie and ServiceNow as the usual incident management tools, and frames the whole cycle as deploy, troubleshoot, alert, escalate and track it all in tickets.

## Which cluster issues keep coming back?

His list will look familiar to anyone who has run Kubernetes in production, on one cluster or many:

- Problems with services running on the node itself, where manually SSH-ing in to check isn't always possible.
- Pods stuck in Pending (poor schedulability onto nodes) or Terminating (often when the application stops responding after a delete).
- API endpoints down or slow, either at the application level or in Kubernetes core components.
- One or two etcd pods unavailable out of an HA set.
- Worker node reloads that are impractical to do by hand.
- Disks hitting capacity, with alerts around the 90% mark.
- Failing health checks, including readiness and liveness probes.

## How should you approach the debugging?

There's no golden rule, he says, but there are right ways. Start with the error message and work out the blast radius: how many services and components are affected. The smaller it is, the easier the diagnosis. Use monitoring tools such as Prometheus and LogDNA to see the last recorded healthy state, from both application and cluster logs. If it's a Kubernetes problem, get cluster access fast and check the master components, etcd and the other core pieces: pod logs if they run as pods, service logs if they run under systemd. If the issue is wide, isolate the service by restricting its usage.

## Where does automation help most?

The goal is cutting the time to respond and to get infrastructure statistics. Agrawal wants automation that fetches cluster stats, runs real-time commands, handles node reboots and core service restarts, queries historical data for recurring patterns, and runs scheduled clean-up jobs so you don't hit a resource crunch at the worst moment.

His shades of automation, roughly from simplest to most ambitious:

- **Runbooks** that are well documented and point the on-call engineer to the relevant Jenkins job or a GitHub issue from a similar past incident.
- **ChatOps bots** in Slack, Teams or Mattermost that gather live cluster statistics, run kubectl commands and, if authorised, reboot or reload worker nodes. He names the open source Botkube as an example.
- **In-cluster scripts** deployed as DaemonSets, sidecars or custom resources that trigger on a condition, such as cleaning a disk when it fills up.
- **AI-based analysers** to pull more detailed information from the cluster.
- **Curated dashboards** built on your existing monitoring tools for both a holistic and a detailed view.

## Advice for new on-call engineers

The closing section is aimed at beginners: exposure is what seasons you, so learn the whole architecture well enough to connect components during an incident, keep runbooks close, and study recent outages and the alerts that preceded them. His last line is the one worth pinning above the pager. Agrawal said at Conf42 SRE 2024 that "if the alert auto resolves, it doesn't always mean that there is nothing wrong, so it's better to look anyways."

## Who should watch

Engineers about to start their first Kubernetes on-call rotation, and team leads writing an onboarding checklist for one. Seasoned cluster operators will recognise everything here; the value is a tidy map of the territory.

## Related Conf42 talks

- Dan Slimmon on [clinical troubleshooting](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dan_Slimmon_clinical_troubleshooting_diagnose), from the same event.
- Anurag Gupta on [fixing runbooks with generative AI](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks).
- Spiros Economakis on [a platform with self-serve powers using ChatOps](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_).

[Watch Pravar Agrawal's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall)

[Watch the talk on YouTube](https://youtu.be/tp_2ZTXLiM8).

## Watch the talk

[Debugging cluster issues as an on-call SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
