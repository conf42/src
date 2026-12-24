# Integration platforms need SLOs for messages, not just endpoints

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/sre-principles-for-enterprise-integration-platforms

In short: Logicgate's Tejaswi Katta at Conf42 SRE 2025 on applying SRE to cloud-native integration with SLOs, tracing, chaos tests and SLO-gated rollbacks.

The integration layer is where every other team's outage becomes your incident. At Conf42 Site Reliability Engineering 2025, Tejaswi Katta, Lead Software Engineer at Logicgate Technologies, laid out how SRE principles apply to cloud-native integration platforms: SLOs that cover asynchronous message delivery as well as synchronous calls, tracing at every integration boundary, chaos experiments against brokers and gateways, and deployments that roll themselves back when SLOs slip.

It's a short framework talk with one financial services case study.

## From ESB to SRE-driven integration

Katta traces the evolution: monolithic point-to-point connections, then service-oriented architecture with enterprise service buses and better reuse, then cloud-native integration with distributed microservices and containers. Each step multiplied the number of services and data sources, and complexity grew with them. The next step, in his framing, is an SRE-driven approach built on observability and automated operations, because traditional monitoring struggles with dynamic scaling and cross-cloud dependencies.

## SLOs that understand asynchronous work

The most useful section is on defining service level objectives for integration. He splits them three ways:

- **Availability** for integration endpoints, message brokers and API gateways, measured both as synchronous request success rates and as asynchronous message delivery guarantees.
- **Latency** for data processing pipelines, with averages and percentiles, plus context-aware thresholds that account for payload size and complexity. A large batch file and a tiny event shouldn't share a latency target.
- **Throughput** for message rates, concurrent connections and transaction volume, including elasticity: how quickly the system scales to meet a spike.

That second point is the one most integration teams miss. A single latency SLO across wildly different payloads either alerts constantly or never.

## Trace every boundary, then break things on purpose

On observability, Katta wants instrumentation at every integration boundary, with tracing, metrics and logs aggregated centrally, dashboards for end-to-end flow health, and alerting tied to SLOs to cut mean time to diagnose. Chaos engineering follows the scientific method: form a hypothesis, inject a controlled failure such as API rate limiting or a message broker outage, measure the response against your SLOs, refine the design. The output is integration flows that heal themselves and keep running under pressure.

## A case study with big numbers

His example is a global financial services firm that moved a legacy integration architecture to a cloud-native platform supporting over 3,000 APIs and more than 500 million daily transactions. The reported results: 99.99% availability, incident response times down 70%, five times the throughput, and 85% of incident remediation automated. He credits comprehensive observability and automated canary analysis. The firm isn't named, so take the figures as a description of the target state rather than a benchmark.

## Security and automation in the same breath

Security gets a zero-trust treatment: service-to-service authentication regardless of network location, centralised secrets with automated credential rotation, data lineage for sensitive fields flowing through pipelines, and API gateways with threat detection for unusual traffic. Automation covers configuration as code managed through GitOps, blue-green and canary deployments that roll back automatically when SLOs are breached, predefined runbooks, and predictive capacity scaling from historical patterns. The culture piece is shared accountability between development, operations and business teams, with blameless postmortems.

His roadmap is four steps: assess current flows and reliability metrics, define business-aligned SLOs, instrument everything with consistent telemetry, then automate operations with reliability gates in CI/CD.

## Who should watch

Teams that own an ESB, an iPaaS or a homegrown integration hub and have never been sure what their SLO should be. It's an outline rather than a build-along, but the SLO breakdown is worth stealing.

## Related Conf42 talks

- Vijaykumar Pasunoori on [data-driven reliability for API gateways in microservices and serverless](https://www.conf42.com/Incident_Management_2025_Vijaykumar_Pasunoori_apigateways_microservices_serverless).
- Fred Moyer on [techniques for SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- Julie Gunderson and Mandi Walls on [reducing trauma in production with SLOs and chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Julie_Gunderson_Mandi_Walls_trauma_production_SLOs_chaos_engineeri).

[Watch Tejaswi Katta's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Tejaswi_Katta_resilient_cloud_native)

[Watch the talk on YouTube](https://youtu.be/No2-DKHt45A).

## Watch the talk

[Resilient Cloud-Native Integration: An SRE Approach to Enterprise Digital Transformation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Tejaswi_Katta_resilient_cloud_native) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
