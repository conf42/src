# Your unit tests check the rows, not the query plan

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/unit-tests-cant-see-slow-queries

In short: Adam Furmanek (Metis) at Conf42 DevOps 2024 on database guardrails - query plans via OpenTelemetry from laptop to production, so slow SQL never ships

A query that fetched one user read nearly 300,000 rows and ran for 25 seconds, and every test in the suite was green. At Conf42 DevOps 2024, Adam Furmanek, DevRel at Metis, argues that automated tests can't catch database performance problems because they only check what comes back, and makes the case for database guardrails: capture execution plans from the developer's laptop, CI and production, and tell developers about the slow query before it ships.

The last part of the talk demos Metis, his employer's product. The first two thirds, on what breaks in SQL databases and why tests miss it, stand on their own for any Postgres or MySQL shop.

## Why does this need a new approach?

His framing is organisational. Microservices moved complexity from deployment into operations: everything talks to everything, logs are scattered, and the order of events is unclear. Conway's law says teams mirror architecture, cross-team communication is the slow part, and so a good DevOps culture minimises the reasons to communicate. For databases that means developers can't keep waiting on DBAs. They need to own their databases and self-serve the troubleshooting, which requires tools that tell a story instead of dashboards that present lots of data but lack any information.

## What breaks in SQL databases?

Three areas, he says: code changes, schema changes, and the one teams miss, the same query being executed differently over time because statistics, indexes or configuration changed.

- **Joins that explode.** The 25-second query joined many tables for one user, multiplying rows the ORM then discarded to build a single entity. Splitting it into eight small queries and joining in application code brought it down to milliseconds.
- **Readable rewrites that cost you.** On a boarding passes table of about 8 million rows, the same logic ran in 8 seconds with plain joins and 13 seconds as a CTE. Same results, so every test stays green.
- **Schema migrations** that rewrite a table and take it offline in production, are hard to stop midway, and are never exercised by unit tests, which run against the database before or after the migration, never during.
- **Indexes** that speed reads and slow every insert, update and delete, or that a query quietly stops using six months later.
- **ORMs**, with N+1 queries in lazy mode, the giant join in eager mode, and hidden choices about transactions, caching, pooling and migrations. Some ORMs have even dropped a production table when they couldn't reconcile the schema.

The root problem, in his words at Conf42 DevOps 2024: "We do assertions on the content that we extracted from the database, but we do not assert the way the data was extracted." Locally you have a few hundred rows, so nothing looks slow.

## Aren't load tests for this?

They help, but too late and at a cost. A meaningful load test takes hours, needs its own fleet, and needs production-like data you have to anonymise under GDPR. It runs at the end of the pipeline, so a failure sends you back to the whiteboard, code review and pre-prod. Then there is configuration: trigram or JSONB indexes, pgvector or a separate vector database, vacuuming, fragmentation, noisy tenants, old database editions.

## Database guardrails, stage by stage

His solution starts from the planner. Prefix a query with EXPLAIN and the engine returns its plan: each row an operation (scan, join, sort, filter) with a cost, an arbitrary measure of how hard it is. That tells you whether an index is used.

Then wire it into the lifecycle with OpenTelemetry, which you can enable without changing code by dropping in the libraries and setting environment variables:

1. **Locally**, the app sends traces to a collector, which asks the database for the plan of each query it ran and forwards it to a central platform that flags inefficient queries.
2. **In CI**, the same capture runs during tests, plus analysis of schema migrations, with a warning on the pull request.
3. **In production**, a tool pulls metrics, configuration, extensions, schemas, data shape and plans, so the platform can say the query was fine on your laptop but will not fly against the production row count.

He separates monitoring (alerts, raw data, thresholds set by hand) from observability (what happened and why). His example of the story you want: you deployed a change on Wednesday, the query stopped using an index, and Saturday's peak traffic made the database slow.

The Metis demo shows that loop: an API call mapped to its SQL, table scans flagged with a fix, and a pull request warning not to drop an index that production used over 6,000 times in the last seven days.

## Who should watch

Backend developers who own their schema and ORM code, and platform engineers deciding how much database knowledge to push into product teams. If you already gate PRs on EXPLAIN output, the first half is a good list of failure modes to check against.

## Related Conf42 talks

- Prathamesh Sonpatki on [OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics), at the same event.
- Alexey Ozeritskiy on [distributed SQL database optimization](https://www.conf42.com/DevOps_2024_Alexey_Ozeritskiy_distributed_sql_database_optimization), at the same event.
- Roni Dover on [OpenTelemetry from code to prod](https://www.conf42.com/DevSecOps_2023_Roni_Dover_opentelemetry_code_prod) at Conf42 DevSecOps 2023.

[Watch Adam Furmanek's talk](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql)

[Watch the talk on YouTube](https://youtu.be/ncIB34MzRIY).

## Watch the talk

[Effective Observability in PostgreSQL, MySQL, and Other SQL Databases](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
