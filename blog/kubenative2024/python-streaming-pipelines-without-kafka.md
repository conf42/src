# A Python engineer, a price recommender, and no Kafka cluster to babysit

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/python-streaming-pipelines-without-kafka

In short: Bobur Umurzokov (GlassFlow) at Conf42 Kube Native 2024 on building real-time Python data pipelines on serverless infra, skipping Kafka and the JVM

Plenty of data teams want real-time pipelines and very few want to run Kafka to get them. At Conf42 Kube Native 2024, Bobur Umurzokov, Developer Relations Manager at GlassFlow, tells the story of Bob, a Python data engineer who wants an AI price recommender for a used-car site, and argues that a Python-native, serverless stream processor gets Bob to production without a JVM, a broker or a Kubernetes crash course.

It is a vendor talk: the second half is a demo of GlassFlow, his company's product. The first half is a fair tour of why the classic Debezium-plus-Kafka stack scares small teams.

## What was wrong with the obvious design?

Bob's first sketch is the textbook one: Debezium captures changes from the primary database, Kafka carries the events, and a Python prediction service calls the OpenAI API and pushes a suggested price to the website and an analytics tool. Then the constraints arrive. Bob has no Kafka experience, no DevOps background and no time to learn Kubernetes. He wants everything in Python, he wants several engineers working on one pipeline, and the prediction service has to notify the web app in real time.

The war stories he collects are the useful part. Umurzokov describes users "taking nine months to implement production ready Kafka based data pipelines if they are self managed", and companies where 50 teams lean on a single Kafka cluster that one person understands. The open questions of self-managed Kafka get a list of their own: who owns it, what the right configuration is, one cluster or several, how to upgrade brokers, how to size storage per topic, and how to monitor any of it.

## Does managed Kafka fix it?

Partly. He names Redpanda, Aiven for Apache Kafka, Confluent and WarpStream, and points out what they leave on your plate: someone still has to design the setup, watch for over-provisioning and fluctuating bills, and run transformations somewhere else. His example is Amazon MSK, where transformation logic means paying for Lambda functions on the side. The data engineer is still waiting on a DevOps ticket to get a proof of concept running.

## Why a Python stream processor?

His pitch for Python stream processing frameworks is that they fold the streaming platform and the stream processor into your application code. "No JVM, no wrapper, no orchestrator or server side engine you need," Bobur Umurzokov said at Conf42 Kube Native 2024. You keep pandas and whatever libraries you already use, you can try a pipeline from a Jupyter notebook, and the original data stays in the primary database while the framework runs a transformation layer on top. He also nods at alternatives that are not Python frameworks at all: cloud-native queues from Azure, Google and Amazon, and NATS.

## What does the GlassFlow demo show?

The second version of Bob's architecture swaps Debezium and Kafka for Supabase and GlassFlow. A Supabase webhook fires on every insert, update or delete in the car price table, GlassFlow receives the event, a Python transformation function calls OpenAI's chat completion endpoint to predict the price, and the result goes to a webhook destination (webhook.site in the demo).

The walkthrough in the GlassFlow web app is five steps: name the pipeline, pick a webhook source, paste the transformation function, set the destination, create. The Supabase side needs the pipeline ID and an access token in an HTTP header. The demo also has the most honest moment of the session: the first run fails because the function imports OpenAI and the pipeline does not list it as a dependency. Add it to the requirements, insert four rows again, and four transformed events land at the webhook.

Under the hood, he says, GlassFlow runs on Docker, NATS and Kubernetes, so the cluster is still there; it just belongs to someone else. Other example pipelines he mentions: clickstream analytics with Streamlit or Plotly dashboards, classified ads enriched with LangChain or OpenAI and stored in Redis, Airbnb listings feeding a Weaviate vector database, and log anomaly detection.

## Who should watch

Python data engineers and data scientists who need a real-time proof of concept and have been told the first step is a Kafka cluster. Platform teams can watch it too, as a reminder of how the Kafka ownership question looks from the other side of the ticket queue. If you already run Kafka happily, the first half will feel familiar and the second half is a product demo.

## Related Conf42 talks

- Mohamed Moussaoui on [NATS as a cloud-native challenger to Kafka](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka), at the same event.
- Ankit Virmani on [streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines) at Conf42 Cloud Native 2024.
- Tim Spann on [Apache Pulsar development in Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.

[Watch Bobur Umurzokov's talk](https://www.conf42.com/Kube_Native_2024_Bobur_Umurzokov_jvm_kafka_streaming_data)

[Watch the talk on YouTube](https://youtu.be/I1Y5iEYwYOM).

## Watch the talk

[No JVM, no Kafka: Shape the future of streaming data pipelines](https://www.conf42.com/Kube_Native_2024_Bobur_Umurzokov_jvm_kafka_streaming_data) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
