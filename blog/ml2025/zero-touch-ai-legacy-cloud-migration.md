# Zero-touch migration starts with the system nobody documented

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/zero-touch-ai-legacy-cloud-migration

In short: Narendra Chennupati at Conf42 Machine Learning 2025 on an AI middleware framework that discovers, maps and migrates legacy workflows to the cloud.

The hardest part of a legacy migration is usually the knowledge that walked out the door with the people who built the system. At Conf42 Machine Learning 2025, Narendra Chennupati, a senior software engineer with more than ten years in enterprise architecture across healthcare, banking, finance and insurance, proposes a zero-touch, AI-driven middleware that discovers, maps and migrates legacy workflows with as little manual work as possible.

It's a framework talk: layers, stages and industry patterns rather than a live demo. If you're scoping a mainframe exit, it gives you a decent vocabulary for the parts a migration needs to automate.

## Why lift-and-shift keeps hurting

Chennupati starts with the three classic routes: lift and shift, re-platforming and refactoring. All three, he argues, still lean on manual integration work, and that brings the same failure modes every time. Specialists who understand both the old and the new stack are rare. Documentation is outdated or missing. Migration happens step by step, which limits parallel work. And human error creeps in during the transition.

His list of pain points will look familiar to anyone who has run one of these projects. The original architects have retired or moved on. Dependencies surface only mid-migration, so the scope grows while the timeline slips. Data quality problems show up late and need cleaning nobody planned for. And testing grows with system size until doing it by hand stops being realistic.

## Six layers between the old system and the new one

The core of the talk is a layered architecture borrowed in spirit from zero-touch network orchestration. A perception layer watches the legacy system through non-invasive methods. An intelligence layer builds a model of what the system actually does. An orchestration layer coordinates the transformation, an execution layer carries out migration tasks through APIs, a governance layer enforces organisational policy, and an optimization layer keeps tuning performance and resource allocation.

Feeding those layers are the technologies he names: NLP to pull domain knowledge out of unstructured docs, code comments and user manuals; machine learning to find patterns in system behaviour; knowledge graphs to represent components and their relationships; computer vision to map user interactions in systems that have no API at all; and ensemble methods to make the whole thing more robust.

## Mine the logs, find the shadow workflows

The four-stage methodology is the most practical part. First, system analysis: monitor without disruption and build an inventory of components, interactions and dependencies. Second, workflow discovery: process-mining algorithms read event logs to reconstruct the business processes people actually run, including the shadow workflows and exception paths nobody wrote down. Third, code transformation into modern languages while preserving behaviour and generating equivalent APIs. Fourth, continuous validation, with a digital simulation to test migration plans and automated comparison of responses between legacy and migrated components.

That second stage is the one to steal even if you never automate the rest. The process the business thinks it has and the one in the event logs are rarely the same process.

## Same idea, four industries

Chennupati walks through sector patterns: mainframe COBOL to microservices in finance (transaction integrity and regulatory compliance), customised on-prem ERP to cloud-native ERP with IoT in manufacturing, departmental patient systems to a unified platform in healthcare (privacy and fragmentation), and network management systems to cloud-native orchestration in telecom (hardware dependencies and old protocols). He closes with headline figures of 70% cost reduction, 60% time savings and 90% lower risk compared with traditional approaches; the talk presents them as the framework's results rather than walking through a specific measured project.

He is also candid about the limits. Heavily customised proprietary systems resist standard analysis, hardware dependencies and non-deterministic behaviour remain hard, security-through-obscurity in old systems clashes with modern requirements, and complex scenarios still need a human-AI collaboration model.

## Who should watch

Architects and engineering managers planning a large modernisation who want a structured way to think about discovery and validation. Engineers looking for tooling recommendations or code will find it high level.

## Related Conf42 talks

- Sanath Chilakala on [AI-powered mainframe modernization and reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanath_Chilakala_ai_powered_mainframe).
- Suman Neela on [middleware strategies for bridging legacy and cloud-native systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Suman_Neela_bridging_legacy_cloud).
- Rajkumar Chindanuru on [strategies and trends for modernizing legacy applications](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies).

[Watch Narendra Chennupati's talk](https://www.conf42.com/Machine_Learning_2025_Narendra_Chennupati_migration_legacy_integration)

[Watch the talk on YouTube](https://youtu.be/7vy9N8DdAw4).

## Watch the talk

[AI-Powered Zero-Touch Integration: Revolutionizing Legacy System Migration to Cloud Architectures](https://www.conf42.com/Machine_Learning_2025_Narendra_Chennupati_migration_legacy_integration) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
