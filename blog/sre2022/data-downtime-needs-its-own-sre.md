# Stale dashboards are downtime too, so data needs its own SRE

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/data-downtime-needs-its-own-sre

In short: Miriah Peterson (Weave) at Conf42 Site Reliability Engineering 2022 on data reliability engineering, data downtime and SLOs for pipelines

Web services brag about five nines; data rarely gets close. Miriah Peterson, Senior Data Reliability Engineer at Weave, argued at Conf42 Site Reliability Engineering 2022 that the fix is to treat data systems as an engineering problem and borrow the SRE playbook: define data downtime, measure it with the golden signals, and wrap pipelines in SLAs, SLOs and SLIs. Her second claim is about people: the pipelines in the middle of a modern data stack need a specialist who is neither a DBA nor a classic SRE.

It is a short, clear introduction, about twenty minutes, with one worked example you can copy.

## What counts as data downtime?

Reliable data is more than an available database. Peterson lists accuracy, freshness, latency, availability, duplication and missing data. For downtime she uses the definition from Barr Moses, CEO of the data observability company Monte Carlo: any period when your data is partial, erroneous, missing or otherwise inaccurate. A dashboard that loads fine but shows last Tuesday's numbers is down.

As with services, the target is not 100%. She quotes *Database Reliability Engineering* by Laine Campbell and Charity Majors on systems without failures becoming brittle, and argues for error budgets that give a trained team room to respond before consumers notice.

## The golden signals, applied to data

Latency, traffic, errors and saturation map neatly onto data services: queries on a store taking too long, a model taking too long to train, a data gateway with unexpected latency, an API gateway returning 400s and 500s it shouldn't, a service with more or less traffic than expected. Metrics and metadata become the picture; anomalies become alerts worth investigating.

## A pipeline SLO you can steal

Her example is a pipeline that pulls CRM data, trains a lead-scoring model and publishes revenue dashboards for sales leaders.

- **SLA**: the revenue dashboard has data no older than one day.
- **SLO**: the pipeline extracts from the CRM and completes transforms, training and analysis at least once a day, and can be triggered manually if something fails.
- **SLIs**: errors in the pipeline (training didn't finish, a transform didn't run, the CRM connection failed) and timeouts on the CRM or on writes to the data store, each alerting someone that manual intervention is needed.

The point of the gap between SLO and SLA is time: the automation fails, the alert fires, and a human reruns the job before the 24 hours are up and anyone in sales notices.

## Who owns reliability for which data?

Peterson splits data work into three stacks. The **software data stack** (databases behind microservices, caches, browser storage) belongs to SREs. The **enterprise data stack** (large distributed databases, warehouses for BI, SAP and Oracle) belongs to DBAs or database reliability engineers who can shard and tune queries. The **modern data stack** is everything else: ETL for data scientists, ML pipelines, data gateways guarding golden datasets in a data mesh. That is where she places the data reliability engineer, with skills in ingress and egress, streaming and batch transformations, storage varieties, governance, analysis, automation, monitoring and architecture. Her phrase is data in motion rather than data at rest.

"Any service that relies on data to function needs to have some kind of data reliability in place," Peterson said at Conf42 Site Reliability Engineering 2022. As analytics data ends up inside software products and ML models ship to production with back-end teams, she says the work can move from trivial to a hard requirement quickly.

## Who should watch

Data engineers being paged for stale dashboards, and SREs who have just inherited a pipeline. If you already run data SLOs, the talk is a quick confirmation; if you don't, the CRM example is a template for your first one.

## Related Conf42 talks

- Agita Jaunzeme on [DataOps and data mesh best practices](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh) at Conf42 DevOps 2023.
- David Joyce on [scalable data pipelines with Argo Workflows](https://www.conf42.com/Kube_Native_2022_David_Joyce_scalable_data_pipelines_argo_workflows).
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies), also at Conf42 SRE 2022.

[Watch Miriah Peterson's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Miriah_Peterson_data_reliability_engineering)

[Watch the talk on YouTube](https://youtu.be/XKMpl2b4jOk).

## Watch the talk

[What is Data Reliability Engineering? and Why it is Crucial to any Data Organization?](https://www.conf42.com/Site_Reliability_Engineering_2022_Miriah_Peterson_data_reliability_engineering) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
