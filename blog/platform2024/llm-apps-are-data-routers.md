# Secure LLM apps like data routers, with the pipelines you already own

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/llm-apps-are-data-routers

In short: Omer Farooq (Auxin) at Conf42 Platform Engineering 2024 on securing LLM apps by reusing DevSecOps pipelines and treating prompt logs as privileged

The fastest way to make a GenAI feature expensive is to build a brand-new security programme for it. At Conf42 Platform Engineering 2024, Omer Farooq, founder and security engineer at Auxin Security, argues the opposite: an LLM application is a cloud-native app that happens to route a lot of data, so secure it with the SAST, DAST, SCA and threat-detection tooling you already run, plus a few LLM-specific additions.

His formula is on the label: LLM SecOps is LLM applications plus LLMOps plus LLM security. The goal is to add GenAI to existing products without raising operating costs or re-engineering delivery, integration and security.

## What does an LLM application actually look like?

Farooq walks through a common reference architecture rather than a product. A query becomes an embedding, the embedding is looked up in a vector database, the retrieved data is injected into a prompt, the prompt is optimised and sent to a model API (sometimes via a cache), and the response passes a content filter before it goes back to a user or a machine.

His framing is that these apps are data routers. They pull from near-real-time systems, IoT and OT equipment, search engines and catalogues, and that is exactly what makes them both useful and risky. Every integration needs a secure network path, delegated access, and a check that the user asking the question is entitled to the data the semantic search is about to fetch.

## One secured backend, many front ends

The architectural advice that carries the most weight is decoupling. Keep the UI or machine interface separate from the LLM backend, and build one multi-tenant backend with detailed rights management for data and assets. Bots, translation services, summarisation and middleware can all sit in front of it.

The security payoff is that front ends get secured with the non-LLM models you already use, while the new LLM-specific controls are built once, in the backend. Front ends can even be low-code; the slides name Streamlit and Gradio, alongside data-router frameworks such as LangChain, Semantic Kernel and LlamaIndex.

He also flags model choice as a security decision: an open-source model pulled from the public internet comes with different consequences than a managed, curated one.

## What changes in the pipeline?

Less than you might fear. The backend is still cloud native, so secrets, tokens and service accounts should be injected and rotated the way they are today. The differences Farooq calls out:

- **Model APIs are metered services.** Use delegated access and the end user's identity where possible, rather than one shared credential at department level, and keep token and metered usage tracking outside the service.
- **New detections in your existing SecOps tools.** A user repeatedly attempting prompt injection is a threat scenario you need to write, and threat-intelligence feeds should cover LLM application types.
- **The vector database is a database.** Protect it as you would a relational or NoSQL store, even though its purpose differs.

## Why your prompt logs are the crown jewels

The point most teams miss is about logging. Users type personal details, PII and company-sensitive material into prompts, so the logged questions and answers need encryption at rest, in transit and in use, with column-level or double encryption on the prompt and response columns and tight access to audit trails. "This can be considered equally privileged as two people's conversation," Farooq said at Conf42 Platform Engineering 2024.

He maps the main threats to existing controls: content filtering for ethical concerns, data rights management and column encryption for data leakage, SecOps and threat intelligence for adversarial attacks (including attacks that try to induce hallucination), and input validation, throttling and content filtering for prompt injection and model poisoning.

## The tactical checklist

The closing list is practical: run LLM code, including config-heavy serverless functions, through the same secure coding practices and SAST/SCA scans as everything else, focusing on the chains; filter content in both directions; make sure data ingested into the model is classified, labelled and tagged; test rights management with DAST; and log end to end, correlating AI service logs with compute, storage and network logs, so you can trace abuse, illegal data use, hallucinations or injection after the fact.

## Who should watch

Security and platform engineers who have been told to "add AI" to an existing product and want a mental model that fits their current pipelines. It is a strategic overview with architecture talk, not a demo, and there is no tool-by-tool walkthrough of the scanners.

## Related Conf42 talks

- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 Large Language Models 2024.
- Akshay Sekar Chandrasekaran on [cybersecurity governance with GenAI](https://www.conf42.com/Platform_Engineering_2024_Akshay_Sekar_Chandrasekaran_cybersecurity_governance_genai), the same event.
- Samuel Baruffi on [a secure, scalable GenAI solution with AWS Serverless and Amazon Bedrock](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock).

[Watch Omer Farooq's talk](https://www.conf42.com/Platform_Engineering_2024_Omer_Farooq_llm_secops)

[Watch the talk on YouTube](https://youtu.be/UYXCPvNbVhw).

## Watch the talk

[LLM SecOps](https://www.conf42.com/Platform_Engineering_2024_Omer_Farooq_llm_secops) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
