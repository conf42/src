# AI in data pipelines: start with the pain points, then scale

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/ai-assisted-data-pipelines-start-small

In short: Srinivas Murri at Conf42 DevOps 2025 on using ML to catch data anomalies, scale pipelines and fix records, and how to adopt it in small steps.

Every data engineer has lost a night to one field with the wrong type. Srinivas Murri, who brings 18 years of data engineering experience, opens his Conf42 DevOps 2025 talk with exactly those late-night debugging sessions, then argues that machine learning can take over much of that firefighting: flagging anomalies as data flows, adjusting resources under load, and repairing records. His practical advice is to adopt it slowly, starting from your worst pain points.

Scope check: this is a big-picture talk. Several examples are explicitly hypothetical, and there is no code or tool walkthrough. It is best taken as a framing for where ML fits in a pipeline.

## The old way was throwing hardware at it

Srinivas describes early pipelines as a factory line: move a few files, clean them, run a report. As data grew larger, more varied and less structured, the line kept breaking. A source went offline, a transformation failed on a type mismatch, and the fix took hours. The standard responses were more hardware or more custom scripts, and neither was sustainable.

## Where ML helps

He names four places. Data quality checks that flag anomalies in real time instead of someone checking by hand, and that learn from the manual corrections engineers make. Resource scaling that adjusts to load, his example being a flash sale such as Black Friday when traffic spikes with no warning. Bottleneck prediction based on past performance, so a pipeline running slower than usual triggers an adjustment before it breaks. And real-time fraud detection, where models trained on transaction history spot suspicious patterns as they happen.

The most tangible example is record repair. He points to NLP-style techniques for unstructured data like logs and text, and for fixing records: inferring a missing city from a postcode, or correcting a misspelled name (he uses his own name, typed without one letter) based on what the model has learned.

He also describes a client whose daily sales forecasts were delayed by slow processing, which matters when decisions are due before 8 a.m. After moving to AI-driven pipeline management, he says, they generated forecasts in hours instead of days.

## Start small and earn trust

The adoption plan is the most useful part. Assess the current pipeline and list every pain point in a backlog. Pick tools that fit your architecture. Apply a model to one problem on a limited scale, measure whether it helped, and only then expand across the data platform. He places fully self-healing pipelines as a long-term north star, not something to expect on day two. The role he sees for engineers is working alongside these systems, which he calls augmented engineering.

## Who should watch

Data engineering leads looking for a way to explain to stakeholders where ML belongs in the pipeline, and engineers early in that journey. If you already run anomaly detection in production, you will want a more hands-on talk.

## Related Conf42 talks

- [Harnessing AI for Chaos-Resilient Data Quality](https://www.conf42.com/Chaos_Engineering_2025_Shashank_Reddy_Beeravelly_ai_data_quality) by Shashank Reddy Beeravelly goes further into the data quality piece.
- [AI-Driven ETL Evolution: Harnessing Machine Learning for Scalable, Intelligent Data Pipelines](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines) by Sudhakar Kandhikonda covers similar ground for ETL.
- [Monitoring AI Pipelines Output As Product](https://www.conf42.com/Machine_Learning_2021_Hila_Fox_Monitoring_AI_Pipelines_Output_As_Product) by Hila Fox asks how you watch the models once they are in the pipeline.

[Watch Srinivas Murri's talk](https://www.conf42.com/DevOps_2025_Srinivas_Murri_smart_data_pipelines)

[Watch the talk on YouTube](https://youtu.be/dju387QxWBk).

## Watch the talk

[Smart Data Pipelines: Revolutionizing Data Engineering with AI Automation](https://www.conf42.com/DevOps_2025_Srinivas_Murri_smart_data_pipelines) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
