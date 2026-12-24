# Four ways to stop hand-writing near-identical Airflow DAGs

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/airflow-dag-factories-and-event-triggers

In short: Aliaksandr Sheliutsin at Conf42 DevOps 2024 on Airflow DAG factories fed by CSV, Google Sheets or Airflow connections, plus event-triggered DAGs

If your Airflow repo has thirty DAG files that differ only by an ID and a start date, this talk is your intervention. At Conf42 DevOps 2024, freelance data engineer Aliaksandr Sheliutsin shared [four tricks from client work](https://www.conf42.com/DevOps_2024_Aliaksandr_Sheliutsin_leverage_airflow_pipelines): three ways to generate DAGs from configuration, from a CSV file to Airflow's own metadata database, and one way to make a scheduler-first tool react to events.

The abstract promises more fireworks than the talk delivers; what you get is calmer and more useful: four patterns, each with honest pros and cons from a real project.

## Trick 1: one CSV, one DAG factory

The starting case: a client pulling data from many decentralised organisations through the same API, each with its own ID and its own start date. Instead of a DAG file per organisation, one CSV lists them all and a DAG factory creates a DAG per row.

The upsides he lists: adding an entity is one line of config, which the scheduler picks up; less code; a per-DAG start date, so no runs crawling empty history; and isolation. He chose separate DAGs over one big one on purpose, because a single DAG would hit the API for empty dates on younger entities and force a re-run of everything whenever one changed. A separate data validation pipeline reads the same config, so every new row is validated for free.

The downsides: it takes more Airflow understanding, there are more ways to break the scheduler, and pipelines that look similar often aren't. Keep bolting on special cases and the factory turns into a spaghetti bowl of if conditions. "So sometimes it's really better to create separate pipelines for this kind of similar pipelines," Aliaksandr Sheliutsin said at Conf42 DevOps 2024.

## Trick 2: let the client edit a Google Sheet

The upgrade: his client wanted to add pipelines without him. So the config moved to a shared Google Sheet, read through the Google Sheets API. Others can now add DAGs, and changes skip the commit-and-deploy step entirely.

The price is validation, and he's emphatic about it. DAG files are parsed by the scheduler, so an API that takes two or three seconds to answer can crash it. Users will ignore even good documentation. His fix is to fetch the sheet, validate the rows, write them to a local file, and have the DAG factory read only that file, so garbage never reaches the scheduler. And because you'll miss something too, add error notifications.

## Trick 3: generate DAGs from Airflow connections

A client kept creating and dropping MySQL databases, each needing its own pipeline, and credentials don't belong in a config file. So each database becomes an Airflow connection with a fixed name prefix. The DAG code queries the metadata database through SQLAlchemy, lists the connections, filters by prefix and builds a DAG for each.

No external API calls, no separate config to maintain, and the extra query is a rounding error next to what the scheduler already does. The risk: lose the metadata database, or migrate Airflow to a new server, and your connections and therefore your pipeline config go with it. Back it up.

## Trick 4: make Airflow event-driven

Airflow is for schedules, until it isn't. His case had low event volume, a few an hour, but results needed as soon as possible. The application, which they didn't control, published to Google Cloud Pub/Sub; a Cloud Function on that topic triggered an unscheduled DAG through the Airflow API.

He rejects the obvious alternative, a DAG that polls the queue every minute, because it fills the metadata database with a mountain of empty one-minute runs and slows the whole installation. The limit is volume: thousands of events an hour won't work, and he puts the practical ceiling at about one event every five minutes. Often that's enough.

## Who should watch

Data engineers maintaining many lookalike Airflow pipelines, and anyone asked to let non-engineers add pipelines. Platform folks get a useful reminder that DAG parsing is part of the scheduler's hot path.

## Related Conf42 talks

- Tamara Janina Fingerlin on [orchestrating workflows with Apache Airflow](https://www.conf42.com/Machine_Learning_2023_Tamara_Janina_Fingerlin_orchestrating_workflows_apache_airflow) at Conf42 Machine Learning 2023.
- Tamara Janina Fingerlin on [frameworks for Apache Airflow pipelines](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) at Conf42 Python 2024.
- Sruthi Erra Hareram on [ETL optimisation with Airflow](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization) at Conf42 Kube Native 2025.

[Watch the talk on YouTube](https://youtu.be/OdioqPcklag).

## Watch the talk

[4 Tricks That Help You Leverage Your Airflow Pipelines](https://www.conf42.com/DevOps_2024_Aliaksandr_Sheliutsin_leverage_airflow_pipelines) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
