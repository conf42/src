# A one-line enum change, a locked table, and five ways to avoid both

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/atlas-five-strategies-schema-migrations

In short: Rotem Tamir (Ariga) at Conf42 Kube Native 2024 on reliable database schema migrations with schema-as-code, tests and migration linting in Atlas

The pull request was ten lines of migration and one line of model change. It passed CI, the tech lead approved it, and it took production down. At Conf42 Kube Native 2024, Rotem Tamir, Co-Founder and CTO of Ariga and co-maintainer of the open source projects Ent and Atlas, uses that story to argue that schema migrations need the same automation and testing we already give application code, and demos five strategies to get there with Atlas.

It is a vendor talk in the sense that every demo uses Atlas, Ariga's database schema management tool. The strategies themselves are portable.

## What went wrong with the enum?

"It is a developer horror story," Rotem Tamir said at Conf42 Kube Native 2024, and he tells it like one. A developer using the Sequelize ORM in Node.js adds an invited value to a user status enum. On MySQL, changing enum values the wrong way makes the database rewrite the entire table, and the table stays locked for the duration. On a small table that is milliseconds. On a busy production table it is hours: CPU to the roof, 100% error rate on critical endpoints, and no way to stop it, because a rollback only starts after the change completes.

His five whys land on the uncomfortable root cause: there was no automation to verify the change, only human reviewers, and humans approved it.

## Why should teams care beyond one outage?

Because fear of schema changes slows everyone down. Teams that have been burned stop refactoring, batch changes together and move slowly. Rotem's pitch is that reliability and velocity stop being a trade-off once migrations are verified by machines.

## Strategy zero: automate the migration at all

Before the five, a baseline he finds missing in a surprising number of companies: someone connects to production by hand and applies the change before a deploy. It is error prone, slow, unrepeatable, has no audit log, and is unfair to whoever has to do it. In his words, making a manual change on a production database is one of the most stressful things you can do as an engineer.

## The five strategies

1. **Schema as code.** Like Terraform for databases: declare the desired state, let the tool compute the diff and plan the migration. The demo runs `atlas schema apply` against a local SQLite file, approves the plan, reruns it to show there is nothing left to do, then adds an email column and gets a planned ALTER TABLE.
2. **Unit-test database logic.** Constraints, triggers, functions and stored procedures are code, so test them. The demo defines a Postgres function in Atlas's HCL dialect and asserts on its output, breaking and fixing the test to show it bites.
3. **Test data migrations.** Backfills and column splits have no undo button in most relational databases. Atlas tests migrate to the version before, seed data with INSERTs, run the migration under test, and assert on the result.
4. **Lint migrations in CI.** Atlas's analysis engine classifies planned changes by risk. Dropping a table is flagged as a destructive change; renaming a column is flagged as backward incompatible, which breaks the data contract between your backend and your database. Rotem cites a published postmortem from February of that year in which a migration accidentally dropped production tables and the team spent the next 24 hours recovering.
5. **Pre-migration checks.** Some failures depend on production data, such as adding a unique constraint to a column that already has duplicates, which passes on every empty dev and CI database. Atlas migration files in txtar format can carry a checks section that runs before the migration, for example asserting a table is empty before dropping it.

## Who should watch

Backend developers who own their migrations, platform teams wiring databases into CD pipelines, and anyone who has watched an ALTER TABLE pass in staging and stall in production. The lock-on-enum story alone is worth the time.

## Related Conf42 talks

- Daniil Fedotov on [cloud native data protection with Kanister](https://www.conf42.com/Kube_Native_2024_Daniil_Fedotov_cloud_native_data_protection_organization), also at Conf42 Kube Native 2024.
- Stephen Atwell on [continuous delivery for stateful applications](https://www.conf42.com/Database_DevOps_2026_Stephen_Atwell_cd_stateful_applications) at Conf42 Database DevOps 2026.
- Renato Losio on [database scaling mistakes and lessons](https://www.conf42.com/Database_DevOps_2026_Renato_Losio_mistakes_lessons_scaling) at Conf42 Database DevOps 2026.

[Watch Rotem Tamir's talk](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations)

[Watch the talk on YouTube](https://youtu.be/utBgBSpKLVI).

## Watch the talk

[Strategies for Reliable Database Schema Migrations](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
