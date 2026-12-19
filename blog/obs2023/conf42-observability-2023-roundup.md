# Conf42 Observability 2023: traces from logs, tests from traces

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/conf42-observability-2023-roundup

In short: Conf42 Observability 2023 roundup - 16 talks on OpenTelemetry hacks, event-driven tracing, SLOs at scale, serverless, runtime security and trace-based tests

[Conf42 Observability 2023](https://www.conf42.com/obs2023) went out on June 8, 2023 with 16 talks, and the recurring trick of the day was making one signal do another signal's job. Logs became traces in a patched OpenTelemetry Collector, traces became test assertions, SQL execution plans became something you could debug, and an API gateway became the instrumentation for services that had none. Under the hacks sat a sober theme: observability has to start from what the business and the on-call engineer actually need.

Every talk is on the [event page](https://www.conf42.com/obs2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrBCCwdUZP57C0rqM6HmC3GD).

## Making OpenTelemetry fit the system you have

[Alberto Gastaldello and Andrea Caretta](https://www.conf42.com/Observability_2023_Alberto_Gastaldello_Andrea_Caretta_hacking_opentelemetry_manipulating_pillars) of Liquid Reply IT had an app that would never be instrumented, only a log stream carrying trace and span IDs. Their answer was a modified Collector exporter that turns each log line into a real span. [Henrik Rexed](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry) of Dynatrace tackled event-driven systems, where propagating context through a broker gives you one minutes-long trace in which the publisher is a sliver too thin to see, and showed when span links are the better design.

[Bobur Umurzokov](https://www.conf42.com/Observability_2023_Bobur_Umurzokov_api_gateway_plugins) of Apache APISIX moved instrumentation to the edge: three gateway plugins gave an ASP.NET Core API logs, metrics and traces without the service changing a line.

## Can tests and pipelines see too?

Several talks pulled observability left. [Adnan Rahic](https://www.conf42.com/Observability_2023_Adnan_Rahic_observabilitydriven_development) of Tracetest made the case for observability-driven development: the distributed tracing you already have becomes the source of assertions for integration tests across microservices, which is where testing usually hurts most. [Adam Furmanek](https://www.conf42.com/Observability_2023_Adam_Furmanek_missing_chapter_ci_playbook_database) of Metis pointed at the missing chapter of most CI playbooks, database guardrails, because a query that passes every test can still behave very differently against production data.

[Eyal Trabelsi](https://www.conf42.com/Observability_2023_Eyal_Trabelsi_debug_sql_queries) of Bigabid went further into the database. Most tools look at query performance; he wanted correctness, used execution plans to trace what happens beneath the surface, and showed queryflow, an early tool of his own for the job. [Shai Almog](https://www.conf42.com/Observability_2023_Shai_Almog_developer_forth_pillar) of debugagent.com proposed a fourth pillar, developer observability, so adding a log line to production stops requiring a PR, a review, a CI run and a deploy.

## SLOs that survive a thousand engineers

[Fred Moyer](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) gave the greatest-hits version of years of rolling SLOs out to organisations of more than 1,000 engineers: formulas both humans and code can parse, an explicit time range on every objective, and raw histograms instead of percentiles, since averaging two servers' p95 latencies can be off by almost 100%. If you only watch one talk from this event, this is a strong candidate.

## Serverless ships without alarms

Two talks started from the same AWS disappointment. [Diren Akkoc](https://www.conf42.com/Observability_2023_Diren_Akkoc_slic_watch) of fourTheorem showed SLIC Watch, an open-source plugin that reads the CloudFormation template at deploy time and adds dashboards and alarms, because CloudWatch gives a fresh serverless app plenty of metrics and exactly zero alarms. [Pawel Piwosz](https://www.conf42.com/Observability_2023_Pawel_Piwosz_use_the_observability__luke) of Spacelift walked a Lambda from near-useless defaults to X-Ray tracing, Lambda Insights for cold starts, structured logs with trace IDs and Powertools in the code.

## Runtime security is observability too

[Thomas Labarussias](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications) of Sysdig picked up where image scanning stops: Falco watches system calls through an eBPF probe, catches the container that spawns a shell and installs curl, and Falcosidekick turns the alert into a notification or an automated reaction. He created Falcosidekick, so this was a tour from someone who built a good part of the ecosystem.

## Start from the business, and from the basics

The architecture talks argued about order. [Aswin Kumar](https://www.conf42.com/Observability_2023_Aswin_Kumar_intelligent_business_architecture_approach) of Infosys Limited would start from business processes like procure-to-pay and work down to the monitoring, so a slow API can be tied to the function it hurts. [Sameer Paradkar](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring) of Eviden laid out an enterprise platform as a pipeline from OpenTelemetry signals to AIOps. [Alejandro Mercado](https://www.conf42.com/Observability_2023_Alejandro_Mercado_unlocking_gitops) of KMMX argued that GitOps is a reconciliation loop, and a loop that can't observe actual state can't reconcile, with an Argo CD demo of drift.

[Gareth Emslie](https://www.conf42.com/Observability_2023_Gareth_Emslie_exploring_chatgpt) of Dynatrace took an early look at ChatGPT for operations: useful, non-deterministic, no panacea, and only as good as the prompts. [Ritvi Mishra](https://www.conf42.com/Observability_2023_Ritvi_Mishra_generative_art_rising_wave) of Major League Hacking gave the event its true 101, explaining observability with a class monitor and a teacher, then building a learning project on the RisingWave streaming database and generative art.

## Sponsors and what came next

Thanks to the silver sponsors [Bigabid](https://www.bigabid.com/), [Debugagent](https://youtube.com/@debugagent), [Kloudfuse](https://www.kloudfuse.com/try-it-out), [Liquid Reply](https://www.reply.com/liquid-reply/it/), [Metis](https://www.metisdata.io/) and [Tracetest](https://tracetest.io/), most of whom also had a speaker on the lineup, to newsletter partner [unpack.tech](https://www.unpack.tech/), and to media partners including [Manning](https://www.manning.com) and [Packt](https://www.packtpub.com/).

The series returned as [Conf42 Observability 2024](https://www.conf42.com/obs2024) on June 13, 2024. The logs presumably still outnumbered the traces.
