# Earthquake alerts in the minutes before the shaking arrives

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/earthquake-alerts-lambda-kafka-dynamodb

In short: Vlad Onetiu of DataIceberg at Conf42 SRE 2025 on a serverless earthquake alert system built on AWS Lambda, Confluent Kafka and DynamoDB locks.

An earthquake alert that arrives after the earthquake is a history lesson. At Conf42 Site Reliability Engineering (SRE) 2025, Vlad Onetiu, Software Automation Engineer and DevSecOps at DataIceberg, showed the serverless system he built to turn seismic sensor data into SMS, email and Telegram notifications fast enough to use the minutes between a quake starting and its full waves reaching cities far from the epicentre.

It is a research project with a real architecture behind it: AWS Lambda producers and consumers, Confluent Kafka for parallel fan-out, DynamoDB for subscribers, and three iterations of a locking scheme that make the talk worth watching for anyone who has fought duplicate deliveries.

## The problem: a good alert system that is often late

Vlad's motivation is the Romanian government's alert application, which pushes warnings about weather, accidents and infrastructure failures to phones. His complaint is about timing: in many cases the alert lands after the event has unfolded. His example: if you are already looking at the rainbow, the storm warning is not much use.

Earthquakes cannot be predicted reliably, so he does not try. Instead he uses distance as the advantage. A government-linked seismic research institute runs a rapid alerting project with physical sensors in Romania's most active seismic area, emitting data on even very small movements. Because major cities sit hundreds of kilometres away, there are a couple of minutes between detection and the strongest shaking arriving. The system listens to that feed and fans the alert out to subscribers, whether people or critical infrastructure operators.

## Why serverless fits a system that is idle almost always

The serverless choice is practical. Nothing needs to run 24/7 between earthquakes; what matters is spinning up enough capacity in milliseconds when one hits, and not paying for idle servers the rest of the year.

The backbone is Lambda producers listening to the sensor data and writing to Kafka, with multithreading to use each instance's full CPU and a "topic roulette" so separate threads do not write into the same partitions. Each partition triggers Lambda consumers, which iterate the subscriber table in DynamoDB and send through Twilio for SMS, Amazon SES for email, and Telegram as a backup channel. Minor failures (network blips, latency) are retried; major failures land in an SQS dead-letter queue for manual investigation. Consumers are kept warm because cold starts in the final hop are exactly where you cannot afford them.

## Three versions of not notifying the same person twice

The best part is the concurrency story. Early on, parallel consumers raced: one subscriber could get several notifications while another got none.

Version one adds a custom timestamp lock per subscriber item in DynamoDB, plus optimistic locking with a version field, so an item that is being notified or was just notified is skipped. It works, but triggers waste time colliding on the same items. Vlad describes it as watching a row of dominoes from the front.

Version two segments the subscriber list, for example IDs 1 to 400, and locks per segment, so each Kafka-triggered worker owns its slice and race conditions disappear. The new problem: one worker per big segment is slow.

Version three allows a configurable maximum number of workers per segment, splitting the work inside it without conflicts. The dominoes are now viewed from the side, with several soldiers per row.

## Scaling by subscriber count, not by guessing

Since predicting the next quake is off the table, autoscaling keys on the number of subscribers: threads, Kafka topics and partitions, consumer triggers and warm instances all step up as the list grows. The first version used Python and AWS CLI scripts inside an orchestrating Lambda; the team is moving it to Terraform driven by GitHub Actions, which also gives them versioned snapshots of the infrastructure to roll back to. Vlad also mentions Amazon Kinesis as a possible Kafka replacement, to keep traffic inside AWS and cut latency.

## Who should watch

Anyone building fan-out notification systems, Lambda-plus-Kafka pipelines, or DynamoDB workloads with contention. The locking iterations are the transferable lesson. Note that the project is protected under licence; Vlad asks anyone wanting to build on it to contact him first.

## Related Conf42 talks

- [Notification Systems: Scaling to Millions While Preserving Millisecond Latency](https://www.conf42.com/Golang_2025_Ankita_Kamat_notification_latency_scaling) by Ankita Kamat tackles the same fan-out problem in Go.
- [What happens when DynamoDB explodes?](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide) by Erez Berkner is a practical companion for the DynamoDB side.
- [Migrating to Multi Cluster Managed Kafka with 0 Downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime) by Natan Silnitsky covers running managed Kafka in anger.

[Watch Vlad Onetiu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vlad_Onetiu_serverless_confluent_kafka)

[Watch the talk on YouTube](https://youtu.be/VFEM4u4OpJ8).

## Watch the talk

[Real-time earthquake alert system: Leveraging Serverless architecture with Confluent Kafka](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vlad_Onetiu_serverless_confluent_kafka) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
