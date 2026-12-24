# A green pipeline run can still pay out the wrong commission

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/pipelines-succeed-with-wrong-data

In short: Sridhar V Potunuru (Bright Horizons) at Conf42 Chaos Engineering 2026 on proving financial data pipelines with five injected failures and reconciliation.

In a financial pipeline the scary failure is not the job that crashes. It is the job that succeeds with duplicated or missing trades and feeds the wrong number into a payout. At Conf42 Chaos Engineering 2026, Sridhar V Potunuru, a principal integration engineer at Bright Horizons, walks through how to design commission and trade-intelligence pipelines so that bad data is caught early, and how to use chaos experiments to prove the controls actually work.

Sridhar comes to data from the infrastructure side: hybrid cloud, virtualization, backup and disaster recovery. That shows in the talk, which ends in the layers below the pipeline.

## What do the layers have to guarantee?

The reference journey is raw, refined, curated. Trade data (orders, executions, adjustments) lands in a raw layer as immutable source records, gets standardised and validated in a refined layer, and is shaped into commission-ready models in a curated layer. He uses Snowflake as the example platform. Lineage, reconciliation, monitoring and access governance run across all layers rather than only at the end.

The raw layer is the safety net: when something breaks, you fix it and replay from a faithful copy instead of asking every source system to resend. Commission logic is treated as a governed, versioned product, and his principle is that "every amount should trace back to its inputs and the rule version".

## Quarantine is not the same as reject

Validation happens at every boundary: structure, semantics (statuses, currencies, dates), relationships (every trade maps to an account), and financial consistency (totals, eligibility, duplicates). Rejecting a record is not the same as quarantining it. Quarantine keeps the record and the reason so someone can review and fix it, and the rules come from agreed business definitions, not engineering assumptions. The recovery path is: detect, isolate, quarantine, diagnose, resolve, replay, and reconcile before release.

## Which five experiments does he run?

Each starts with a hypothesis:

1. **Delay a source feed.** Does a freshness alert fire, or does the data get published too early?
2. **Replay the same batch twice.** Does deduplication hold, and do the totals stay put?
3. **Inject a malformed trade.** It should raise an alert and be quarantined, never published and never silently dropped.
4. **Fail database replication mid-load.** Ingestion should resume with no loss and no duplicates.
5. **Restore into an isolated environment** and compare against known totals.

The ground rules are the familiar ones: start in a test environment, keep the blast radius small, decide up front when to stop, and move toward production only once the controls hold. Reconciliation is how you score the experiment. An injected failure that shows up in the break queue means the control worked; one that does not is a gap in your trust system. He adds that a balanced total does not prove each allocation is right, so pair control totals with key-level matching.

## What sits underneath the pipeline?

This is the part he says most pipeline talks skip. A well-designed pipeline can still fail on a database failover, a storage problem, a DNS outage or a single sign-on issue. His advice: run databases in high-availability groups and load the warehouse from passive replicas so heavy reads never touch the primary, keep immutable application-consistent backups and test restores in isolation, and build a secondary site with infrastructure as code (Ansible, Terraform) so an environment can be rebuilt within an hour. Include those layers in your chaos experiments too. He also covers modernising legacy DataStage ETL in phases, running old and new in parallel with a rollback plan.

## Who should watch

Data and platform engineers whose pipelines feed money, and anyone who owns reconciliation. It is a design-heavy talk with no live demo, so expect checklists rather than code. Skip it if you want Snowflake tuning details. His closing line: "It's the one where failures are caught early and are contained and recoverable and provable."

Related Conf42 talks: [Your Backup Is Not Your Recovery](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery) by Praveen Kumar Gopalakrishnan of Salesforce, [Replay-Safe Architecture](https://www.conf42.com/Chaos_Engineering_2026_Ishan_Shah_replay_event_recovery) by Ishan Shah of PayPal, and [Why Database Migrations Fail Silently](https://www.conf42.com/Chaos_Engineering_2026_Saumya_Tyagi_database_migration_fail) by Saumya Tyagi of Microsoft AI.

[Watch Sridhar V Potunuru's talk](https://www.conf42.com/Chaos_Engineering_2026_Sridhar_V_Potunuru_pipelines_commissions_data) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

## Watch the talk

[Engineering Resilient Data Pipelines for Commissions and Trade Intelligence](https://www.conf42.com/Chaos_Engineering_2026_Sridhar_V_Potunuru_pipelines_commissions_data) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
