# Apache Airflow as the scheduler for network automation in Python

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/apache-airflow-network-automation-python

In short: At Conf42 Python 2025, Dileesh Chandra Bikkasani of AT&T Labs uses Apache Airflow DAGs to orchestrate network provisioning, speed tests and config jobs.

Network operations already run on Python scripts. Dileesh Chandra Bikkasani, Lead Software Engineer at AT&T Labs, argued at Conf42 Python 2025 that the missing piece is an orchestrator, and that Apache Airflow fits: DAGs for provisioning, telemetry and configuration jobs, retries and alerts built in, and a UI that shows where a run broke.

The talk is half slides, half a local Airflow demo, and works as an introduction to Airflow for people who know networks better than data pipelines.

## Networks outgrew hand-run scripts

Dileesh frames the problem in three parts. Complexity: layered architectures mixing legacy and modern systems, with many device types and protocols in one network. Scale: connected devices from watches to industrial IoT keep multiplying and getting denser per area. Latency and allocation: bandwidth, compute and storage have to be shared without creating bottlenecks, and something like an AR/VR stream won't tolerate lag.

Python is already the language of the fixes. He lists Netmiko and Paramiko for SSH-based device configuration, NAPALM and PySNMP, Ansible, NetworkX for topology analysis and simulation, and Pandas and NumPy for telemetry and logs. Software-defined networking and network function virtualisation controllers expose Python interfaces too.

## What Airflow adds

Airflow is open source, written in Python, and organises work as directed acyclic graphs: you define the tasks, their order and dependencies, and a schedule written like a cron expression. Operators and hooks connect to AWS, Azure and many other systems, and you can write your own.

Scaling is an executor choice. Start with the local executor on one machine, move to Celery to parallelise across workers, and use the Kubernetes executor to run tasks as pods. Failed tasks retry according to rules you set, and alerts go to Slack, email, Teams or Discord. His point about maintenance lands well: a thousand-line script tells you nothing when it fails at line 700, while a DAG shows which task failed and keeps its logs.

## The telecom use cases

The concrete examples come from his work with clients. SIM provisioning automates physical and virtual SIMs and IMSI range management, talking to each downstream system over whatever it speaks (SSH, Telnet or LDAP), validating the result and notifying someone at the end. He mentions using it for provisioning against the HSS for FirstNet, the US first-responder network, where it ran much faster than the legacy process. Other DAGs gather telemetry for speed tests and KPI anomaly checks, push configuration to routers and switches, and chain ETL into ML models for failure prediction.

## The demo

He starts Airflow locally with `docker compose up`, which brings up the web server, scheduler and a Postgres 13 metadata database. The tour covers pausing and activating DAGs, user and role management, stored connections with a test button, an example DAG with a graph view and per-task logs, and the REST API through Swagger. Secrets in connections are encrypted with a Fernet key.

## Who should watch

Network engineers who already script with Netmiko or Ansible and want scheduling, retries and visibility should watch. If you run Airflow in production already, the demo will be familiar; the telecom examples are the new part.

## Related Conf42 talks

- [Tamara Janina Fingerlin: How to use common Python frameworks to test Apache Airflow data pipelines](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines), the next thing you'll need once DAGs carry production work.
- [Jason Belk: Introduction to Ansible for Network Engineers](https://www.conf42.com/Cloud_Native_2022_Jason_Belk_ansible_network_engineers), the configuration tool Airflow would schedule.
- [Sruthi Erra Hareram on optimising PySpark and Airflow workflows in cloud-native environments](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization), Airflow at scale on Kubernetes.

[Watch Dileesh Chandra Bikkasani's talk](https://www.conf42.com/Python_2025_Dileesh_Chandra_Bikkasani_network_performance_automation)

[Watch the talk on YouTube](https://youtu.be/GU_2qZXacRs).

## Watch the talk

[Optimizing Network Performance and Automation Using Apache Airflow, Python, and Data Science](https://www.conf42.com/Python_2025_Dileesh_Chandra_Bikkasani_network_performance_automation) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
