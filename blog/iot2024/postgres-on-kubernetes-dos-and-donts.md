# Postgres loves Kubernetes, as long as storage and huge pages are right

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/postgres-on-kubernetes-dos-and-donts

In short: Chris Engelbert (simplyblock) at Conf42 IoT 2024 on running PostgreSQL on Kubernetes - storage, backups, huge pages, pooling and operators

People keep reading his title slide as "Postgres: don't do Kubernetes", and Chris Engelbert keeps correcting them. At Conf42 Internet of Things (IoT) 2024, the Chief Developer Advocate at simplyblock (with Ubisoft, Hazelcast, Instana and Timescale on his CV) argued that running PostgreSQL on Kubernetes is a good idea today, then spent the rest of the talk on what you have to get right: storage, backups, huge pages, connection pooling, an operator, and dedicated nodes.

"From my perspective, Postgres really loves Kubernetes," Chris Engelbert said at Conf42 IoT 2024. It's a dense, opinionated, practical talk with links to go deeper, and one of the strongest of the event.

## What does the internet think is wrong with it?

He opens with a Family Feud round sourced from X ("always ask for a friend"). Kubernetes wasn't designed for databases: true ten years ago, when it was stateless-only, but stateful support arrived years ago. Persistent storage is too slow: depends on what you plug in; a USB stick behind a persistent volume will indeed be slow. Nobody understands Kubernetes: partly fair, and if you understand none of it, don't run anything on it. Databases and applications should be separated: agreed, and not an argument against Kubernetes. The one he concedes is extra indirection, which is lovely until something breaks and you have to find where.

## Why bother at all?

His reasons: avoiding cloud vendor lock-in (managed services like RDS serve the mainstream, and the moment you need a less common extension, Timescale for instance, you may get an old or limited version), faster time to market and lower cost through automation, one deployment model for apps and databases, and easy read replicas. At his own IoT startup, clevabit, metrics arrived every 10 seconds but were averaged per minute anyway, so replica lag didn't matter: writes went to the primary and queries were spread across all nodes.

## The boring parts that aren't optional

- **Encrypt everything.** TLS in transit, encryption at rest, secrets in Kubernetes Secrets, cert-manager or your cloud's credential management.
- **Real backups.** Not pg_dump, which isn't a backup tool, and no home-grown scripts. Continuous backup of the write-ahead log plus snapshots with pgBackRest or Barman, stored on object storage, never on your own nodes (a MinIO in the same cluster doesn't count).
- **Test the backups regularly.** His team did it weekly by scaling the Patroni cluster up by one replica: it restored from backup, streamed the rest via replication and joined. Once it served requests they knew the backups worked, then scaled back down.
- **Plan upgrades.** A major Postgres upgrade with pg_upgrade needs both versions in the image and double the storage for a while. Managed Kubernetes supports only recent versions, so expect a cluster upgrade roughly once a year.

## What's actually different on Kubernetes?

Postgres configuration itself barely changes; just size shared_buffers, work_mem and friends to the container limits, and hire a consultant if you don't know them. The real differences:

**Storage.** Use a CSI driver that supports encryption at rest, high IOPS and low latency (SSD or NVMe, so probably not NFS). He favours disaggregated storage, since databases grow in data faster than in compute, and snapshots and clones let you run heavy reports on a throwaway copy. He found around 150 CSI drivers and catalogued their features at storageclass.info.

**Resources and huge pages.** Requests, limits and quotas take a while to understand. Huge pages have to be configured three times: on the worker node's kernel (ideally reserving memory at boot), in the pod spec, and in Postgres.

**HA and pooling.** Use a cluster manager for automatic failover; he recommends Patroni, from Zalando. "I would claim never run Postgres without connection pooling at all," he said, since opening connections is expensive in Postgres and serverless makes it worse. He prefers Pgpool-II over PgBouncer; watch out for writes hiding behind SELECT, such as Timescale's create_hypertable.

**Guard rails.** Network policies, RBAC, and policy managers like OPA or Kyverno to stop random containers mounting database volumes. Be careful with deny-all defaults, though: he heard of a Kyverno setup that locked itself out of the Kubernetes API. Observability with Prometheus plus a proper log pipeline.

## Pick an operator, then give it its own nodes

Helm charts handle day one; operators handle day two. His shortlist: CloudNativePG and StackGres from OnGres, with Crunchy Postgres for Kubernetes, the Zalando operator, and KubeDB if you're still on 9.6. StackGres ticked every box in his comparison, including loading extensions into images on the fly. For a database of any size, use a dedicated node pool, pin and taint, and use Kubernetes for automation, not overprovisioning. His closing borrows Kelsey Hightower: Kubernetes won't magically turn Postgres into Cloud SQL.

## Who should watch

Anyone running, or being told to run, Postgres on Kubernetes. Bring a notebook.

## Related Conf42 talks

- Guillermo Ruiz on [PostgreSQL on Kubernetes on a Raspberry Pi](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql) at Conf42 IoT 2024.
- Amarachi Iheanacho on [tuning Postgres on Kubernetes](https://www.conf42.com/Database_DevOps_2026_Amarachi_Iheanacho_postgres_k8s_tuning) at Conf42 Database DevOps 2026.
- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) at Conf42 DevOps 2024.

[Watch Chris Engelbert's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Chris_Engelbert_kubernetes_postgresql_cluster)

[Watch the talk on YouTube](https://youtu.be/2Eg2cf7aHA0).

## Watch the talk

[PostgreSQL on Kubernetes: Dos and Don'ts](https://www.conf42.com/Internet_of_Things_IoT_2024_Chris_Engelbert_kubernetes_postgresql_cluster) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
