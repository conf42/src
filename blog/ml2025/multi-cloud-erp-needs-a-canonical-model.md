# Multi-cloud ERP needs a canonical model for shared data

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/multi-cloud-erp-needs-a-canonical-model

In short: SPL Consulting's Srinivasan Pakkirisamy at Conf42 Machine Learning 2025 on syncing data across Oracle Cloud ERP, Workday, Salesforce and Blue Yonder.

The same company you buy from is a supplier in Oracle Cloud ERP, an account in Salesforce and a vendor in Blue Yonder, and each system cares about different attributes. At Conf42 Machine Learning 2025, Srinivasan Pakkirisamy, Director of Technology Portfolio at SPL Consulting, laid out a framework for integrating best-of-breed cloud ERP stacks, and his answer to that naming mess is a canonical data model agreed up front.

He opens with the cost of getting it wrong: his slides claim that over 67% of multi-cloud integration projects overrun because of data and integration complexity.

## Best-of-breed means many schemas

Enterprises increasingly pick a specialist per domain: Oracle Cloud ERP for finance, Workday for human capital management, Salesforce for CRM and Blue Yonder for supply chain. Each is strong in its lane, and each was designed with its own data philosophy. Oracle brings complex chart-of-account segments and business rules, Workday employee records span 23 related objects with 200-plus attributes and SOAP-based services, and Salesforce runs an event-driven architecture that emits millions of event notifications a day in large deployments.

Pakkirisamy separates two problems. **Schema heterogeneity** is structural: different shapes for overlapping data. **Semantic mapping** is subtler: the supplier/account/vendor example, where the entity is the same but the meaning, hierarchy and rules differ. He says semantic reconciliation can consume around 43% of development effort.

## Three ways to normalise

The options he compares:

- **ETL**: extract, transform, load. Simple and widely used, but the mapping logic piles up in the transform layer.
- **Schema mapping engines**: tools that hold mappings for many ERPs so integrations reuse them.
- **Canonical data models**: each system of record agrees a standard format and publishes it, pub/sub style, so consumers get one shape. Expensive to design, cheaper to live with.

He clearly favours the third, and he's honest about the bill: expect a 25 to 30% increase in initial effort, offset later by lower maintenance costs.

## Timing and conflicts are the real bugs

Synchronisation brings its own failure modes. He cites eight to 15 seconds of propagation delay for standard transactions and up to minutes for complex ones, and many data elements operate under eventual consistency. In bidirectional sync, he reports that 6 to 8% of records hit update conflicts, rising to 12 to 15% with frequent modifications.

His conflict-resolution menu: timestamp-based (last write wins), domain-specific rules (the system of record wins, so Oracle owns the supplier, Salesforce the customer), manual reconciliation where neither works, and conflict-free replicated data types (CRDTs) as the direction the industry is heading. Building blocks he names include Salesforce change data capture, which slashes data volume compared to full synchronisation, and Kafka as an event-streaming backbone.

## Security and drift

Data in flight between clouds widens the attack surface. He covers cross-platform authentication with OAuth 2.0, automated compliance monitoring, layered encryption in transit (outdated cipher suites and TLS misconfigurations show up in the incident stats), and automated detection of schema drift, since undetected schema changes cause a good share of integration failures.

## Phase it

The implementation path is sequential on purpose: data profiling and mapping (tools plus domain experts in the room), canonical model design, integration pattern selection per data element (timing, volume, transformation complexity, recovery), synchronisation, then monitoring and governance. A typical large implementation, he says, ends up with five to eight distinct integration patterns. Looking ahead, he expects ML-assisted mapping tools and smarter, context-aware conflict resolution.

## Who should watch

Enterprise architects and integration engineers living between Oracle, Workday and Salesforce, and anyone about to propose point-to-point integrations as a temporary fix. Despite the conference, there's little machine learning here; it's a solid data-integration talk.

## Related Conf42 talks

- Sridhar Dachepelly on [test orchestration in ERP systems with Go and cloud-native architectures](https://www.conf42.com/Golang_2025_Sridhar_Dachepelly_testing_erp_orchestration).
- Neelima Aderu on [AI-assisted SAP integration during mergers and acquisitions](https://www.conf42.com/Kube_Native_2025_Neelima_Aderu_sap_integration_mergers).
- Satya Purella on [secure, scalable integration platforms for fintech](https://www.conf42.com/Kube_Native_2025_Satya_Purella_integration_fintech_platforms).

[Watch Srinivasan Pakkirisamy's talk](https://www.conf42.com/Machine_Learning_2025_Srinivasan_Pakkirisamy_multicloud_erp)

[Watch the talk on YouTube](https://youtu.be/2xG8HzLQURA).

## Watch the talk

[Mastering Multi-Cloud ERP Integration: A Framework for Data Normalization and Synchronization](https://www.conf42.com/Machine_Learning_2025_Srinivasan_Pakkirisamy_multicloud_erp) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
