# Catch the duplicate API at commit time, not three years later

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/llm-similarity-check-stops-duplicate-apis

In short: Anirudha Karandikar (Fortune 500 Company) at Conf42 Incident Management 2024 on taming API sprawl with a central contract repo, CI gates and an LLM

Every large company has at least four address-management APIs, and nobody remembers who owns three of them. At Conf42 Incident Management 2024, Anirudha Karandikar, Principal Engineer at a Fortune 500 company who works across the whole API lifecycle, laid out a blueprint for fixing that: put every API contract in one repository, enforce standards in CI, and then let an LLM do the boring parts - spotting near-duplicates, answering which API returns user details, and writing the documentation nobody keeps up to date.

It is an architecture proposal, not a product demo, and the interesting bits are in how the pieces line up.

## How did we end up with tens of thousands of APIs?

He starts with a quick history: Netflix and Amazon pioneered microservices around 2011-2013, the term went mainstream in 2014-2015, and Docker plus Kubernetes did the rest. Distributed development gave teams autonomy, and autonomy gave everyone their own repos, standards and release timelines. The bill came due as enterprises scaled, and he names four line items: duplication (every team solved location, address or user management on its own), weaker security control (non-standard APIs open different attack vectors, and more APIs mean a bigger attack surface), operational inefficiency, and documentation that drifts away from the real API.

## Centralise the contracts, not the code

The key move is narrower than it sounds. Teams keep their implementations in their own repositories; only the API definitions move into a central monorepo that becomes the single source of truth. On top of that sit business rules and standards: naming conventions for base paths and paths, OpenAPI as the spec, and custom tags for domains such as payments or supply chain.

Then come starter kits. Code generators can already turn a contract into a skeleton, and he wants teams to go one level down and bake the cross-cutting concerns in: logging format, observability, authn and authz, error handling, even the container images. Change the logging standard once and everyone using the kit inherits it. The developer, in his words, only has to care about the functional code.

## A similarity check as a quality gate

The governance model is a CI/CD pipeline on the contract repo. A new or changed contract runs through compliance policies, a linter that can produce a score, and a quality gate with a threshold; below it, the build fails and the developer gets feedback. The last gate is the one that targets sprawl directly: an LLM similarity check against existing APIs, comparing request and response shapes, descriptions or the downstream domains being called.

The goal is to "check whether you really need a net new API or what are what you are trying to achieve can be achieved by extending any of the existing APIs", Anirudha Karandikar said at Conf42 Incident Management 2024. Cheaper to have that argument with a pipeline at review time than with an incident at 2am.

## The discovery tool is a RAG system over your Swagger files

His API discovery tool has four building blocks: an LLM (ChatGPT, Claude, Llama or similar), a vector database such as Pinecone or FAISS, an OpenAPI/Swagger parser, and a web interface. The contracts are flattened into structured JSON (endpoints, methods, parameters, responses, descriptions), embedded, and mapped to natural-language intents, so "how do I get user details?" lands on the right endpoint. Responses quote the relevant part of the original Swagger definition, which he calls contextual augmentation, and he is upfront that the first answer usually needs a few rounds of follow-up prompts.

## Documentation that follows the contract

The same setup writes docs. Define a structure (overview, endpoints, inputs and outputs, examples, error handling), template the prompt so only endpoint details change, and run it either in bulk for a backlog of a thousand undocumented APIs or on every contract check-in. The pipeline styles the LLM output as Markdown or HTML and opens a merge request against the developer portal, where a human reviews and adds context. The review step matters: the generated text is a draft, not gospel.

## What about the sprawl you already have?

For companies already sitting on thousands of APIs he suggests four steps: move definitions to the central repo gradually rather than in a big bang, feed live gateway usage data to the LLM to find unused versions and decommission them, run the similarity check across the whole estate to form cohorts for consolidation, and tag APIs (public versus internal, deployment platform) so a query like "all public-facing APIs" returns a list in seconds when a new security policy lands.

One note on scope: the abstract quotes percentage improvements for duplication, quality and productivity, but the talk itself doesn't present measured results. Watch it for the design.

## Who should watch

Platform and API teams who own a developer portal, architects arguing for a contract-first monorepo, and anyone who has been asked to find out how many APIs the company actually has. Expect diagrams and pipelines, not code.

## Related Conf42 talks

- Pubudu Gunatilaka on [API governance and API management on Kubernetes](https://www.conf42.com/Kube_Native_2024_Pubudu_Gunatilaka_api_governance_kubernetes_api_management) at Conf42 Kube Native 2024.
- Rick Spurgeon on [APIOps and AI for rapid API delivery](https://www.conf42.com/Platform_Engineering_2023_Rick_Spurgeon_apiops_amplified_ai_rapid_api_delivery) at Conf42 Platform Engineering 2023.
- Pavan Vovveti on [API security in the enterprise](https://www.conf42.com/Incident_Management_2024_Pavan_Vovveti_32_api_security_enterprise) at the same event.

[Watch Anirudha Karandikar's talk](https://www.conf42.com/Incident_Management_2024_Anirudha_Karandikar_5_generative_api_microservices)

[Watch the talk on YouTube](https://youtu.be/Xrcq386sMD8).

## Watch the talk

[Leveraging Generative AI for Effective API Sprawl Management in Enterprise Microservices Architectures](https://www.conf42.com/Incident_Management_2024_Anirudha_Karandikar_5_generative_api_microservices) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
