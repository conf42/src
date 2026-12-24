# Your AI problem is probably a data mart problem

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/common-data-layer-bi-ai

In short: Metin Sarikaya (Akbank) at Conf42 Rustlang 2024 on why a common data mart layer, not the model, decides whether BI and AI projects work

Before you hire another data scientist, check whether anyone can find the right table. At Conf42 Rustlang 2024, Metin Sarikaya, Head of Data Warehouse, Business Intelligence and Big Data at Akbank, argues that a shared layer of well-built data marts (star schemas on common dimensions) is what makes dashboards trustworthy and AI projects feasible.

Fair warning: this is the one talk of the lineup with no Rust in it. It is a data architecture talk from a bank, and a good one if your models keep starving.

## Data, not models, is what blocks AI

Sarikaya opens with Gartner's 2023 survey of 698 CIOs about what stands in the way of implementing AI. His reading is blunt. "The biggest obstacle is data, specifically accessing the right data," Sarikaya said at Conf42 Rustlang 2024. The second most common problem is the volume and complexity of that data, structured and unstructured, from many sources, in real time.

His conclusion is a reorientation of effort. Instead of worrying about the newest model, ask whether you have access to the right data and can manage it. As he put it: "The primary barriers to AI implementation are not the technology itself, but the data."

## The mess has three layers

He sorts the usual mess into business, technology and organization. On the business side: no data dictionary or business glossary, no single point of contact for data requests, immature governance. On the technology side: fragmented architecture, the same data repeated across different data marts, and persistent quality problems. On the organization side: missing roles such as a chief data officer, and unclear responsibilities where roles do exist.

None of this is exotic, which is the point. Most teams can tick at least two of these boxes before lunch.

## A common data mart layer is design, not magic

The centrepiece is the common data mart (CDM) layer. He shows a data warehouse bus matrix, where business functions such as cross-selling or loan and credit risk analysis intersect with shared dimensions: date, customer, account, product hierarchy. Marketing, finance and risk marts are all built on those same dimensions, so they agree with each other.

The layer consists of fact tables around common dimensions, calculated dimensional attributes, flat hierarchies of current dimensions and detailed measures built for reuse, in a star schema made for fast BI queries. Each CDM has a business owner, a defined data model and a glossary, and new measures can be added as needs change. Sarikaya is not selling a miracle: "there is no magic involved, just the power of smart design and strategic data management."

## What BI gets from it

His list for BI is practical. Reports on the same topic give the same numbers. Self-service becomes possible for people who are not technical. Because the structure is dimensional, queries are simpler and reports run faster. With governance on top, the numbers stay accurate across the organization.

## The same layer works as a feature store

The AI half is the more interesting one. A feature store manages and serves model features consistently across the AI life cycle, and Sarikaya says the CDM layer can play that role: its measures and attributes become the input variables for models, so existing data is reused without heavy re-engineering.

He ties this to scale. When many teams and models each build their own features, things get tangled. One central place reduces duplicated work and errors, lets data scientists spend time on modelling instead of rebuilding the same inputs, and makes it simpler to track feature use and enforce governance and compliance.

## Who should watch

- Data and analytics leads whose AI pilots stall on data access, not on modelling.
- BI teams tired of two dashboards disagreeing about the same metric.
- Platform engineers deciding whether a feature store means new tooling or better use of the warehouse they already have.

Skip it if you want benchmarks or code. The talk stays at the level of architecture and organization, and the numbers it quotes come from the Gartner survey, not from an Akbank rollout.

## Pair it with

For the other end of the AI stack, [Karan Khanna's talk on Gen-AI and Rust](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) covers inference code and data pipelines, and [Raj Kollimarla's talk on deepfakes](https://www.conf42.com/Rustlang_2024_Raj_Kollimarla_generative_secure_creation_ai) covers what happens when generative models produce content nobody can verify.

[Watch Metin Sarikaya's talk](https://www.conf42.com/Rustlang_2024_Metin_Sarikaya_common_business_layer_importance) on the Conf42 site, or on YouTube below.

[Watch the talk on YouTube](https://youtu.be/LF2LZCtV2Rs).

## Watch the talk

[Importance of a Common Data Layer for BI and AI](https://www.conf42.com/Rustlang_2024_Metin_Sarikaya_common_business_layer_importance) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
