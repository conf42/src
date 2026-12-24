# Summarising a four-person email thread is an architecture problem

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/message-summarization-architecture-ebay

In short: eBay engineer Swapnil Hemant Thorat breaks down AI message summarisation at Conf42 Machine Learning 2025, from text pipelines to hallucination checks and context.

You email support about a refund, get passed to a supervisor, then to another department, and end up explaining everything again. At Conf42 Machine Learning 2025, Swapnil Hemant Thorat, Member of Technical Staff 2 at eBay, uses that familiar mess to show why AI summarisation of business conversations gets harder with every person who joins a thread, and how to design a system that keeps the context intact.

It's an architecture talk aimed at engineers building summarisation for customer service and internal communication, rather than a model benchmark.

## Why summarisation matters to the business

Thorat splits business communication into external conversations (customers with sales, marketing and support over chat, email or a shopping assistant) and internal ones between colleagues. A customer service agent, he says, spends about five and a half hours of an eight-hour day on active communication. Instant messaging through Messenger, WhatsApp and iMessage only adds more text. A good summary saves agent time, and it saves the customer from repeating themselves at every handoff. His abstract cites a 23.7% reduction in time spent on routine communication for businesses using AI summarisation.

## Three layers, bottom up

His architecture is a stack, and the top depends on the bottom.

**Text processing.** Normalisation lowercases, strips punctuation, expands abbreviations and turns numbers, currencies and dates into words, all to reduce ambiguity. Tokenisation splits text into characters, words or sentences depending on the use case.

**Semantic analysis.** Works out the grammatical structure and the relationships between terms: who the actors in a conversation are and how they relate.

**Summary generation.** Only as good as the two layers beneath it.

For scale he adds message queues and a divide-and-conquer approach: break a large job into threads that run in parallel, with a governing thread that stitches the results together.

## Hallucinations, metrics and bias

The second half covers what breaks. Hallucination is fine when you ask a model for a poem, and costly when it invents a fact in a customer's refund history, so detection belongs in the architecture. Quality needs structured evaluation of both accuracy and usability, automated regression tests so a prompt tweak doesn't break existing behaviour, and humans reviewing outputs. He also notes that research shows the link between compute spent and summary quality isn't linear: horizontal scaling won't fix a quality problem.

On bias he argues for neutral training data, thorough cleaning and preprocessing to neutralise skew.

## Context needs checkpoints

The sharpest idea is logical checkpoints: metadata added during processing, based on timestamps and actors, that tells the summariser what situation it is in. His example is a flight booking. An email before departure is about an upcoming trip. A follow-up the day after is probably about a missed flight, a cancellation or lost baggage. Same thread, different context, and the timestamp is what tells them apart.

He shows accuracy dipping as complexity grows: single-topic threads summarise well, multi-actor threads less so, cross-department threads less again, while short time-critical messages come out well because there's less text and tighter context.

## Shipping it

The operational checklist: CI/CD, checkpointing, automated regressions, bias and hallucination detection built into the data pipeline, a hybrid of caching and long-term storage tuned per use case, and AI governance for security as use cases multiply.

## Who should watch

Engineers building summarisation or agent-assist features for support teams, and anyone who needs to explain to a product manager why the multi-threaded case is the hard one.

## Related Conf42 talks

- Liliya Imasheva and Michael Banf of Perelyn on [validating summary evaluation in high-stakes settings](https://www.conf42.com/Large_Language_Models_LLMs_2026_Liliya_Imasheva_Michael_Banf_validation_summaries_evaluation).
- Hilik Paz of Arato.ai on [how to evaluate your evals](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals).
- Naga Praneeth Yerram of Informatica on [AI for unified communications and Python automation](https://www.conf42.com/Python_2025_Naga_Praneeth_Yerram_Vaishnav_Yerram_communications_ai_automation).

[Watch Swapnil Hemant Thorat's talk](https://www.conf42.com/Machine_Learning_2025_Swapnil_Hemant_Thorat_message_summarization)

[Watch the talk on YouTube](https://youtu.be/NnDd3GAdnoU).

## Watch the talk

[Architectural Challenges & Solutions for AI-Based Message Summarization in Enterprises](https://www.conf42.com/Machine_Learning_2025_Swapnil_Hemant_Thorat_message_summarization) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
