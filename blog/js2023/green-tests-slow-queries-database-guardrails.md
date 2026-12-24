# Your tests check what a query returns, never how it runs

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/green-tests-slow-queries-database-guardrails

In short: Adam Furmanek (Metis) at Conf42 JavaScript 2023 on database failures unit tests can't see, and catching them early with execution plans and OpenTelemetry

A query that reads 300,000 rows and runs for 25 seconds will pass every unit test you have, because your local database has a hundred rows and your tests only compare results. At Conf42 JavaScript 2023, Adam Furmanek, DevRel at Metis, catalogues the database problems that sail through CI and blow up in production, and argues for database guardrails: checking execution plans against production as early as the developer's laptop. The last part demos Metis, his company's product built on that idea.

## Why one DBA doesn't cut it any more

His starting point: a product used to mean one database behind a load balancer, and one DBA could keep it fast. Now every service has its own SQL and NoSQL stores, logs are spread across scaled-out microservices, and when something slows down you can't tell whether it started where you see it. Monitoring dashboards show that there is a fire. They don't say how it started or how to put it out.

He sorts what breaks into three buckets: code changes (your app queries differently), schema changes (columns, types, indexes) and what he calls query changes, where the exact same SQL starts executing differently because statistics went stale, configuration changed or the data distribution moved.

## The ways green tests lie

The examples are where the talk earns its slot.

- **The aggregate root.** An ORM call fetching a user with all its related data turned into one SQL statement over about eight tables. In his production case it read around 300,000 rows and ran for nearly 25 seconds. The fix was counter-intuitive: many small queries, joined in application code, ran in a split second.
- **The readable refactor.** On a boarding passes table of about 8 million rows, a version using a CTE to compute a double checksum ran in 13 seconds; the equivalent query without it ran in 8. Same rows, same green tests.
- **Schema migrations.** Adding a column bloats every `SELECT *` and can force a full table rewrite that takes minutes, hours or longer while the database is busy. Dropping a column is nearly never safe when other applications share the database, since their tests never knew it existed. Changing a column type can quietly change how numbers, dates or geolocation are represented.
- **Indexes.** They speed up reads and slow down every write. Hand a junior developer a slow query and the answer "add an index", and you may end up with indexes everywhere, some unused six months later, and no test will ever notice.
- **Engine differences.** Test against an in-memory database and production against another engine, and you test against different bugs. His history lesson is the Halloween problem, where an update to give everyone under 10,000 a 10% raise kept finding the same rows again because they moved as they were updated, until everyone earned at least 10,000.

## ORMs: helpful, and opaque

Lazy loading gives you the N+1 problem: one query for all aircraft, then one per aircraft for its seats. Switching to eager mode everywhere just brings back the giant join. Polymorphism patterns (table per hierarchy, per type, per concrete class) cost performance, and types don't map cleanly: JavaScript has no database collation and no decimal precision. Then the visibility questions most teams can't answer: what is your isolation level, who commits or rolls back, is there a connection pool, what happens on schema drift.

As Adam Furmanek said at Conf42 JavaScript 2023: "unit tests and integration tests are going to be green, but we will hit errors when we go to production." Load tests catch some of it, but they cost hours, hardware and anonymised production data, and they come at the very end, after review and merge.

## What does a database guardrail look like?

The core idea is the execution plan. Every query goes through parser, rewriter and planner; `EXPLAIN` shows the plan as nodes (sequential scans, index scans, nested loop or hash joins), each with an arbitrary cost, and the engine picks the cheapest. Capture the queries your code runs locally, through OpenTelemetry instrumentation of the web framework, ORM and SQL driver, and you can evaluate those plans with production statistics. A query that is instant on your hundred rows can be flagged before it ever ships.

His three pillars: prevent bad code from reaching production by shifting checks left, monitor with an understanding of what the database is doing rather than raw CPU charts, and troubleshoot automatically by connecting a slowdown to the deploy that caused it.

## The Metis part

The demo shows Metis tracing a REST endpoint to its SQL, the plan and table statistics, and flagging a scan of about 16 million rows with a suggested index. It also analyses pull requests, including schema migrations that lack indexes, and monitors production hosts, queries and indexes. It is a vendor demo; the first two thirds stand alone.

## Who should watch

Backend and full-stack JavaScript developers who lean on an ORM and have never read an execution plan. You'll come away knowing which green builds to distrust.

## Related Conf42 talks

- Adam Furmanek on [the missing chapter of the CI playbook: databases](https://www.conf42.com/Observability_2023_Adam_Furmanek_missing_chapter_ci_playbook_database) at Conf42 Observability 2023.
- Eyal Trabelsi on [debugging SQL queries](https://www.conf42.com/Observability_2023_Eyal_Trabelsi_debug_sql_queries) at Conf42 Observability 2023.
- Michael Haberman on [distributed tracing with OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry) at Conf42 JavaScript 2021.

[Watch Adam Furmanek's talk](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails)

[Watch the talk on YouTube](https://youtu.be/GKHs-C-3TZg).

## Watch the talk

[Database Guardrails - new age for developers and databases](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
