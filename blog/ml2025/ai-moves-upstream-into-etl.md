# AI is moving upstream, from data consumer into the ETL itself

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ai-moves-upstream-into-etl

In short: Janardhan Reddy Kasireddy (Reveal Global Consulting) at Conf42 Machine Learning 2025 on schema mapping, self-healing pipelines and starting small.

For most of its life, ML has been a downstream customer of the data warehouse. Janardhan Reddy Kasireddy of Reveal Global Consulting used his Conf42 Machine Learning 2025 talk to describe the reverse: AI embedded inside the pipelines, mapping schemas, catching anomalies before they land and tuning jobs while they run. His evidence comes from a decade of building data platforms at Capital One, FINRA and the US Department of Transportation's FMCSA.

## Where the time actually goes

Kasireddy opens with the numbers that made it click for him: 68% of engineering time on maintenance rather than new work, four and a half hours a day on debugging and fixing pipelines, and data quality problems discovered only once they hit production. His version of the 3am question is familiar: was that failure a schema change, a quality issue, or something upstream that nobody announced?

The scale of his background makes the argument concrete. At FINRA he worked on a pipeline ingesting over 250 billion daily trade events with zero tolerance for data loss. At FMCSA, inspection and violation reporting for all 50 states had to be right because public safety decisions depend on it.

## Rigid rules versus learned mappings

The core comparison is traditional ETL against an AI-assisted version, four rows deep:

- Manual mapping between schemas becomes automatic schema discovery that infers types and proposes mappings, even for nested JSON.
- Hard-coded if-then transformations become patterns learned from the data.
- Reactive error handling, where you find out after downstream data is corrupted, becomes prediction of errors before execution.
- Static Spark tuning, set once and forgotten, becomes real-time adjustment of partitioning, parallelism and memory.

The tools he names are concrete: AWS Glue for ML-assisted schema detection and mapping, Databricks Auto Loader for schema evolution on ingestion, and ML-based anomaly detection on data flows. At FMCSA his team used PyDeequ for automated data quality checks and explored models to flag suspicious inspection records.

## Self-healing is a loop, not a feature

His self-healing pipeline is a four-stage cycle: detect anomalies, diagnose root cause, apply a fix from a library of known corrections, then record the outcome so the next similar failure resolves faster. The quality framework around it follows the same shape: define expectations (hand-written or discovered), validate at every stage rather than only at the end, auto-remediate common issues, and track quality scores over time.

The headline figures from his slides: 85% less manual schema mapping, 92% of anomalies intercepted before production reports, and a 43% cut in pipeline maintenance cost.

## Start small, measure, then scale

His adoption framework is refreshingly modest. Find the most repetitive work (schema mapping, validation, debugging), automate one critical pipeline, measure time saved and quality gained, and only then expand. He also lays out an adoption timeline running toward fully autonomous data platforms; that last stage is a forecast, and he presents it as one.

## Who should watch

Data engineers running Spark, Glue or Databricks pipelines who spend more time on break-fix than building. The regulated-industry examples make it especially relevant for finance and government teams.

## Related Conf42 talks

- Gaurav Mittal (Nordstrom) on [using AI to optimise ETL pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2025_Gaurav_Mittal_etl_pieplines).
- Annapurneswar Putrevu on [self-healing data pipelines with reinforcement learning](https://www.conf42.com/Prompt_Engineering_2025_Annapurneswar_Putrevu_pipelines_learning_systems).
- Rotem Tamir (Ariga) on [reliable database schema migrations](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations).

[Watch Janardhan Reddy Kasireddy's talk](https://www.conf42.com/Machine_Learning_2025_Janardhan_Reddy_Kasireddy_engineering_workflows_revolutionizing)

[Watch the talk on YouTube](https://youtu.be/Z8H-hzrG-tM).

## Watch the talk

[Beyond ETL: How AI Is Revolutionizing Data Engineering Workflows](https://www.conf42.com/Machine_Learning_2025_Janardhan_Reddy_Kasireddy_engineering_workflows_revolutionizing) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
