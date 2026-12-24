# Kanister turns your backup scripts into Kubernetes custom resources

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/kanister-blueprints-actionsets-backup-restore

In short: Daniil Fedotov (Kasten by Veeam) at Conf42 Kube Native 2024 on Kanister, the CNCF project that runs application-consistent backup and restore as CRDs

Every team has a backup script that only one person understands. At Conf42 Kube Native 2024, Daniil Fedotov, Senior Open Source Engineer at Kasten by Veeam, shows how Kanister, a CNCF sandbox project, moves that script into Kubernetes: Blueprints describe what to do, ActionSets run it and keep a log, and Profiles say where the data goes. The demo backs up an Amazon RDS Postgres database to S3, drops a table, and brings it back.

## Why back up Kubernetes at all?

Daniil starts by knocking down four myths. Everything is stateless: no, the cluster and its configuration have state (secrets, RBAC, DNS), and his slides cite a CNCF study from 2020 with 55% of respondents running stateful workloads. GitOps will recreate everything: it recreates the application, not the data, and audits, forensics and point-in-time recovery still need copies. My cloud provider backs it up: providers explicitly tell you to set up your own disaster recovery and export your data, and accounts do get lost. And etcd backups protect you: in his words, restoring etcd almost never gets applications back into the desired state.

Add the 3-2-1 rule (multiple copies, different media, one off-site) and you have to move data out of the cluster it lives in, which is harder than it sounds.

## What makes it harder than backing up a VM?

Cloud native applications span many domains and moving parts. Data might sit in a managed cloud database, in a separate namespace, or right next to the application code. Backups come in flavours: storage snapshots that are only crash-consistent, snapshots with freeze hooks, data-service dumps with pg_dump or mongodump, and application-centric backups that coordinate all of the above, including scaling workloads down and back up. Most cloud tools do exactly one of those things, such as an RDS snapshot or a volume snapshot.

## Blueprints, ActionSets and Profiles

Kanister, created by Kasten and launched at KubeCon NA in 2017, was accepted into the CNCF sandbox in September 2023. Installed by a Helm chart, its controller adds three custom resources:

- **Blueprint**: the template for actions such as backup, restore and delete. Each action has phases that run sequentially, and each phase executes a function, for example scaling a workload or creating an RDS snapshot.
- **ActionSet**: a command to run an action. It references a Blueprint, fills its template values, points at an object (a ConfigMap, StatefulSet or Deployment) and a Profile, and records the status of every phase plus the artifacts produced.
- **Profile**: the destination, such as an S3 bucket, S3-compatible storage, Azure Blob or Google Cloud Storage.

The neat consequence is that ActionSets become your log of operations, stored in the cluster: what ran, against which Blueprint, where the data went, which artifacts came out and when.

## The demo: drop a table, restore it

The setup is an RDS Postgres database, a cluster with a database client and a ConfigMap pointing at RDS, Kanister with access to an S3 bucket. Daniil seeds a table, installs Kanister with Helm, applies the RDS Postgres Blueprint from the Kanister repository, creates a Profile, and uses the kanctl helper to create a backup ActionSet. The artifact lands in S3.

Then he drops the table, which he argues is a more realistic disaster than disk corruption.

"In the real world people drop tables all the time," Daniil Fedotov said at Conf42 Kube Native 2024.

The restore is one kanctl command that creates a new ActionSet from the backup one, inheriting its Blueprint, Profile and artifacts. The table comes back. Everything ran on Kubernetes runners, with no extra machines and nothing executed locally.

## Who should watch

Platform engineers running stateful services on Kubernetes, anyone with databases outside the cluster but applications inside it, and teams whose backup story today is a cron job and hope. Kanister functions also cover KubeExec and KubeTask for arbitrary commands, PVC data, volume snapshots and Amazon RDS.

## Related Conf42 talks

- Rotem Tamir on [reliable database schema migrations](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations), also at Conf42 Kube Native 2024.
- Srihari Pakalapati on [ransomware readiness and backup](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srihari_Pakalapati_ransomware_readiness_backup) at Conf42 SRE 2025.
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.

[Watch Daniil Fedotov's talk](https://www.conf42.com/Kube_Native_2024_Daniil_Fedotov_cloud_native_data_protection_organization)

[Watch the talk on YouTube](https://youtu.be/AB-b4ScpPNQ).

## Watch the talk

[Using cloud native approach to organize data protection](https://www.conf42.com/Kube_Native_2024_Daniil_Fedotov_cloud_native_data_protection_organization) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
