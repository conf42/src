# An Airflow pipeline that fine-tunes GPT only if it fits a $20 budget

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/airflow-rag-finetune-linkedin-posts

In short: Tamara Janina Fingerlin (Astronomer) at Conf42 Machine Learning 2024 on a RAG plus fine-tuning content pipeline built on Apache Airflow 2.9 features

Anyone can wrap an LLM API in an afternoon; keeping the data fresh, the costs capped and the pipeline alive when the API rate-limits you is the actual job. At Conf42 Machine Learning 2024, Tamara Janina Fingerlin, Developer Advocate at Astronomer, toured an open-source Apache Airflow project that writes LinkedIn posts about Airflow: a RAG pipeline into Weaviate, a GPT-3.5 Turbo fine-tuning pipeline with a budget gate, a champion-versus-challenger model pick, and a Streamlit front end.

Astronomer is the company behind much of Airflow's development and sells a managed version, Astro, but everything in the demo runs on open-source Airflow, and the code is on GitHub at astronomer/gen-ai-fine-tune-rag-use-case. The talk assumes you can already write a DAG.

## Why orchestrate GenAI with Airflow at all?

Her list of what breaks between a Jupyter prototype and production: API outages and rate limits, training and augmentation data that goes stale, tools and models that change every month, complex pipelines where you must know which data went into training (GDPR is a good reason), and scale. Airflow's answers are retries, being tool-agnostic because every task is Python, datasets, dynamic task mapping and branching for the structure, OpenLineage for lineage, and CI/CD on pipeline code. Her framing: "it's not just your data that sets you apart from your competitors, it's also the quality of your orchestration."

Some numbers she cites: Airflow is downloaded 22 million times a month, the Airflow Slack has 46,000 members, and 28% of the almost 800 respondents to the Apache Airflow survey already use it to train or serve ML models.

## Which Airflow features matter for GenAI pipelines?

A fast run through the basics first:

- **TaskFlow API**: put `@task` on a Python function instead of writing a PythonOperator. She has switched to decorators wherever possible, and you can mix them with traditional operators.
- **Retries**: she rate-limited herself while building the demo. Set a default (say three) in the config, then crank it up with exponential backoff on the finicky API tasks.
- **Branching**: `@task.branch` returns the task id to run next. Watch the trigger rules downstream, because a skipped branch blocks tasks that wait for all upstreams to succeed; `one_success` is the usual fix.
- **Deferrable operators**: a long fine-tuning job hands its wait to the triggerer and frees the worker slot.

Then the two features that got big updates in Airflow 2.9. Dataset scheduling, her favourite, now supports logical AND/OR expressions, a DatasetOrTimeSchedule that runs on a cron and on dataset updates, and a REST API endpoint so a dataset update can come from another deployment, a curl command or a button on a website. Dynamic task mapping (`partial` for fixed arguments, `expand` for the ones that vary, plus `expand_kwargs` and `.map`) gains custom map index templates, so a mapped test task can be labelled with its accuracy instead of 0, 1, 2.

## What does the demo pipeline actually do?

The ingest DAG runs daily at midnight or when its datasets update, creates the Weaviate class on the first run via a branch, extracts guides and text files through modular per-source functions, splits them with LangChain and ingests 14 chunks through a dynamically mapped WeaviateIngestOperator, each mapped instance labelled with its guide and chunk. It also uses two small 2.9 touches: a display name with emojis, and max consecutive failed DAG runs set to five, so a DAG that fails every night of your vacation pauses itself.

The fine-tuning side is a chain of DAGs linked by datasets: new training examples trigger formatting, then validation, where the pipeline counts the tokens and estimates the cost before anything is sent to OpenAI. "So this is one way that you can use branching to protect yourself from accidentally incurring a lot of cost," Tamara Janina Fingerlin said at Conf42 Machine Learning 2024; her budget was set at $20. The fine-tune itself runs as a deferrable operator, and a champion-versus-challenger DAG keeps whichever model scores better. The Streamlit app augments the prompt with Weaviate results, calls the current champion, and sends the post to DALL-E for an illustration, mostly because the Airflow pictures it makes are funny.

## Who should watch

Data and ML engineers who already run Airflow and want a working GenAI reference to fork, and anyone curious what Airflow 2.9 added. Swap the Airflow guides for your own corpus and the LinkedIn examples for your own posts, and it writes about whatever you like.

## Related Conf42 talks

- Tamara Janina Fingerlin on [testing and CI/CD for Airflow pipelines](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) at Conf42 Python 2024.
- Tamara Janina Fingerlin on [orchestrating ML workflows with Apache Airflow](https://www.conf42.com/Machine_Learning_2023_Tamara_Janina_Fingerlin_orchestrating_workflows_apache_airflow) at Conf42 Machine Learning 2023.
- Aliaksandr Sheliutsin on [Airflow pipelines](https://www.conf42.com/DevOps_2024_Aliaksandr_Sheliutsin_leverage_airflow_pipelines) at Conf42 DevOps 2024.

[Watch Tamara Janina Fingerlin's talk](https://www.conf42.com/Machine_Learning_2024_Tamara_Janina_Fingerlin_a_genai_pipeline)

[Watch the talk on YouTube](https://youtu.be/aDnp0eaes08).

## Watch the talk

[A GenAI Pipeline for Content Generation with Apache Airflow](https://www.conf42.com/Machine_Learning_2024_Tamara_Janina_Fingerlin_a_genai_pipeline) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
