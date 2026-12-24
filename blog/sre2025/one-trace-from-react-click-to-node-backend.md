# Follow one trace from the React click to the Node.js backend

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/one-trace-from-react-click-to-node-backend

In short: Twilio staff engineer Mohit Menghnani at Conf42 SRE 2025 on unified full-stack observability for React and Node.js with trace propagation.

A slow page is a whodunit with four suspects: the React render, the network, the Node.js handler and the database. Mohit Menghnani, staff software engineer at Twilio working on the phone numbers product, made the case at [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) that you only solve it quickly when the frontend and backend share one trace, so a user's click can be followed through every hop instead of reconciled across two teams' dashboards.

This is an approachable, practical talk aimed at full-stack teams. It covers concepts, standards, KPIs and tooling choices rather than a deep code demo.

## Two dashboards, zero answers

Menghnani's analogy is a play: you can't follow it by watching only the actors or only reading the script. Treat a React frontend and a Node.js backend as isolated systems, each with its own dashboard, and the interaction between them is exactly what nobody sees. Unified full-stack observability is his name for a single view from the user's interaction in the UI through server logic down to the data layer, with the linking done by tooling rather than by an engineer squinting at timestamps.

The payoffs he lists are the ones that matter on call: lower MTTD and MTTR, shared context between frontend and backend teams, bottlenecks that span the boundary, and anomaly detection across the whole stack.

## Correlation is a header, not a meeting

The core technique is trace propagation. A user action gets a unique ID, and that ID rides along on every backend request it causes. Menghnani points to the W3C Trace Context headers, traceparent and tracestate, as the standard way to carry it, with correlation or session IDs embedded in logs as a complementary approach. Many platforms pair real user monitoring on the frontend with APM on the backend to automate that link, and OpenTelemetry gives you a vendor-neutral way to implement the propagation.

From there it is standard distributed tracing: each operation is a span, spans form a trace, and tools like Jaeger and Zipkin draw the waterfall. His examples are the useful kind. A payment failure that turns out to be the backend timing out on a third-party gateway. Product images loading slowly because the Node.js API that fetches their data is slow. A particular user path in the UI that drives CPU on one backend route.

## Pick KPIs both teams will argue about

The talk proposes a joint KPI set: user-perceived latency, error rates on both sides, end-to-end request latency, throughput, resource utilisation, user engagement metrics and Core Web Vitals. Menghnani's framing is that these numbers are conversation starters for frontend and backend teams, and that a shared dashboard makes it obvious when a change on one side hurt the other.

The best-practice list follows the same logic. Put frontend and backend metrics and traces in one dashboard. Alert on correlated signals, for example only when a spike in frontend errors coincides with rising backend latency, which is a good way to stop paging people for noise. Tag telemetry consistently, define SLOs so everyone knows what good looks like, and review dashboards and alerts regularly. His one-line summary: "we are not just collecting data, but we need to collect the right data."

## The tooling shelf is crowded

Menghnani runs through the field without picking a winner: Datadog and New Relic for full coverage of React and Node.js, Honeycomb, Dynatrace, Elastic Observability, Grafana Cloud, Observe, and OpenObserve as an open-source option, with OpenTelemetry underneath most of them. He mentions that his team at Twilio was evaluating OpenTelemetry, and recommends running a few proofs of concept with free trials and team feedback before committing.

## Who should watch

Full-stack teams running React and Node.js who still debug incidents by comparing two sets of graphs, and frontend engineers who want a gentle introduction to tracing vocabulary. If you already propagate traceparent from the browser and alert on joint signals, this will mostly confirm your setup.

## Related Conf42 talks

- [Distributed tracing for Node.js using OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry), Michael Haberman (Aspecto), Conf42 JavaScript 2021
- [OpenTelemetry or OpenTeleMessy? Solving observability problems while creating new ones](https://www.conf42.com/Observability_2025_Narendra_Reddy_Sanikommu_opentelemetry_messy_problems), Narendra Reddy Sanikommu (NVIDIA), Conf42 Observability 2025
- [Intelligent full-stack observability](https://www.conf42.com/Observability_2025_Manik_Kashikar_landscape_full_intelligent), Manik Kashikar (Thoughtworks), Conf42 Observability 2025

[Watch Mohit Menghnani's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mohit_Menghnani_unlocking_observability_react)

[Watch the talk on YouTube](https://youtu.be/vvnI3mtHQVc).

## Watch the talk

[Unlocking Observability with React & Node.js](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mohit_Menghnani_unlocking_observability_react) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
