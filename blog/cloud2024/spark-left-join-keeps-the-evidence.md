# Stop inner-joining your evidence away in Spark

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/spark-left-join-keeps-the-evidence

In short: Gokul Prabagaren (CapitalOne) at Conf42 Cloud Native 2024 on swapping Spark inner joins for left outer joins so every dropped row can explain itself

If a Spark pipeline decides a credit card transaction does not earn rewards, somebody in a regulated bank will eventually ask why. At Conf42 Cloud Native 2024, Gokul Prabagaren, Engineering Manager in Card Loyalty at CapitalOne, explains how his team's rewards job could not answer that question, and the small change that fixed it: stop filtering rows with inner joins and start enriching them with left outer joins.

It is a short, focused talk about one design pattern, told through a production system that processes millions of credit card transactions a day.

## What does the rewards pipeline do?

The platform behind CapitalOne card rewards reads daily transactions, applies account-specific eligibility rules (is this account allowed to earn right now?), then transaction-specific rules (is this a purchase, or a payment that earns nothing?), computes the earn and persists it. It runs on Apache Spark, and every rewards product flows through it.

## The filtering approach, and why it bit them

The first version did what most Spark code does. Each stage was an inner join against the rules data, so non-matching rows simply vanished. In his ten-transaction example, five survive the account rules, two survive the transaction rules, and those two get their points.

Fast, tidy and impossible to debug. Everything happened in memory, so once the job ran there was no trace of what happened to the eight rows that dropped out, or at which stage. For a bank, that is not an academic gap.

"Being in a regulated industry, we really need to know mainly what has happened to the transactions which we really did not provide earned," Gokul Prabagaren said at Conf42 Cloud Native 2024.

The usual reply from Spark people is to add counts after each stage. He takes that apart in two lines. Counts are expensive actions that a job working on millions or billions of rows may not afford at every stage. And a count tells you how many rows disappeared, never why.

## Enrich instead of filter

The pivot is a left outer join at each stage. Instead of dropping the rows that fail a rule, the pipeline pulls the context the rule needs into new columns: the account status from the accounts data, the category from the transaction data, then a boolean flag per stage saying whether the row is eligible for the next step. As he puts it, the rows are not changing, the columns are growing.

The final computation selects rows where the flags are true and lands on exactly the same result as the filtering version. The difference is that the rejected rows are still there, carrying the status and category that explain their fate. That gives you:

- the state of each record at every stage, preserved in the original data set for later analysis,
- per-stage flags that say why a row was dropped, not just that it was,
- no need for costly count actions to reconstruct what happened.

It is a small idea, and that is its appeal. You trade some width in your DataFrames for a pipeline that can testify about itself, which is a bargain any on-call engineer who has been asked where a customer's points went will take.

## Is it in production?

Yes. The team shipped the first version with filtering, then switched to enriching early on. The enriching job is the one now processing millions of credit card transactions daily and awarding millions of miles, cash and points to CapitalOne customers.

## Who should watch

Data engineers running multi-stage Spark jobs where someone, sooner or later, will ask why a record did not make it through: finance, compliance, billing, loyalty. It is an intermediate pattern talk with worked examples rather than a wall of code. If you already keep audit columns in your pipelines, you will mostly be nodding along.

## Related Conf42 talks

- Marcin Szymaniuk on [Apache Spark SQL](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql) at Conf42 Machine Learning 2024.
- Anant Kumar on [Apache Spark clusters](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.
- Sunil Kumar Mudusu on [data quality validation](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation).

[Watch Gokul Prabagaren's talk](https://www.conf42.com/Cloud_Native_2024_Gokul_Prabagaren_enriching_datasets_apache)

[Watch the talk on YouTube](https://youtu.be/3FzZGpZyZCc).

## Watch the talk

[Enriching the data vs Filtering in Spark](https://www.conf42.com/Cloud_Native_2024_Gokul_Prabagaren_enriching_datasets_apache) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
