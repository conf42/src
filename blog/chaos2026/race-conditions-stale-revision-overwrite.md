# An older revision must never overwrite a newer one

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/race-conditions-stale-revision-overwrite

In short: American Family Insurance's Shanmukha Rao Nadella at Conf42 Chaos Engineering 2026: five controls that stop a delayed address update from overwriting the corrected one.

A customer fixes a typo in their address, the old address arrives downstream after the fix, and nobody gets an error: the stale value just quietly wins. At [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026), Shanmukha Rao Nadella, Lead Application Development Engineer at American Family Insurance, uses that one scenario to explain how to keep race conditions from corrupting business data without serialising everything.

## The bug is silent corruption

His running example is an insurance estate: policy administration, customer management, billing and claims, all syncing shared data through asynchronous messages. Customer C101 changes an address (revision 41), then a service representative corrects it (revision 42). Delays and retries deliver 42 first. Revision 41 then arrives and overwrites it. The downstream system now holds the outdated address, and correspondence goes to the wrong place.

His first move is a business rule, before any technology: "An older revision must never overwrite a newer one." That rule needs an authoritative source of truth that decides which revision is the latest valid one.

## Five controls, each covering a gap in the last

- **Sequencing.** Order related transactions by committed revision numbers "rather than message arrival times", so delayed and duplicate updates are handled safely.
- **Partitioning.** Route by a business key (customer ID here; account ID, order ID or policy number elsewhere), so all updates for one customer share a logical lane while customers C101 and C202 run in parallel. No dedicated worker per customer is needed.
- **Versioning.** Compare the incoming revision with the stored one and reject the older one. The comparison and the write must be one atomic operation, or another transaction can slip in between.
- **Latest-state reads.** Treat the delayed event as a notification, fetch the current record from the source of truth, and apply it only if it is newer.
- **Recovery.** On a sync failure, store the customer ID, revision and failure details. If the customer has since made revision 43, replay by fetching 43 instead of retrying the failed 42, and escalate through monitoring, alerting and an incident once retries run out.

## Where latest-state stops working

He is explicit about the limit of the fourth control. Replacing a profile with its latest state is fine for replaceable data such as contact details. It is wrong for transactions: if a customer pays $100 and then $200, both payments must be processed and recorded. Those need unique transaction identifiers and idempotency controls so retries do not double-process.

## From deterministic to adaptive

The last third of the talk is a seven-level consistency maturity model: concurrent, deterministic, resilient, predictive, adaptive, autonomous, self-optimizing. The first three levels are the controls above. The later ones (prioritising a business-critical address change over an opt-out preference without breaking ordering rules, predicting failures, tuning retry policy from past outcomes) are presented as a direction, not as something the talk demonstrates. Treat the five controls as the part you can adopt on Monday.

## Who should watch

Anyone running event-driven sync between systems of record, especially where a message broker can reorder. It is a design-patterns talk with one worked example and no benchmarks, so expect a clear mental model rather than numbers. If you already version your writes, skip to the latest-state and recovery sections.

## Related Conf42 talks

- [Arjun Garg's talk on agent tool timeouts](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) covers the retry-produces-a-second-effect version of the same family of faults.
- [Saumya Tyagi on silent migration failures](https://www.conf42.com/Chaos_Engineering_2026_Saumya_Tyagi_database_migration_fail) is about data that is wrong while every dashboard stays green.
- [Sridhar V Potunuru on pipelines that succeed with wrong data](https://www.conf42.com/Chaos_Engineering_2026_Sridhar_V_Potunuru_pipelines_commissions_data) shows the same failure in a payments context.

[Watch Shanmukha Rao Nadella's talk](https://www.conf42.com/Chaos_Engineering_2026_Shanmukha_Rao_Nadella_race_distributed_resilience)

## Watch the talk

[Engineering Race-Condition Resilience in Distributed Systems](https://www.conf42.com/Chaos_Engineering_2026_Shanmukha_Rao_Nadella_race_distributed_resilience) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
