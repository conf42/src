# Resilience from the ground up, from Spring Boot to Kubernetes

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/cloud-native-resilience-spring-boot-to-kubernetes

In short: Praful Konduru of Meta at Conf42 Cloud Native 2025 walks through redundancy, loose coupling and graceful degradation with Spring Boot, Docker and Kubernetes.

Resilience is cheapest when it is designed in on day one, and most expensive when it is bolted on after the first outage. That is the thread through Praful Konduru's talk at Conf42 Cloud Native 2025, where the Meta software engineer, drawing on a decade that also included Amazon and PayPal, walked from design principles to a running container in about half an hour.

This is a good first talk on cloud-native resilience. Praful shows code on most slides, keeps the examples deliberately small, and is upfront about it: the e-commerce case study near the end is, in his words, "super hypothetical".

## What resilience means here

His working definition: systems that scale efficiently and keep their performance and availability when things go wrong. He separates three properties that often get blurred. Scalability is handling more load by adding resources. Elasticity is adjusting resources up and down with demand, so you are not paying for a million-customer day on a quiet Tuesday. Resilience is recovering from failure gracefully.

## Four principles, each with a reason

- **Redundancy.** Run multiple copies of every important component, so traffic can move when one server dies.
- **Loose coupling.** Minimise dependencies so a failure in one area does not cascade.
- **Fail fast and degrade gracefully.** Do not keep the user waiting while a broken instance restarts; route around it, and never leave them staring at an error page.
- **Monitoring with automated recovery.** Detect trouble and scale or restart without a human in the loop.

## The code walk-through

The practical half builds a toy service step by step. A Spring Boot `GreetingController` with `@RestController` and an injected `GreetingService` shows why splitting controller and business logic helps both testing and fault isolation. A Dockerfile on an OpenJDK base image, exposing port 8080, packages it; `docker build` and `docker run` start the container. Kubernetes then takes over for self-healing and automatic scaling of the pods.

He follows with a CI/CD pipeline that runs unit and automated tests on every pull request, across Ubuntu, Windows and macOS runners, and closes the loop with Prometheus for metrics and alerts and Grafana for dashboards, plus the ELK stack for logs.

## Who should watch

Developers moving from writing services to owning them in production, and teams that want a shared vocabulary for resilience before arguing about tools. If you already run chaos experiments and tune pod disruption budgets, this is a refresher at best; the related talks go deeper on fault isolation and continuous resilience.

## Related Conf42 talks

- [Maria Rogova on strategies for fault-tolerant systems](https://www.conf42.com/DevOps_2024_Maria_Rogova_faulttolerant_systems) at Conf42 DevOps 2024.
- [Andrew Robinson on fault isolation with shuffle sharding](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Robinson_fault_isolation_shuffle_sharding) at Conf42 SRE 2021.
- [Uma Mukkara on continuous resilience with chaos engineering](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) at Conf42 Chaos Engineering 2023.

[Watch Praful Konduru's talk](https://www.conf42.com/Cloud_Native_2025_Praful_Konduru_resilience_scalability_faulttolerance), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/utT9fJcvk7A).

## Watch the talk

[Cloud Native Resilience: Building Scalable and Fault-Tolerant Systems](https://www.conf42.com/Cloud_Native_2025_Praful_Konduru_resilience_scalability_faulttolerance) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
