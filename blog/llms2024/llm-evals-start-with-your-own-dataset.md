# Leaderboards pick the trendy model, your own eval set picks yours

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/llm-evals-start-with-your-own-dataset

In short: Ashwin Phadke (Servient) at Conf42 LLMs 2024 on evaluating LLMs with human and automatic evaluators, public benchmarks and golden datasets you own.

A model that tops a public leaderboard can still be the wrong model for your product. At Conf42 LLMs 2024, Ashwin Phadke, Senior Machine Learning Engineer at Servient, makes the case that evaluation starts with a test set you own, and gives a tour of the evaluators, datasets, metrics and frameworks that help you build one.

He presents it as an introduction, and that is a fair label: a structured map of LLM evaluation rather than a code walkthrough.

## Why measure at all?

His slogan is that you need to measure a model to manage it, to understand it and to improve it. Whether you call a hosted API or serve your own weights with vLLM or llama.cpp, evaluation tells you where the model falls short, and so whether to fix the training data, fine-tune (LoRA adapters, for example) or try another model.

## What makes a good evaluation framework?

He borrows three criteria from Josh Tobin: task-specific scores that measure the outcome you care about, a proven list of metrics, and a framework that is extensible, fast and easy to maintain. On the first he is direct: "a one size fits all approach usually doesn't work."

The third criterion is where tools break. His example is the LM Evaluation Harness, which he likes a lot: it runs almost any model on public datasets with little overhead, but bending it to a custom task, a custom tokenizer or an unusual way of loading weights is hard. For his own use cases, plain Hugging Face functions to load data and compute scores often turned out simpler.

## Humans or machines?

Human evaluators give nuanced feedback on creativity, coherence and relevance. They are also subjective, and their judgement varies by geography: an answer that reads clearly to a native English speaker can confuse someone who is not one. Collecting their feedback is slow and expensive, and often happens by shipping a beta and letting users complain.

Automatic evaluators are fast, cheap and consistent, matching output against known references with ROUGE or n-gram overlap, but they miss context and nuance. His recommendation is a mix: humans for judgement, automatic checks for consistency at scale.

## Public benchmarks or golden datasets?

Public benchmarks such as HELM, BIG-bench and SQuAD tell you about a model's general direction. They are mostly task-independent, and a model that does well on them still may not fit your use case. A golden dataset is one you control, with expected answers you trust, and it is the one that tells you whether a model works for your product. He calls these instrumental for RAG workflows, scored with semantic similarity, perplexity or ROUGE.

His example of an unscoped model is the Chevrolet chatbot that someone talked into offering a brand-new Tahoe for $1. Know what your app must answer (questions, summaries, citations, a document library or vector database behind it), then scope it with fine-tuning, topic modelling and guardrails on inputs and outputs.

## Which metrics, which tools?

The metrics list: accuracy, F1 and ROUGE for reference matching, perplexity as an intrinsic confidence signal (lower means fewer surprises), BLEU as useful to some extent, QAEval from Daniel Deutsch for summary content quality, and Ragas for RAG pipelines with faithfulness and relevancy. LLM-as-judge, as in Chatbot Arena, can give a useful comparison, though he does not put much weight on the judgements because most models were trained on similar data.

The framework list: Ragas, HELM, LM Evaluation Harness, LangSmith (with or without Weights & Biases), OpenAI Evals, DeepEval and Hugging Face Evaluate.

## Closing the gap

The payoff is a history of metrics you can show to management and to the scientists you work with, so you know whether you are falling behind because a new model launched or because your fine-tuning data is weak. In his words, the goal is that "instead of chasing the next cool model or the next best model", you make an informed decision.

## Who should watch

Engineers about to choose or replace a model for a RAG app, and teams who have shipped a chatbot without a test set. Practitioners who already run eval pipelines will find it familiar.

## Related Conf42 talks

- Abigail Haddad on [automated evaluation for your RAG chatbot](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot), also at Conf42 LLMs 2024.
- Alok Ranjan and Saurabh Suman on [going beyond BLEU and ROUGE](https://www.conf42.com/Machine_Learning_2025_Alok_Ranjan_Saurabh_Suman_modern_approaches_bleu).
- Hilik Paz on [how to evaluate your evals](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals).

[Watch Ashwin Phadke's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ashwin_Phadke_llm_work_everyone)

[Watch the talk on YouTube](https://youtu.be/anmXNMEaNhg).

## Watch the talk

[You get an LLM, you get an LLM, everyone gets an LLM, but does it work?](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ashwin_Phadke_llm_work_everyone) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
