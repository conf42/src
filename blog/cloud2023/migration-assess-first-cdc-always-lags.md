# Every migration lags its source, so plan the lag on purpose

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/migration-assess-first-cdc-always-lags

In short: Sindhuja Nagarajan (Chargebee) at Conf42 Cloud Native 2023 on a process-first playbook for data, cloud and SaaS migrations, change data capture included

A migration means running two systems at once: double the infrastructure and double the operational problems, until the old one is finally switched off. At Conf42 Cloud Native 2023, Sindhuja Nagarajan, Data Migration and Data Engineering Lead at Chargebee, offers a process-first way to think about them. Whatever you are moving, database, cloud, application, SaaS business process or storage, the same problems come back and the same systematic answers apply.

She is upfront that it is not a deep technical talk. "This is fully process driven," Sindhuja Nagarajan said at Conf42 Cloud Native 2023. Think of it as a checklist from someone who has run these projects, especially business-process migrations between SaaS tools, which she calls her specialty.

## Assess first, plan next

Her first rule is to inventory before you plan. List environments, dependencies, server types and CI/CD pipelines, not just the front end and the back end. Her warning is about the small script nobody mentions that keeps something vital running: if it is not in the assessment, it will not be in the new environment either.

Then plan end to end. Moving the data and pointing the application at the new target is not the plan. The plan is how business as usual (BAU) runs on the target, which problems from the source you fix on the way, how users of every kind are onboarded and tested, and how CI/CD changes. Security and governance shape every decision, down to physically moving a storage disk. Her slides add a mantra that rings true: execution is the easiest part.

## Test in phases, then audit

Build a pipeline, transform, test, repeat. Bring in UAT and beta users, and test for every persona: database administrators, application administrators and end users, with enough data to prove the target can run BAU. For storage, test at byte level. Open the business reports and check they make sense to a layperson as well as an administrator. Then finish every migration with a post-migration audit.

## Why can't the target ever catch up?

Change data capture is, in her words, the most fundamental problem. The source keeps changing while you migrate, sometimes for months of parallel running, and you have to move that delta too. There are two main approaches:

- **Log based:** read the source's logs, reverse-engineer the changes and apply them to the target.
- **Query based:** query for changes made between the last run's timestamp and now, and copy them over.

Her honest point is that you will always lag the source; the question is how small and controlled that lag is when you cut over, minutes or seconds with minimal data loss. Many databases and cloud services ship prebuilt CDC pipelines. Your other choice is offline (stop the source, bring the target up, move the remaining delta) or online, service by service.

## Database and cloud specifics

For database migrations, her slides list three properties: complete (all specified data arrives), duplicate free (each record migrated exactly once, which matters most when you use the migration to clean up indexes or schema), and ordered (changes applied in the order they happened at the source). Plenty of ETL tools exist, from free to fully featured.

For cloud migrations she organises everything around the six Rs: rehost (lift and shift, good between equivalent cloud providers), replatform (CI/CD, automated testing, containers), repurchase (swap an old e-commerce system for a SaaS one), retain, retire and refactor. For a startup, she jokes, if you are not building in the cloud, where are you building?

One caveat: the recording ends in the middle of the six Rs, so the later sections on application, business-process and storage migrations appear only in her slides (online versus offline storage moves, encryption in transit and at rest, persona testing and audit again).

## Who should watch

Engineers and leads facing their first big migration who want a structured checklist rather than a tool tutorial. If you have already lived through a CDC cutover, you will mostly be nodding along.

## Related Conf42 talks

- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).
- Rotem Tamir on [reliable database schema migrations](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations).
- JJ Asghar on [the stumbling blocks of migrating a monolith to cloud native](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks).

[Watch Sindhuja Nagarajan's talk](https://www.conf42.com/Cloud_Native_2023_Sindhuja_Nagarajan_solving_migration_pipelines)

[Watch the talk on YouTube](https://youtu.be/m7REpUKRRTM).

## Watch the talk

[Solving Migration Pipelines](https://www.conf42.com/Cloud_Native_2023_Sindhuja_Nagarajan_solving_migration_pipelines) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
