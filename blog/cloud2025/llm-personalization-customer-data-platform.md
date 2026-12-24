# Your customer data platform is your LLM's long-term memory

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/llm-personalization-customer-data-platform

In short: Ankit Awasthi of Twilio at Conf42 Cloud Native 2025 on personalising LLM apps by retrieving the right slice of a customer data platform profile at runtime.

A support bot that knows the return policy but not that you ordered the shoes yesterday is still a bad support bot. At Conf42 Cloud Native 2025, [Ankit Awasthi](https://www.conf42.com/Cloud_Native_2025_Ankit_Awasthi_llm_data_performance), Director of Engineering at Twilio, where he leads predictive and generative AI products, argued that personalised LLM apps are a data infrastructure problem first, and that a customer data platform (CDP) is the right place to get that data.

It's a concise, architecture-level talk, about twelve minutes, with no code but one genuinely useful design comparison.

## RAG fixes staleness, not personalisation

Awasthi starts with what LLMs are good at (natural conversation, summarisation, code snippets, copywriting, increasingly reasoning) and what they aren't: they're trained on static data, they hallucinate, and without context they can't personalise. Retrieval-augmented generation is the standard answer, pulling current, domain-specific or proprietary knowledge into the prompt.

His point is that RAG over a generic knowledge base still misses the user. His example bot has access to the return policy document and still gives a poor answer, because it knows nothing about the customer asking.

## What a CDP brings

A CDP, traditionally a marketing tool, collects events from sources like your web app, chatbot, point-of-sale systems or warehouse, resolves identities across platforms, and builds a unified profile per customer that it sends on to downstream tools. As a user interacts with more apps, the profile gets richer and the next conversation gets better. He compares it to ChatGPT's memory feature, extended across every touchpoint, from email to the mobile app.

Why not just a key-value store? Three reasons: a CDP breaks down silos when web and mobile teams capture behaviour differently, it does real-time capture and identity resolution, and it applies data governance by sensitivity.

## Three ways to put a profile in a prompt

This is the section to watch. He compares three implementations:

1. **Embed the whole profile** in every prompt. Complete, but prompts get huge, cost and latency climb, and it doesn't scale.
2. **Fetch predetermined traits**, such as location for a restaurant recommendation. Smaller prompts, but you only use what the engineer knew existed. If another team stores each user's favourite cuisine, your feature never sees it.
3. **Retrieve dynamically**: compute semantic similarity between the user's natural-language prompt and the data elements on the profile at runtime, and inject only the relevant ones.

The third option keeps the context small and uses the whole profile without anyone needing prior knowledge of its schema. It's RAG, pointed at the user instead of the documentation.

## The takeaways

Building an LLM app for many use cases means solving data infrastructure, data quality and data governance first. CDPs make a strong personalisation engine, and they work as long-term memory by storing structured traits and events the model can draw on when needed. The abstract mentions an engagement figure; the talk itself sticks to architecture, so don't expect a benchmark.

## Who should watch

Engineers building customer-facing assistants who have RAG working and still get generic answers, and data teams asked to "make the bot personal". If you already do per-user retrieval over a feature store, the comparison of the three approaches is still a handy way to explain the design to others.

## Related Conf42 talks

- [Building Chatbots with Advanced Retrieval-Augmented Generation Techniques](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) by Zain Hasan at Conf42 Large Language Models 2024.
- [Hyper-Personalization: Using AI & Analytics to Fuel Digital Transformation & Growth](https://www.conf42.com/Machine_Learning_2025_Lakshmi_Narayana_Gupta_Koralla_hyper_personalization) by Lakshmi Narayana Gupta Koralla at Conf42 Machine Learning 2025.
- [Measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) by Ofer Mendelevitch at Conf42 Large Language Models 2024.

[Watch Ankit Awasthi's talk](https://www.conf42.com/Cloud_Native_2025_Ankit_Awasthi_llm_data_performance) or the [YouTube recording](https://youtu.be/xoLrWzStlE8).

## Watch the talk

[Beyond Pre-training: Scaling Cloud-Native LLMs with Contextual Data for Real-Time AI](https://www.conf42.com/Cloud_Native_2025_Ankit_Awasthi_llm_data_performance) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
