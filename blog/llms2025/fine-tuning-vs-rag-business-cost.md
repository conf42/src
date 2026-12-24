# Fine-tune for stable knowledge, retrieve for knowledge that moves

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/fine-tuning-vs-rag-business-cost

In short: Muddassar Sharif, CTO of Virtuans.ai, at Conf42 LLMs 2025 weighs prompting, RAG, fine-tuning and training from scratch on cost, data and accuracy.

Every LLM project hits the same fork: put your private data into the model's weights, or fetch it at query time. At Conf42 Large Language Models 2025, Muddassar Sharif, co-founder and CTO of Virtuans.ai, gave a business-first answer: fine-tune when the knowledge is stable, voluminous and needs to be precise; use retrieval when it changes often or needs citations; and expect plenty of real systems to need both.

## Two questions before any technique

Sharif starts where stakeholders should. Can an off-the-shelf model from OpenAI or Anthropic do the job? Those are fast, affordable and need no tuning. If not, does the use case need private data the public models have never seen? Only then do you choose how to bring that data in.

## Four ways to add knowledge

He lays out a ladder by data size and need:

- **Prompt engineering.** A small, fixed amount of context goes into the system prompt. Done.
- **RAG.** Data that changes a lot is retrieved at query time and added to the context. His example is a trading agent reacting to news: fine-tuning on yesterday's headlines makes no sense when you need the latest ones in seconds.
- **Fine-tuning.** A decent amount of domain data, adapted into the model so it answers better in that niche, say health tech.
- **Training from scratch, or full retraining.** Terabytes of data, results that partial tuning can't reach, or a need to keep the model fully private.

He also explains why tuning changes behaviour: the latest training takes precedence, so a model tuned hard on medical data learns that domain and partly unlearns other things. That's a useful warning for anyone who expects tuning to be purely additive.

His preferred route is parameter-efficient fine-tuning, which he describes as updating a few layers toward the end of the model while the rest keeps its general language skills. It's cheaper, faster and needs far less hardware than updating every weight.

## The bill nobody puts on the slide

The compute is often the smallest cost. Hosted fine-tuning from providers like OpenAI needs no infrastructure, though tuned models cost more per token. The big costs are data collection and preparation, which take people and engineering time; retuning on a schedule as data changes every few months; the delay before anything ships; and maintaining a custom model. A fine-tuned model is a pet, not cattle.

On the benefit side, Sharif cited figures as his own estimates: roughly 15 to 30% better accuracy in a specialised domain, around 50 to 60% fewer hallucinations, and an overall cost premium of about 15 to 20% for a tuned model. His ROI rule is simple: if the gain beats the premium, tune. He adds a strategic argument too: a model tuned on proprietary data is IP, an asset you could license, and with an open-source base your sensitive data stays inside your systems, which matters in healthcare and government.

## How the two compare

His side-by-side: fine-tuning has a high upfront cost and periodic retraining; RAG is cheaper to start, stays current, can cite sources, but adds tokens and latency on every call and needs a vector database. Choose fine-tuning for stable knowledge, high query volume, large domain knowledge and fast, precise answers. Choose RAG for fast-changing data, citations, small datasets or no upfront budget.

The closing example shows the hybrid: tune a support model on past resolved tickets to learn how to resolve issues, and retrieve the live refund policy and stock data at query time.

## Who should watch

Engineering leads and founders who have to justify an approach to someone holding a budget. It's conceptual rather than hands-on, and the numbers are rules of thumb, but the decision framework is clear.

## Related Conf42 talks

- [Measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) by Ofer Mendelevitch (Vectara) at Conf42 LLMs 2024.
- [RAG for Data Engineers: What It Is, Where It Fits, and Why Your Metadata Is the Missing Piece](https://www.conf42.com/Large_Language_Models_LLMs_2026_Varun_Joshi_rag_metadata) by Varun Joshi (AWS) at Conf42 LLMs 2026.

[Watch Muddassar Sharif's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Muddassar_Sharif_fine_tuning_business)

[Watch the talk on YouTube](https://youtu.be/X5o7d-Y-970).

## Watch the talk

[Fine-tuning LLMs: A Cost-Benefit Analysis for Businesses](https://www.conf42.com/Large_Language_Models_LLMs_2025_Muddassar_Sharif_fine_tuning_business) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
