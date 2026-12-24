# A decade on Amazon RDS as a non-DBA, and what broke

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/amazon-rds-lessons-non-dba-decade

In short: Renato Losio of Funambol at Conf42 SRE 2025 on storage autoscaling traps, backup costs, Graviton crashes, blue-green surprises and cold replicas on RDS.

Managed databases are managed right up until the moment an ALTER TABLE triggers storage autoscaling and eats the IOPS you needed to finish it. At Conf42 SRE 2025, Renato Losio, Principal Cloud Architect at Funambol, shared lessons from running production databases on Amazon RDS since 2011 without being a DBA, most of them learned through AWS support tickets.

This is the best kind of experience talk: specific failures, the reason behind each, and what he does differently now. If you run MySQL on RDS or Aurora, budget the full half hour.

## Why a Java developer picked RDS

Renato started as a Java developer who could install MySQL but had no idea how to run failover or replicas. Multi-AZ was the hook: one endpoint, and AWS handles replication, failover and backups. Back then RDS offered MySQL 5.1, magnetic storage and little else. Today's choice of engines, storage classes and instance families is better and cheaper, which leads to his first lesson: keep iterating. If your database deployment hasn't changed in two or three years, you're probably missing savings.

His second lesson is to use AWS support as a design review. Before a storage change that is slow or hard to revert, write the plan down and ask support what could go wrong.

## Storage autoscaling during an optimize is a trap

His most painful example: running OPTIMIZE or a copying ALTER TABLE on a large table pushed free storage below the threshold, autoscaling kicked in and added terabytes he didn't need, and the storage operation competed for IOPS with the very job that triggered it. Shrinking storage back is hard. Lesson: disable autoscaling before heavy schema work, and remember the table copy needs free space roughly the size of the table, plus binary logs if a replica is paused.

He covers three ways to make the change: directly on the primary, on a replica with replication paused and then swapped, or with RDS Blue/Green deployments. Tools like Percona's pt-online-schema-change help control the load.

## CPU is overrated, backups are not

A cost chart from one of his production databases shows backup costs almost matching CPU. RDS backups are incremental, but if writes are scattered across a fragmented table, each increment is large. Optimising tables cut the backup bill noticeably, in his example on the order of a couple of thousand euros a month.

## Graviton is transparent until your parameter group isn't

Moving from Intel to Graviton on RDS is a console switch, and he adopted early. Then an instance crashed. Beyond a bug, the real cause was memory: tuning such as an aggressive InnoDB buffer pool had been set for Intel instance memory ratios, and his own CloudWatch-driven autoscaling logic ran out of memory before it could scale. Lesson: don't over-tune the parameter group for short-term gain, and keep memory settings relative to the instance class.

## Smaller traps worth knowing

- **Aurora migration via replica** requires Aurora to support your MySQL minor version, which lags community releases. Stay on a minor Aurora supports if you want that escape hatch.
- **gp3 vs gp2**: same price; gp3 gives 12,000 IOPS above 400 GB and lets you tune throughput separately. Prefer io2 over io1 at the same price, and watch out for staging copies inheriting provisioned IOPS.
- **Blue/Green** loses Performance Insights history from the old instance, and backups of the retired instance follow their own retention clock.
- **New replicas start cold.** Data loads lazily from S3, lag can take hours or days to reach zero, and switching to a cold instance gave him hours of degraded performance.

## Benchmarks lie

His closing experiment inserts rows one at a time from a stored function. RDS MySQL took 5 minutes 49 seconds; Aurora took 2.7 seconds, purely from the storage layer. MariaDB matched MySQL, and io2 Block Express more than halved the io1 time. His point is that you can get wild results from simple benchmarks, so ask who ran one and what they want to sell you.

## Who should watch

Anyone running RDS or Aurora in production, especially without a dedicated DBA. Expect to leave with a checklist.

## Related Conf42 talks

- [Lukas Vileikis on billions of records in MySQL](https://www.conf42.com/Platform_Engineering_2024_Lukas_Vileikis_mysql_records_lessons).
- [Alejandro Duarte on whether MariaDB is just a fork of MySQL](https://www.conf42.com/DevOps_2024_Alejandro_Duarte_mariadb_fork_mysql).
- [Ahmed Tariq on schema migrations in CI/CD](https://www.conf42.com/Database_DevOps_2026_Ahmed_Tariq_postgres_mysql_scaling).

[Watch Renato Losio's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Renato_Losio_things_fall_apart) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/FYaK3g5uj8g).

## Watch the talk

[Things Fall Apart: Navigating Managed Databases for Over a Decade as a Non-DBA](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Renato_Losio_things_fall_apart) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
