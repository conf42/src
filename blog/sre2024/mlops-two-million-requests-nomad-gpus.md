# Four ML workers per GPU cut the bill by 4x

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/mlops-two-million-requests-nomad-gpus

In short: Chinmay Naik (One2N) at Conf42 SRE 2024 on scaling eKYC ML models to 2 million+ requests a day on Nomad, GPUs and a cloud-agnostic stack

A GPU running one ML worker at 20% utilisation is an expensive space heater. At Conf42 SRE 2024, Chinmay Naik, founder of One2N, walked through scaling a set of eKYC machine learning APIs to more than 2 million requests a day, and the best moments are the two production incidents, one of which cut GPU cost by four times.

The first few minutes map MLOps onto the DevOps loop (data preparation, training, model registry, serving, monitoring, with continuous training added to CI/CD). Then it turns into a case study, which is where the value is.

## What was being scaled?

The client sold eKYC APIs to B2B customers in sectors such as insurance and telecom, called through a mobile SDK: face matching between two images with a score from 0 to 1, face liveness detection, and OCR that pulls name, date of birth and address from an ID card photo. Requests went through a load balancer to an API layer, onto RabbitMQ, to GPU-backed ML workers, with results in Postgres and Redis and images in object storage.

The targets: 99% availability during business hours, under 3 seconds latency at the 95th percentile, and costs kept under control.

## Why cloud-agnostic, and why Nomad?

Every component had a portable option: S3, GCS or MinIO for images; self-hosted Redis or ElastiCache; RabbitMQ rather than SQS; Postgres on RDS or Cloud SQL. The point was to run the same code on any cloud, on premises, at a customer site or air-gapped. Chinmay Naik said at Conf42 SRE 2024 that "we could package the same wine in a different bottle". HashiCorp Nomad was the orchestrator, not Kubernetes, because the team needed something simple to run on premises and had Nomad experience, not self-hosted Kubernetes experience.

## Removing single points of failure

RabbitMQ ran as a three-node cluster with queue replication across availability zones. ML workers were spread across zones too, except the cloud provider offered GPUs in only two of the three, so autoscaling and deployment automation had to learn about a two-zone exception. Redis and Postgres went to managed services: stateless is easy, stateful is hard, and the ML side was hard enough.

## Autoscaling with linear regression and a manual override

Capacity planning started at the bottleneck, the ML workers, with long load tests per model to find how many requests one GPU node sustains. The autoscaler is refreshingly simple. A capacity predictor runs every 20 minutes, takes the request rate, its growth and the current node count, and uses linear regression to predict the desired node count. The autoscaler updates Nomad and posts the change to Slack. Time-based rules pre-warm the fleet before stores open, and a manual override covers marketing campaigns. He says it has run for years without trouble.

## Incident one: the 20% GPU

With Nomad's Docker driver they ran one ML worker per GPU and saw about 20% utilisation. After digging through Nomad GitHub issues (#6708 is still open, he notes), they switched to the raw_exec driver running Docker Compose, which fit four workers on one GPU at about 80% utilisation. "It straight away brought our cost down by four x." The price is that Nomad no longer handles graceful shutdown for you, so they wrote scripts to tear the containers down properly.

## Incident two: 25-second responses with idle workers

During a rollout to new stores, response times went above 25 seconds against a 3-second target. Workers had no queue depth and no processing lag. The culprit was on the API side: only 5 goroutines consumed result messages from RabbitMQ. Raising that to 30 brought responses back under 3 seconds. The lesson in his words: "our preconceived notion and the first response was to look at workers as a problem". They added cross-service latency tracking afterwards.

## Who should watch

SREs inheriting ML workloads, and anyone paying for GPUs that sit mostly idle. His other lessons: data quality matters most, operations work is a first-class citizen, and collaboration with data scientists shrank the model image from about 10 GB to under 3 GB, which made new nodes ready much faster.

## Related Conf42 talks

- Chinmay Naik on [real-world Go concurrency](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) at Conf42 Golang 2024.
- Noa Goldman's [hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.
- Tomas Fernandez on [MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) at Conf42 Machine Learning 2024.

[Watch Chinmay Naik's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Chinmay_Naik_devops_mlops_scaling)

[Watch the talk on YouTube](https://youtu.be/Au73jDVCoNg).

## Watch the talk

[From DevOps to MLOps: Scaling Machine Learning Models to 2 Million+ Requests per Day](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Chinmay_Naik_devops_mlops_scaling) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
