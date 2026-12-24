# Who owns the failover? Chaos-testing HA databases on Kubernetes

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/ha-database-kubernetes-chaos-testing

In short: Mayank Gupta (Broadcom) at Conf42 Chaos Engineering 2026 on who owns what in an HA database on Kubernetes and which failures to inject.

When a database pod dies on Kubernetes, three different things start reacting: Kubernetes, the database operator and the database engine. At Conf42 Chaos Engineering 2026, Mayank Gupta of Broadcom, who has close to twenty years in software design and development, argues that knowing who owns which part of the recovery is what lets you diagnose a failure quickly, and that the only honest way to learn your numbers is to inject each failure in pre-production and write them down.

His examples come from several HA clusters he deployed for the talk using Percona operators for Postgres, MySQL InnoDB cluster and XtraDB, and the slides show configuration settings you can tune for each. It is a walkthrough more than a single-claim talk, so think of it as a field guide.

## Who owns what in an HA database cluster?

The typical setup is an application talking to a proxy (a router in InnoDB cluster, a proxy or pooler elsewhere) in front of a three-node cluster: one primary, two replicas, each with its own persistent volume. The application sees only the proxy. Mayank splits responsibility three ways:

- **Kubernetes** owns infrastructure: scheduling pods, volumes and mounts, secrets and certificates, and the probes (liveness, readiness). If a check fails it restarts or replaces the pod.
- **The operator** owns the database lifecycle: bootstrapping a fresh pod with data and schema, scaling to the configured topology, rolling upgrades with replicas first and then a switchover.
- **The database engine** owns the internals: choosing a new primary from the replicas by replication state, changing roles in metadata, and replicating in the background.

He gives rough failure-detection times: the Percona Postgres operator under 30 seconds, the MySQL operator about 5 to 10 seconds, and XtraDB about 5 seconds. Detection is only the start, since promotion and routing follow. He also notes the trade-off: detect too eagerly and you can lose in-flight data.

## Which failures should you inject?

He walks a list, each with a way to test it:

- **Node dies:** kill the primary or a replica and record how long healing takes.
- **Stuck volume:** equivalent to the pod being gone; check storage settings so Kubernetes restarts the pod and the operator promotes a replica.
- **Network partition and overlap:** during a failover, two primaries can briefly accept traffic, and writes to the old one are lost. Make sure the old primary shuts down before the new one bootstraps.
- **Control plane outage:** the app keeps working, but nobody is there to fix the next failure, so run more than one operator replica and test by killing it during a long-running query.
- **Probes and resource limits:** inject failing probes, and alert at 70 and 85 percent memory instead of waiting for 100.
- **Stale routing:** the router is a single pod in front of everything, so give it replicas and probes too.
- **Planned disruption:** run a long query on the primary and attempt a rolling upgrade; Kubernetes should not take it down mid-work.
- **Background killers:** expired certificates, a full disk, a full cluster crash.

## What should you take away?

His rule: stop the old primary before promoting a new one in order to avoid the overlap. Keep at least one replica for quorum, since "there has to be someone available, not only one". Build a table of failure, how to inject it, who fixes it, your measured time and the exact commands you ran, with plenty of logging at every milestone, so that "nothing is a surprise" when production fails. You cannot promise nothing will fail, he says, but you can arrive with a tested fix.

## Who should watch

Teams running Postgres or MySQL on Kubernetes with an operator, or about to. It is introductory to intermediate and configuration-heavy; the value is the checklist. Skip it if you want benchmark results, since the timings are examples to rerun in your environment.

Related Conf42 talks: [Beyond Killing Pods: Chaos Engineering for Kubernetes and Microservices](https://www.conf42.com/Chaos_Engineering_2026_Madhumanti_Majumdar_kubernetes_microservices_pods) by Madhumanti Majumdar of Walmart, [Surviving a 300% Flash Crowd](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) by Amit Singh Negi of T-Mobile, and [Your Backup Is Not Your Recovery](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery) by Praveen Kumar Gopalakrishnan of Salesforce.

[Watch Mayank Gupta's talk](https://www.conf42.com/Chaos_Engineering_2026_Mayank_Gupta_kubernetes_database_ha) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

## Watch the talk

[Surviving Kubernetes Failures: HA Database Design and Chaos Testing](https://www.conf42.com/Chaos_Engineering_2026_Mayank_Gupta_kubernetes_database_ha) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
