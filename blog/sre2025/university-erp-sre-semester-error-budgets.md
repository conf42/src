# University ERPs need error budgets that follow the semester

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/university-erp-sre-semester-error-budgets

In short: Sanjiv Bhagat at Conf42 SRE 2025 on semester-aware SLOs, chaos game days and immutable infrastructure for cloud ERP systems in higher education.

Most systems have a peak season. University ERPs have one with a calendar printed on it: registration week, financial aid disbursement, grade submission. At Conf42 SRE 2025, Sanjiv Bhagat, a program manager with 21 years of project experience including higher-education work, showed how SRE practices turned fragmented campus ERPs into cloud systems that hold up through those peaks, with SLOs and error budgets that change across the semester.

The talk is a reference architecture from real implementations. Lots of named tools, few code samples.

## The headline numbers

Sanjiv puts two results up front: 99.99% uptime during peak registration periods and 78% fewer security incidents. The starting point was the usual campus mess of siloed departmental systems, legacy databases that don't share data across campuses, and plenty of sensitive student and staff data to protect.

## SLOs written for the academic year

This is the idea worth stealing. Instead of one SLO for all seasons, the targets track the calendar:

- **Student portal**: 99.99% uptime during registration with a 500 ms response time objective, and looser thresholds off-peak to save cost.
- **Financial systems**: 99.999% transaction consistency using two-phase commit, prioritised during disbursement cycles with dedicated resources.
- **Faculty services**: grade submission and course management at 1.5 seconds maximum response time and 99.9% availability, extended during non-teaching periods.

Error budgets vary through the semester as well. Quiet weeks allow more experimental deployments; critical academic events get strict change freezes. Dashboards show the remaining budget in real time and drive deployment and maintenance decisions. Anyone who has watched a Friday deploy meet Monday traffic will see the appeal of a calendar that says no for you.

## Architecture built for spikes

The platform is containerised microservices on Kubernetes with automated scaling policies, Istio for traffic management with encrypted east-west traffic, and zero-trust network policies with identity verification. Splitting the monolith let registration and financial aid scale independently when their season arrives, with automatic failover keeping services up when a primary has trouble.

An API gateway does a lot of work. It translates protocols for legacy systems, uses circuit breakers so a failing legacy component degrades gracefully instead of taking everything down, handles SAML federation with research institutions alongside OAuth, and applies rate limiting with fair scheduling so course registration gets priority. Canary deployments and A/B routing let modernisation happen incrementally while the old and new systems coexist.

## Observability that measures students, not just servers

The observability stack is Prometheus with education-specific gauges, a centralised ELK stack with PII-aware filtering, PagerDuty with role-based escalation, and Jaeger for distributed tracing. The detail that matters is the custom instrumentation: registration completion rates and form submission success alongside the technical metrics, plus monitoring of federated identity providers with alerts when single sign-on latency crosses a threshold.

## Break it on purpose, in the quiet weeks

Chaos engineering runs as game days with cross-functional teams during maintenance windows, automated fault injection during non-critical periods, and quarterly resilience tests that grow in complexity. Experiments simulate database loss during registration, identity provider outages and network partitions between services, and every experiment ends with updated runbooks.

Remediation is tiered. Level one fixes run automatically; levels two and three need progressively more approval. ML-based anomaly detection triggers playbooks from pod restarts to database failovers, which he credits with a 65% drop in MTTR.

Infrastructure is immutable: Terraform modules, Packer pipelines building hardened images with monitoring baked in, compliance and vulnerability scans in CI/CD, and blue-green deployments with automated rollback. Security as code uses OPA guardrails, Vault for dynamic credentials, and automated evidence collection for FERPA, GLBA and NIST 800-171.

## Who should watch

Anyone running systems with predictable, brutal peaks, which covers far more than universities. If you only take one thing, take the calendar-aware error budget.

## Related Conf42 talks

- [Ricardo Castro on alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- [Fred Moyer on techniques for SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- [Uma Mukkara on continuous SLO validation using chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Uma_Mukkara_continuous_SLO_validation_using_chaos_engineering).

[Watch Sanjiv Bhagat's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjiv_Bhagat_sre_scale_building) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/BLotdwyHUAk).

## Watch the talk

[SRE at Scale: Building Resilient Cloud Infrastructure for Higher Education ERPs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjiv_Bhagat_sre_scale_building) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
