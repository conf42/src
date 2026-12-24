# Salesforce integration works best with middleware in the middle

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/salesforce-integration-middleware-first

In short: Balaji Bodicherla of T-Mobile at Conf42 SRE 2025 on Salesforce APIs, MuleSoft, platform events and when batch beats real-time.

If Salesforce talks to another system directly and that system goes away, you rewrite the integration. That is the argument Balaji Bodicherla, a Salesforce solution architect at T-Mobile, opens with at [Conf42 SRE 2025](https://www.conf42.com/sre2025): put middleware between Salesforce and everything else, then choose between Bulk API, REST/SOAP and event-driven integration based on volume and latency, not habit.

It is a practitioner's tour of the Salesforce integration toolbox, aimed at people who build and run those integrations. It is also, by design, a Salesforce-and-MuleSoft talk: the tools are the ones that ship with the platform.

## Middleware is your insurance policy

Bodicherla's recommended default is to always have a middleware layer in place. His reasoning is practical rather than architectural purity: if an external system is replaced, the middleware absorbs the change and Salesforce doesn't need rework.

MuleSoft is the obvious candidate, and he walks through the Anypoint Platform pieces: Design Center for API-led connectivity, Exchange for reusable assets and templates, and Runtime Manager for deployment, with CloudHub, Runtime Fabric on Kubernetes, or on-premises when data has to stay put. The API-led approach organises APIs into three layers (system, process and experience) so new capabilities get composed from existing APIs instead of yet another point-to-point link.

Below that sit the prebuilt connectors: AppExchange apps certified by Salesforce (often paid), MuleSoft's catalogue of over 300 connectors, and External Services, which lets analysts call REST APIs from Flow Builder without custom code.

## Pick the API by the shape of the data

The API section is the part worth bookmarking. Bulk API is for large volumes and usually runs as a scheduled night job so it doesn't disrupt business hours; records go in batches, and batches are processed in parallel. REST and SOAP APIs handle records as they are created and need syncing. For real time there are four options: platform events (custom-schema business events over publish-subscribe), Apex triggers on data changes, Change Data Capture (record-level create, update and delete changes, broadcast only to subscribed systems) and the Streaming API with long polling.

His rule of thumb from the best-practices slide is blunt: if a huge amount of data has to move, don't go real-time. Check with the business whether a batch is good enough, and avoid paying for latency nobody needs.

## Measure page time, not just API time

Bodicherla spends a slide on performance measurement, because slow integrations show up as slow pages. Salesforce's Experienced Page Time (EPT) covers the full journey from request through server processing and DOM work to a fully interactive page, and the Lightning component framework tracks rendering times, server round trips and JavaScript execution. The workflow he describes is measure, change the code, then re-measure with the same framework.

## Resilience is boring on purpose

Security gets the expected but necessary list: OAuth 2.0 flows including JWT bearer and SAML assertion, a connected app per external system with granular API access, IP restrictions and session policies, TLS everywhere, Event Monitoring logs, and Shield Platform Encryption as a paid add-on. Governor limits keep tenants honest on the multi-tenant platform.

For reliability, his checklist is what an SRE would write: load test under varied conditions to find bottlenecks, establish throughput baselines for capacity planning, and handle errors with retries with exponential backoff, dead letter queues for manual intervention and detailed logging. Start with a small, well-defined integration, set standards for error handling and monitoring, then scale.

## Who should watch

Salesforce developers and architects, and the SREs and platform engineers who get paged when a nightly sync falls over. If you don't run Salesforce, the integration patterns transfer, but the product specifics won't. There is no live demo; it is slides and experience.

## Related Conf42 talks

- [Salesforce Platform & AI Agentforce as a CloudNative App](https://www.conf42.com/Cloud_Native_2025_Pradeep_Reddy_Guttha_salesforce_ecosystem_development), Pradeep Reddy Guttha (Vertex Pharmaceuticals), Conf42 Cloud Native 2025
- [De-Risking a Legacy CRM Migration in Life Sciences](https://www.conf42.com/Feature_Flags_2026_Jaymin_Sutarwala_crm_migration_salesforce), Jaymin Sutarwala (United Therapeutics Corporation), Conf42 Feature Flags 2026
- [Reacting to an Event-Driven World](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world), Grace Jansen (IBM), Conf42 Enterprise Software 2021

[Watch Balaji Bodicherla's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Balaji_Bodicherla_optimizing_salesforce_integration)

[Watch the talk on YouTube](https://youtu.be/oHLAdOatdp0).

## Watch the talk

[Optimizing Salesforce Integration for Scalable, Real-Time Performance: APIs, Middleware, & Event-Driven Architectures](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Balaji_Bodicherla_optimizing_salesforce_integration) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
