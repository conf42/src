# Zero errors, normal p99, wrong data: why migrations fail silently

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/database-migrations-fail-silently

In short: Saumya Tyagi (Microsoft AI) at Conf42 Chaos Engineering 2026 on five silent database-migration failures and the chaos tests that expose each one.

A gift-card service migration at Amazon showed zero API errors, a normal p99 and matching row counts, and the data was still wrong. At Conf42 Chaos Engineering 2026, Saumya Tyagi, a principal software engineer at Microsoft AI, uses that story and others from his time at Amazon, Google and Coupang to argue that a zero-downtime migration needs a deep comparison pipeline and deliberate fault injection, not green dashboards. "Availability is not a correctness guarantee," he says.

## What does a migration actually look like?

He frames it as a temporary distributed system: an application, a source database, a change-data-capture pipeline feeding the target, a historical backfill, and read comparison plus reconciliation to catch mismatches. After cutover you stop caring about it, which is exactly why its bugs live undetected.

## Which five failures, and how do you test each?

1. **Partial writes.** A gift-card redemption commits to the source, the write to the target fails, and the client still gets a 200. Test: kill the process right after the source commit and verify replay repairs the target.
2. **Backfill races.** A backfill reads a balance of $50 at version 7, a live redemption writes version 8 at $0, and the backfill then writes $50 back. Fix: atomic compare-and-update on revision and keep delete tombstones. Test: pause a backfill chunk, update or delete its key, resume, and check the final state.
3. **Schema drift.** Schema compatibility is not semantic compatibility. A balance of 5,000 with no currency code is a valid integer in both databases, and neither raises an error. Test with mixed-version deployments and be precise about units and precision.
4. **Delayed events.** "Arrival order is not a business order." If V9 arrives before V8, stamp records with a monotonically increasing version and reject the stale one. Test by reordering, duplicating and replaying events and checking the final state does not change.
5. **Incomplete validation.** Operators match row counts and call it done. Counts are a sanity check; to prove correctness, seed a known bad row in the target and confirm the validator names the exact key.

## How do you run it as chaos engineering?

His loop is hypothesis (every acknowledged mutation is eventually represented correctly), inject (crash a writer, pause a worker, delay a record, deploy a mixed schema), observe (divergences, oldest unresolved mismatch, lag), and recover. A test passes if invariants hold or recover within a defined bound. Shadow reads query both databases and compare the consumer-visible state; read-path sampling catches hot records while reconciliation covers cold ones, so measure coverage, unresolved mismatches and time to converge.

For the rollout, start in staging, widen the blast radius with explicit guardrails, and move reads and writes separately: replicate, shadow-read, canary-read, switch the writer, then retire the source. Once the new store accepts writes, rollback needs reverse replication or an equivalent mechanism, because a routing flag alone is not a way back.

## What are the exit criteria?

Decide on evidence, not on the deadline: all in-scope keys checked at an agreed watermark with zero unexplained critical differences, freshness and lag within budget, shadow and canary checks passing with latency and errors inside SLOs, and write fencing and rollback rehearsed with measured RPO and RTO. Keep reconciliation running after cutover.

## Who should watch

Anyone with a database or datastore migration on the calendar, and anyone who has ever signed off a cutover because row counts matched. It is a checklist talk from experience, not a tool demo. Skip it if you want a specific CDC product walkthrough.

Related Conf42 talks: [Your Backup Is Not Your Recovery](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery) by Praveen Kumar Gopalakrishnan of Salesforce, [Replay-Safe Architecture](https://www.conf42.com/Chaos_Engineering_2026_Ishan_Shah_replay_event_recovery) by Ishan Shah of PayPal, and [Engineering Resilient Data Pipelines](https://www.conf42.com/Chaos_Engineering_2026_Sridhar_V_Potunuru_pipelines_commissions_data) by Sridhar V Potunuru of Bright Horizons.

[Watch Saumya Tyagi's talk](https://www.conf42.com/Chaos_Engineering_2026_Saumya_Tyagi_database_migration_fail) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

## Watch the talk

[Why Database Migrations Fail Silently](https://www.conf42.com/Chaos_Engineering_2026_Saumya_Tyagi_database_migration_fail) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
