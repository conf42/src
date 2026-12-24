# The SQL Server failover setting a chaos experiment caught

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/chaos-engineering-sql-server-availability-groups

In short: Andrew Pruski (Channel Advisor) at Conf42 Chaos Engineering 2020 on chaos experiments for SQL Server availability groups, backups and SQL on Kubernetes

Failing over an availability group with T-SQL proves very little. Switching off the primary does. At Conf42 Chaos Engineering 2020, [Andrew Pruski](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server), SQL Server DBA at Channel Advisor and Microsoft Data Platform MVP, ran exactly that experiment live in an Azure lab, watched it fail the second time, and found a default cluster setting he then went and fixed in his own production instances.

His argument is that DBAs are natural chaos engineers already: they don't just take backups, they verify them and practise restores against an RPO and RTO. Chaos engineering is that habit applied to everything else.

## Where do you find the failures worth testing?

Pruski recommends two starting points. A past incident analysis (or, borrowing Russ Miles' term from earlier in the day, a past surprise analysis) finds failures that have happened and the mitigations put in place, so you test something that will actually come up. A likelihood-impact map ranks every failure you can think of. People tend to be overly optimistic or overly pessimistic, so if everything clumps at one end, do it again until three or four candidates sit in the red.

His SQL Server candidates come with war stories:

- **High availability.** A two-node Always On availability group with automatic failover. The realistic test isn't `ALTER AVAILABILITY GROUP ... FAILOVER`; it's killing the primary.
- **Monitoring.** A runaway query filling the transaction log stops all writes. You know what SQL Server will do; the experiment is whether you got a growth warning before the full-log alert.
- **Restores.** Years ago, on SQL Server 2005, a third-party compression tool's "instant restore" on a three-terabyte database sat at 99% for five hours and then failed. He hadn't tested restores with that feature. Now he runs the dbatools PowerShell module on a separate server to restore random databases from backup and flag problems.
- **User error.** A friend's `UPDATE` without a `WHERE` clause applied a 15% discount to every transaction the company made for about half an hour. The fix tested the process, not the database: read-only access for everyday accounts, separate SQL logins for changes, and SSMSBoost warning about unqualified updates (until everyone learned to click OK).
- **Disaster recovery.** Unlikely, high impact, and real: an ex-colleague's data centre lost power about two months earlier, there was no DR plan, and they were down for four hours.

His last item is the strange one: is there anything else you haven't thought of? The way to answer it is to ask sysadmins, network admins, database developers and end users.

## The experiment that failed

The hypothesis: if the primary node fails, the availability group listener, the endpoint applications connect to, stays online. The method: stop the database engine service on the primary rather than a polite T-SQL failover. The steady state check is a PowerShell `Test-NetConnection` against the listener wrapped in a Pester test. Rollback in a real environment would be point-in-time restores; in the demo, restarting the service.

The first run passed: the group failed over to the second node. The run back failed. The listener stayed offline because of the clustered role's failover settings: a maximum of one failure in a period of six hours, after which the role is left in a failed state. Those are the defaults. Raising the limit to ten made the next run pass.

"I can't really remember the last time I checked that setting for my production SQL instances. And I went and checked and guess what, a couple of them had those default settings," Andrew Pruski said at Conf42 Chaos Engineering 2020. He calls the experiment a little contrived. It still turned up a production fix from a lab.

## SQL Server on Kubernetes, with Space Invaders

To finish, he shows SQL Server 2019 (RC1 at the time) on Kubernetes. On MicroK8s on his laptop he deletes the pod, and Kubernetes notices the running state no longer matches the desired state, starts a new pod with a new IP, and the service still answers. Then, because his boss asked for a GUI with more wow factor, he moves to a ten-pod cluster in Azure and plays KubeInvaders, where the aliens are your pods. It has an automatic mode, and it fires little Kubernetes logos.

In the Q&A he explains it isn't a toy for them: they were running a proof of concept on their own Kubernetes cluster backed by a Pure Storage array, with persistent volumes for system databases and transaction logs, and had already corrupted quite a few databases by killing pods under heavy transactions. That feeds straight back into how fast they can restore.

## Who should watch

DBAs and anyone who owns a stateful service and has only ever failed it over on purpose, in a maintenance window. Also the fastest proof that chaos engineering isn't just for stateless microservices.

## Related Conf42 talks

- [Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot) by John Fletcher and Manuel Wessner at Conf42 Chaos Engineering 2020, which also tours KubeInvaders.
- [Just don't do it – Databases in Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes) by Jan Karremans at Conf42 Cloud Native 2024, the counterpoint on stateful workloads.
- [Effective Observability in PostgreSQL, MySQL, and Other SQL Databases](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) by Adam Furmanek at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/HCy3sjMRvlI).

## Watch the talk

[Chaos Engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
