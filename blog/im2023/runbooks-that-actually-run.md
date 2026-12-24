# The trouble with runbooks is that they don't run

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/runbooks-that-actually-run

In short: Anurag Gupta (Shoreline.io) at Conf42 Incident Management 2023 on generating runbooks with LLMs and turning them into executable, audited notebooks

Most teams that have runbooks have stale ones, and most of the rest have none. At Conf42 Incident Management 2023, Anurag Gupta, Founder and CEO of Shoreline.io, showed how his company uses LLMs to draft runbooks from real incident data, why every generated runbook still gets a human curator, and why the document should be something you execute rather than copy and paste from.

This is a vendor talk and a short one: a quick demo of Shoreline's product, not a general method. It is still a useful look at what LLM-assisted runbook tooling could do as early as 2023.

## Start from the incidents that cost the most

The demo opens on a top problem report fed continuously from PagerDuty. For each group of incidents it tracks MTTA, MTTR, the number of people involved, how long it took and how often it happened, so you can sort by aggregate MTTR and fix the most expensive problem first. In the example that was an Apache server being down.

The grouping is the interesting part. Lightweight clustering decides which tickets look alike, ignoring noise such as hostnames. On top of that an LLM adds semantic matching: a ticket about a full disk and one about a full persistent volume claim are the same issue, or at least respond to the same diagnostics and repair commands.

## A runbook drafted second by second

From the Apache group, Gupta generates a runbook on screen. It lays out diagnostics to check the VM's status, read the logs, confirm the deployment is running, check that the VM is reachable and that the needed ports are open. He then adds a prompt asking whether the process crashed and needs a restart, and gets a bash script back, followed by a restart remediation. The targets he lists are Kubernetes, VMs, Linux or Windows and the three major cloud providers. A finished runbook exports to Markdown, for example a Confluence wiki, or into Shoreline.

## Hallucinations are why a human curates the library

He doesn't pretend LLMs are reliable. Because they hallucinate, Shoreline manually curates the runbooks it creates and those its customers create; at the time of the talk the library held a little over 300, with a goal of about 1,000. The idea is that a team starts from a runbook that has already been tested, instead of waiting for the incident to write one. For MongoDB alone the library had eleven.

## Make the runbook executable

His core complaint is one every on-call engineer will recognise. "For me, the core problem with runbooks is that they don't actually run," Anurag Gupta said at Conf42 Incident Management 2023. Copying commands onto every node you need to fix is slow and error-prone, so Shoreline's runbooks are notebooks in the style of Jupyter: Markdown explanation and runnable actions side by side.

Two examples show the shape. One handles an application load balancer returning 500 errors: collect load balancer names across hosts, get their details, describe the ingress paths, and if needed take a heap dump and do a rolling restart. The other is a high-CPU run on a bookstore service. It checks the instance count and the release, waits a minute to see whether the CPU spike is real, lists the top processes and threads, finds a JVM thread, confirms allocation failures in the logs, then dumps, restarts and validates that the issue is gone.

## Access control and audit come with it

Once runbooks execute in a controlled environment, every run is recorded, including standard output and standard error. Access control can be fine-grained: who can run which actions on which resources and when, for example only while on call, plus approval workflows and integrations with Slack, Teams, observability tools and ticketing systems.

## Who should watch

SREs and incident managers whose runbook wiki is out of date, and anyone weighing LLM-generated remediation who wants to see one vendor's guard rails: clustering on real ticket data, human curation, audit logs and scoped permissions. Expect a product demo rather than a vendor-neutral framework.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [pragmatic automation strategies for incident management](https://www.conf42.com/Incident_Management_2023_Joshua_Arvin_Lat_Sophie_Soliven_automation_strategies) at the same event.
- Einat Mahat on [creating on-call heroes](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices), including turning each incident into runbooks and automation.
- Christine Yen on [observability for features built on LLMs](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms), also at Conf42 Incident Management 2023.

[Watch Anurag Gupta's talk](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks)

[Watch the talk on YouTube](https://youtu.be/uarHZQoGzrM).

## Watch the talk

[How to use generative AI to finally fix out-dated runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
