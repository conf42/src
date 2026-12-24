# How Dropbox replaced SSH-and-grep with Grafana Loki

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/dropbox-loki-from-ssh-to-logs

In short: Alok Ranjan of Dropbox at Conf42 SRE 2025 on moving unstructured logs to Grafana Loki, with per-service tenants, break-glass access and memberlist.

Before Loki, debugging at Dropbox meant SSHing into a host and hoping the logs were still there. At Conf42 Site Reliability Engineering (SRE) 2025, Alok Ranjan, Engineering Manager for the storage platform at Dropbox, told the story of how his team replaced that habit with Grafana Loki, and what it took to run it at Dropbox scale.

This is the best kind of conference talk: real requirements, real alternatives rejected for real reasons, and the operational scars from running the thing afterwards.

## The problem was a seven-day clock

Dropbox had no central solution for unstructured logs, the raw output from first-party code and third-party debug files sitting in local log directories on each host. Developers SSHed into boxes. Hosts were rotated out after seven days, taking their logs with them. Then came the move from standalone hosts to containers, which are even more ephemeral and more awkward to shell into.

So the requirements write themselves: at least a week of retention (the host rotation policy), ingest the entire production stream without changing application code, P99 ingestion under 30 seconds and queries under 10, 99% availability, mTLS from day one, access control by service ownership, encryption at rest, and a way to detect and redact PII if it ever leaks. The starting ingest was about 150 TB a day.

The non-goals are just as sharp. No mandated log format changes, no replacing structured logging, tracing or metrics, no new logging practices imposed on teams. Loki was to be a troubleshooting tool, not a new religion.

## Why not SaaS, cloud, enterprise or build

Ranjan walks through the options. External SaaS was out on cost and on the risk of shipping PII to a third party. Managed cloud logging was too expensive at their scale and the UX fell short. Self-hosted enterprise meant licensing costs plus running it on their own hardware anyway. Building in-house was tempting but not their core competency.

Loki won on low total cost of ownership, Grafana integration (engineers already lived there), a scale-out architecture and native multi-tenancy. The key design choice he explains well: Loki indexes only labels, not full text, so the index stays small. That is also why label cardinality is the thing to police; a trace ID or user ID as a label explodes your stream count.

## Running it: tenants, break glass and a write-heavy cluster

The deployment numbers are striking. Around 10 GB of logs per second, 30 days of retention taking about 10 PB of object storage, around 1,000 tenants, and fewer than one query per second. It is overwhelmingly a write system.

Some choices worth stealing:

- **Their own object store instead of S3** for chunks, cutting data transfer costs enough to raise retention from one week to four. Index files still go to S3.
- **Tenant equals service**, mirroring the existing permission model, with a custom query auth proxy instead of Grafana Enterprise RBAC.
- **Break glass access**: during an incident any user with a justified reason can temporarily read any service's logs, with an audit trail and limits on volume.
- **Write-ahead log disabled** on ingesters, trading durability for availability, plus conservative per-tenant rate limits with alerts and hot-reloaded overrides.

## etcd lost to memberlist

The best war story is the hash ring. Loki stored it in etcd as a single binary blob, and every ingester heartbeat rewrote the whole thing with a compare-and-swap. With a replication factor of three and 201 ingesters, write contention made deploys take hours, pushes failed on availability alerts, and etcd going down caused outages. Switching to memberlist, a gossip protocol that propagates deltas, removed the contention and the single point of failure, at the cost of eventual consistency. Ranjan reports no memberlist issues in the past year and double the ingesters afterwards.

## Who should watch

Anyone running or evaluating Loki at scale, and platform teams who need to replace SSH-based debugging without forcing every team onto a new log format. The talk assumes you know what an ingester is by the second half.

## Related Conf42 talks

- [Logging in the Age of Cost-Cutting: Smart Strategies to Reduce Bills](https://www.conf42.com/Observability_2025_Venkata_Madhu_Prateek_Reddy_Kambala_logging_cost_cutting) by Venkata Madhu Prateek Reddy Kambala is all about the cost side that drove Dropbox's choice.
- [Anonymize application logs in DevOps way](https://www.conf42.com/DevSecOps_2022_Leonid_Yankulin_structured_logging_google_cloud) by Leonid Yankulin covers the PII redaction requirement in depth.
- [Making Logs Work for you with Fluentd](https://www.conf42.com/Cloud_Native_2021_Phil_Wilkins_logs_fluentd) by Phil Wilkins looks at the shipping side of the pipeline.

[Watch Alok Ranjan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Alok_Ranjan_fragmented_logs_unified)

[Watch the talk on YouTube](https://youtu.be/IOgCtHvRwko).

## Watch the talk

[From Fragmented Logs to Unified Insights: A Personal Journey in Scaling Observability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Alok_Ranjan_fragmented_logs_unified) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
