# DataOps on a lakehouse starts with one copy of the data

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/dataops-on-the-lakehouse-one-copy-of-data

In short: Jorge Loaiciga-Rodriguez of Perelyn at Conf42 DevOps 2025 on pairing DataOps with a lakehouse, and the technical and people problems you will hit.

An incident that takes three hours to fix can take three months to win back the trust of the person staring at the dashboard. Jorge Loaiciga-Rodriguez, a senior platform engineer and consultant at Perelyn, makes that point at Conf42 DevOps 2025 in a talk on combining DataOps with a data lakehouse. His case is that the pairing addresses data quality, slow insight delivery and stakeholder misalignment at the root, and he is just as candid about where it goes wrong.

## The pipeline that looks fine on paper

Jorge tells the story through Ficsit, a fictional interplanetary megacorporation with half a million employees, a brand-new chief data officer, and departments that each grew their own tools. The example workflow is sentiment analysis on customer support reviews. Data starts in a relational database owned by customer success, gets copied hourly into a data lake by data engineering, gets modelled by data science, and ends in a BI report with its own cache.

Looked at closely, it has problems: at least one hard copy of the data, no central orchestration (a failure at step two is invisible at step four), and three or more formats along the way. The CDO's survey makes it worse. Pipelines are cyclically dependent, new data scientists still need training after six months because of obscure column names, permissions are a maze, the bill is unpredictable, and the manager just wants to know whether the dashboard can be trusted, because last time it looked funny.

## One lake, open formats, small stages

The target state is a single lake holding one copy of the data, in an open format such as Apache Iceberg or Delta Lake with ACID operations, so concurrent reads and writes do not collide. Storage is cheap compared with the pre-cloud era, which is why this trade works.

On top of that come staging schemas in small, well-defined steps. A staging layer only translates column and table names and fixes types. An intermediate layer enforces the file format, partitioning and compression, and adds data quality and freshness tests. A curated layer builds business objects. Because each step is small, you know where to look when something breaks. He recommends dbt to orchestrate the dependencies between models, mostly because it is open source with a big community.

The interesting twist: there is no dev, test and prod for tables. Everything is production, and changes ship as new versions of a model (a V2 next to V1), with consumers told to migrate before the old one is deprecated.

## Bring the warehouse to the lake, carefully

A warehouse sits on top for heavy, time-critical queries, incremental models and fancier transformations. His warning is that not every warehouse can read and write the lake directly, and picking one that cannot just builds a new silo. Wide tables are his final layer, because analysts find them intuitive and BI tools often want them. The cost is duplicated metrics across tables, which is why catalog, glossary and lineage metadata matter so much. He calls metadata the key to removing silos.

## Where it breaks

Technical traps: long enterprise licence contracts, lots of trivial tests that give false confidence, versioned models released without telling anyone (hard to estimate the blast radius), and skipping the mock-up, even an Excel sheet with dummy data, that aligns you with stakeholders. People traps: two teams reporting different conversion numbers, business users who think DataOps is the engineers' problem, and engineers attached to the tool they have used for years. His answer is to adapt DataOps to your organisation and iterate in small, quick steps.

## Who should watch

Data platform engineers planning a lakehouse, and leads who need the vocabulary to sell it. He closes with reading: the DataOps Manifesto, dbt's best-practice docs, and the free book Cloud Data Management: Four Stages for Informed Companies.

## Related Conf42 talks

- [Build cloud native open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse) by Satish Mane and Rajeev Jaiiswal covers the storage layer in more depth.
- [DevOps best practices for DataOps Mesh](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh) by Agita Jaunzeme takes DataOps in a data mesh direction.
- [DataOps: Accelerating Digital Transformation Through Data-Centric Methodologies](https://www.conf42.com/Observability_2025_Lakshmi_Narayana_Gupta_Koralla_dataops_transformation_datacentric) by Lakshmi Narayana Gupta Koralla is the organisational view.

[Watch Jorge Loaiciga-Rodriguez's talk](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges)

[Watch the talk on YouTube](https://youtu.be/bi8kpDUQlUc).

## Watch the talk

[Bring your DataOps to the Data Lakehouse: What are the benefits and how to navigate the common challenges](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
