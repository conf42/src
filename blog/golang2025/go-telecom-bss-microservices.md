# Moving telecom billing and support systems to Go microservices

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/go-telecom-bss-microservices

In short: Bhaskara Beeraka of American Family Insurance at Conf42 Golang 2025 on rebuilding telecom BSS in Go with microservices, Kafka, gRPC and cloud-native deployment.

Telecom business support systems (BSS) are the unglamorous layer that bills you, manages your account and decides whether your top-up went through. At Conf42 Golang 2025, Bhaskara Beeraka of American Family Insurance walked through migrating legacy telecom BSS to Go microservices: why Go fits always-on, high-volume transaction systems, and the stack he'd use from Kafka to Grafana.

It's a migration playbook more than a code talk, and the delivery is conversational. The useful part is the concrete tool list and the order of operations.

## Why BSS is a Go-shaped problem

Bhaskara describes BSS as one layer in a stack: network at the bottom, operations support above it, BSS, then customer experience on top. The pressure on it comes from customers expecting real-time services and from digital-native competitors. His case for Go has four parts: compiled performance for high-volume transactions, goroutines and channels for millions of simultaneous connections, a garbage collector that keeps resource use low for always-on services, and cross-platform builds.

## Split by business function, scale by demand

The microservices section is about independence. Each business function (billing, customer management and so on) runs as its own service with its own data store and API. A failing service stays contained, with circuit breakers and timeouts keeping the rest operational. And scaling becomes targeted: billing can grow during a peak without scaling the whole estate. Go's small memory footprint and fast start-up make that rapid scaling practical. He reports the Go implementation handling around 2.5 million transactions an hour with very high uptime, against much lower throughput from the legacy system.

## Security for APIs that talk to everything

Every service exposes APIs to internal callers, external ones and third parties, so security is per call: authentication and authorisation, JWTs built with Go's crypto packages, identity management across services, and AES-256 for customer and financial data at rest and in transit. He also mentions real-time security event processing in Go and alignment with the ITU-T X.805 security architecture for telecom.

## The stack, named

The open-source tool list is the most bookmarkable slide:

- **Data:** CockroachDB for distributed storage, Redis via the go-redis client for caching.
- **APIs:** the Echo framework for high-performance REST, gRPC between internal services, OpenAPI for documentation.
- **Observability:** Prometheus for metrics, distributed tracing, Grafana for dashboards; he credits full observability with cutting time to resolve production issues from hours to minutes.
- **Structure:** Go modules for dependencies, domain-driven design for project layout.
- **Streaming:** Kafka with Go consumers for event-driven, real-time processing.

Containerised with Docker, he notes the Go services occupy roughly 15 to 20 MB each, which makes elastic scaling across clouds cheap. CI/CD with automated tests, cross-compilation, static analysis, security scanning and blue-green or canary deploys lets the team ship to production multiple times a day.

## How to start

His advice for a BSS migration is sensibly incremental: set clear business objectives, define services and their APIs carefully, start with a bounded context that has high business value and moderate risk, grow the Go footprint gradually, invest in training and pair programming, and set performance baselines so you can prove the gains with real telemetry.

## Who should watch

Engineers at telecoms or any transaction-heavy business planning a strangler-style migration off a monolith, and Go teams who want a reference stack for a large back office. If you already run Go microservices in production, the tool list will mostly confirm your choices.

## Related Conf42 talks

- [Ajay Averineni on AI-powered anomaly detection for telecom service reliability](https://www.conf42.com/Observability_2025_Ajay_Averineni_service_telecom_reliability).
- [Abhishek Gupta on Go and Redis, better together](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together).
- [Kirill Parasotchenko on simple but common system design mistakes](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes), worth watching before you split the monolith.

[Watch Bhaskara Beeraka's talk](https://www.conf42.com/Golang_2025_Bhaskara_Beeraka_telecom_microservices_scaling)

[Watch the talk on YouTube](https://youtu.be/bBN4B1Vw4RA).

## Watch the talk

[Go-Powered Telecom BSS: Scaling Enterprise Solutions with Microservices, AI, and Cloud-Native Architecture](https://www.conf42.com/Golang_2025_Bhaskara_Beeraka_telecom_microservices_scaling) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
