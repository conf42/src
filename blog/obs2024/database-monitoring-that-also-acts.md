# Database monitoring should end in a fix, not another graph

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/database-monitoring-that-also-acts

In short: Divine Odazie (Severalnines) at Conf42 Observability 2024 on swapping graph overload for advisors, alarms and auto-recovery in ClusterControl

Dashboards full of database graphs help the DBA who built them and few others. At Conf42 Observability 2024, Divine Odazie, Technology Evangelist at Severalnines, argues that developers who now own most of their environment need fewer charts and more answers: what broke, why, and a button to fix it. His vehicle for the argument is Severalnines' own ClusterControl, shown in a live demo where a primary PostgreSQL node goes down and the report afterwards shows zero minutes of downtime.

It is a product talk, and it says so. The value for non-users is the checklist of what a database observability tool should do beyond drawing lines.

## What's wrong with legacy database monitoring?

Divine names three limitations. Graph overload: tools capture everything and visualise it beautifully, but "most developers don't understand most of the metrics", he said at Conf42 Observability 2024. Limited database support: organisations run PostgreSQL, MySQL, Redis and more, and a tool per engine means a pile of tabs and more cognitive load. And visibility without action: the tool tells you a replica is broken, then you go elsewhere to repair it.

## What should the tool cover?

His list, mapped onto ClusterControl's features:

- **Holistic dashboards**: a cluster overview plus database-specific views (SELECT/INSERT/UPDATE/DELETE rates, active and idle sessions) and server metrics like load, disk IOPS, network and uptime.
- **Load balancer monitoring**: traffic distribution, response time, health checks, latency and error rates for the proxy in front of the database, which he says many tools skip.
- **Performance monitoring**: advisors that come with a status and a justification, daily database and table growth, configuration variables, long-running transactions and deadlocks.
- **Query monitoring**: top queries by occurrence or execution time, outliers that run longer than normal, current connections.
- **Fault detection and response**: alarms with recommendations, automatic failover, self-healing and scaling from the same console.
- **Activity center and reports**: alarms, jobs and audit logs of who did what, plus scheduled availability, backup, schema change, capacity and incident reports you can email to yourself before a Monday morning.

ClusterControl is self-hosted, has a free community edition, uses Prometheus under the hood (with Grafana available for custom dashboards) and can be driven with Terraform, Ansible or Puppet.

## What does the demo show?

The demo environment runs two imported clusters, a MySQL Galera cluster and a PostgreSQL primary-replica pair, 17 nodes in all, including ProxySQL and Prometheus nodes. Zooming one graph zooms the rest to the same window, and the ProxySQL view shows one writer node and two backup nodes.

The advisors are the most hands-on part. One flags table access without an index on a test database with around 7,000 I/O operations. Advisors are scripts in ClusterControl's own JavaScript-like language, so Divine opens the CPU advisor, changes its threshold, recompiles, and watches the excessive-CPU warning appear, then sets it back to 90.

Then come the failures. He SSHes into the Galera primary straight from the console, runs a sleep query, and a long-running query alarm appears within seconds with the query text and a tuning recommendation. On the PostgreSQL cluster he stops the primary with auto-recovery on: a critical cluster failure alarm fires, the replica is promoted, the old primary comes back as replica, and the alarm clears. The availability report he generates afterwards shows 99.98% availability and zero minutes of downtime for the period.

## Who uses it?

He closes with two case studies: Westpay, a Swedish fintech whose team spent hours manually tweaking systems and worried about key-person dependence, and HolidayPirates, for whom managing, monitoring and scaling databases took too much time. Severalnines puts ClusterControl at 200+ organisations.

## Who should watch

Teams running several open-source database engines who are tired of stitching monitoring and repair together, and developers who inherited a database and its dashboards without inheriting a DBA. If you want a vendor-neutral survey, this isn't it.

## Related Conf42 talks

- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) at Conf42 DevOps 2024.
- George Hantzaras and Dan Mckean on [self-service DBaaS in an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform).
- Costa Tsaousis on [Netdata's distributed observability pipeline](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges) at the same event.

[Watch Divine Odazie's talk](https://www.conf42.com/Observability_2024_Divine_Odazie_metrics_tsunami_troubleshooting)

[Watch the talk on YouTube](https://youtu.be/SeH45vvAAfY).

## Watch the talk

[From Metrics Tsunami to Actionable Insights: Simplifying Database Troubleshooting](https://www.conf42.com/Observability_2024_Divine_Odazie_metrics_tsunami_troubleshooting) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
