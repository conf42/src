# Using AI to read 5.2 million lines of COBOL before you migrate them

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/ai-assisted-mainframe-modernization-cobol

In short: Sanath Chilakala of NTT DATA at Conf42 SRE 2025 on AI-assisted mainframe modernization, from dependency mapping to generated tests.

The hardest part of a mainframe migration is not writing the new system; it is understanding the old one. At Conf42 Site Reliability Engineering (SRE) 2025, Sanath Chilakala, Director of Digital Solution Architecture at NTT DATA, made the case for using AI first as a reader: mapping dependencies, mining old documentation and generating tests, so that a legacy core can move without the downtime nobody is allowed to have.

The talk centres on a financial services case study: a 30-year-old core banking system, about 5.2 million lines of COBOL, roughly 400 mission-critical dependent applications, and a strict zero-downtime requirement.

## Four reasons these projects go sideways

Sanath opens with the usual suspects, and they are usual for good reason. Legacy dependencies: decades of logic with limited documentation and tangled interdependencies. The knowledge gap: COBOL skills are scarce, so few people can even explain what the current code does. Operational risk: these systems run transaction-heavy workloads where downtime is expensive. And performance expectations: the new platform is expected to beat the old one, at scale, from day one.

None of that is news to anyone who has stood near a mainframe. What the talk adds is where AI fits against each item.

## Let the model read the manuals

The most practical idea is applying NLP to the existing documentation. Manuals and design docs get ingested, the system builds semantic mappings between components, and a knowledge graph ties the sources together. In the case study, that drove automated dependency mapping across the estate, the part of the job that usually eats months of interviews with the last people who remember why a batch job runs at 2am.

Sanath also shows AI-driven capacity prediction for the target platform, comparing traditional estimates and AI estimates against actual usage. He puts AI-driven prediction accuracy at around 95%, against 60 to 70% for even mature traditional approaches.

## Testing is the real bottleneck

He is blunt that manual testing has always been the weak spot in migration planning. His AI testing framework has four parts: generating test scenarios from documentation, user stories and product docs; executing them automatically and pointing at the failing code; recognising patterns across test runs to inform later migrations; and refining the test set as the model learns, for better coverage over time.

For the banking case study, the outcomes he reports are a 72% reduction in critical production incidents, a migration timeline cut by 14 months, $4.3 million in cost savings, and 99.998% uptime maintained throughout.

## A phased rollout, and honest mitigations

The implementation framework is sensible and unglamorous: assess and catalogue systems with automated discovery, pilot on a small MVP, integrate AI tooling into existing SRE practice (code analysis, predictive monitoring, automated testing), then scale across the enterprise. The mitigations section is worth a listen too: data cleansing pipelines and quality scoring with human review for edge cases, using AI to quantify and prioritise technical debt, and pairing scarce mainframe veterans with AI specialists so knowledge actually transfers.

The closing segment turns to quantum computing as a future direction for optimisation, security and capacity planning. Sanath is clear that this is not here today, so treat it as a look ahead rather than a plan.

## Who should watch

Architects and SREs facing a mainframe or other legacy-core migration, especially in banking or insurance, and anyone who needs to argue for AI-assisted discovery and testing budget. If you want code-level COBOL refactoring techniques, this talk stays at the architecture and programme level.

## Related Conf42 talks

- [Modernizing Legacy Applications: strategies and trends](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies) by Rajkumar Chindanuru surveys the wider modernization options.
- [Modernizing Legacy Systems: Achieving Innovation and Stability](https://www.conf42.com/Machine_Learning_2025_Sasidhar_Reddy_Somula_systems_legacy_modernizing) by Sasidhar Reddy Somula focuses on keeping stability while you change.
- [Monolith to Microservices with AWS App2Container and Amazon Q](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization) by Richard Lees and Jorge Alvarez shows tooling for the next step after discovery.

[Watch Sanath Chilakala's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanath_Chilakala_ai_powered_mainframe)

[Watch the talk on YouTube](https://youtu.be/KGkjJWkjH18).

## Watch the talk

[AI-Powered Mainframe Modernization: Enhancing Reliability in Legacy System Transformation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanath_Chilakala_ai_powered_mainframe) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
