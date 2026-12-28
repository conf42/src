# Zero-Trust Container Architecture in Regulated Banking: Real-Time Fraud Surveillance at Scale

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Ewuji Oluwaseyi John](https://www.conf42.com/speaker_Ewuji_Oluwaseyi_John) (Senior DevOps Engineer @ ALAT by Wema), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Ewuji_Oluwaseyi_John_container_banking_fraud

## Abstract

Financial-surveillance systems sit on a difficult boundary: they must ingest and analyse sensitive transaction signals quickly enough to support timely intervention, while meeting the access control, auditability, change-control, and availability expectations of a regulated bank. Traditional perimeter security does not adequately protect a distributed workload whose components communicate across clusters, environments, pipelines, and third-party dependencies.

This session presents a practical, zero-trust approach to designing and operating containerised fraud and financial-surveillance workloads. Drawing on the engineering patterns used for enterprise financial monitoring services, it examines how Kubernetes and Docker Swarm can be operated as controlled platforms rather than merely deployment targets. The focus is on the decisions that matter in production: least-privilege RBAC, workload identity, segmented network paths, secure secret delivery, image and dependency controls, immutable deployment artefacts, and auditable promotion between environments.

We will follow the lifecycle of a high-throughput monitoring service from a code change to a safe production release. Attendees will see how policy gates and automated checks can prevent unsafe configuration from progressing, how health signals and alert routing should distinguish security, platform, and business-risk failures, and how rollout strategies such as canary, blue-green, and controlled rollback reduce the blast radius of change. The talk also addresses operational realities that are often missed in reference architectures: balancing segregation of duties with delivery speed, responding to dependency failures, managing emergency changes, and proving what changed after an incident.

This is a vendor-neutral engineering talk for teams running sensitive services in regulated environments. It does not promise a perfect security state; instead, it provides a repeatable way to reduce implicit trust, make risk visible, and deliver critical workloads with stronger evidence of control.

## How to cite this talk

Ewuji Oluwaseyi John, "Zero-Trust Container Architecture in Regulated Banking: Real-Time Fraud Surveillance at Scale", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Ewuji_Oluwaseyi_John_container_banking_fraud
