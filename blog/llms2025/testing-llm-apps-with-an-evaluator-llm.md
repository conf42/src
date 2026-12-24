# Test your LLM app with rules first, then with a second LLM

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/testing-llm-apps-with-an-evaluator-llm

In short: Robin Gupta of TestZeus at Conf42 LLMs 2025 builds a RAG quiz app and tests it with keyword checks, a format judge and a context-adherence evaluator.

Robin Gupta, co-founder and CEO of TestZeus, built a small RAG app live at Conf42 Large Language Models 2025 and then broke it the easy way: he asked his quiz generator to write a poem about conferences, and it cheerfully did. The rest of the talk is about catching that kind of failure automatically, first with plain Python rules and then with a second LLM whose only job is to judge the first one.

It is a hands-on notebook session using LangChain and GPT-4o at temperature zero, so you can follow along line by line.

## Why traditional assertions run out

Gupta starts with a comparison table. Traditional software follows predefined rules and gives one output for one input; tests are right or wrong. LLM-based apps behave probabilistically and can give different outputs for the same question, so they need evaluating on accuracy, quality, bias, consistency and toxicity. He lists what to check (context adherence, context relevance, correctness, bias, toxicity) and borrows when from regular CI: after every change or data update, before deployment in SIT or UAT, and as smoke tests after release.

## Ring one: dumb rules catch a lot

The app under test generates quizzes from a small quiz bank covering topics such as Leonardo da Vinci, Paris, telescopes, The Starry Night and physics. The first evals are deliberately boring. Does a science quiz contain the expected words? Does a request for an off-topic quiz (bread making, in the demo) produce the refusal the system prompt asks for? No AI involved, as Gupta stresses, just string checks wrapped in functions.

Those checks pass for the happy path and catch a missing refusal. They don't catch the poem, because nothing in a keyword list says "this isn't a quiz".

## Ring two: an LLM checks the format

So he adds an evaluator chain with its own system prompt: read the response and output Y if it looks like a quiz, N if it doesn't. He hardens the app's prompt too (only use facts from the quiz bank, match categories explicitly, say you don't know otherwise) and feeds the evaluator a known bad response to make sure it fails. The pieces end up as pytest-style tests, which is the moment this stops being a demo and starts looking like something you could put in a pipeline.

## Ring three: the judge has to explain itself

The last evaluator checks context adherence. It receives the same quiz bank as the app and must flag any quiz that contains facts not in the bank. Gupta then extends the prompt so the evaluator returns a decision plus a brief explanation referencing the facts it used, and runs it over a small dataset with Pandas to display the results. Science and geography pass with reasons; bread making fails with an explanation that the bank covers none of it.

One practical observation from his experiments: instructions written in bold in the system prompt were followed more strictly by the model.

## Who tests the testers

He closes with a CI/CT pipeline: per-commit evals on feature branches, pre-release format checks, post-release smoke runs with the evaluator, reading the explanations and not just pass/fail. When an audience member once asked who checks both AI systems, his answer was humans, today and forever. He also points to Infosys's responsible AI toolkit for red teaming and to TestZeus's open source testing agent on GitHub.

## Who should watch

QA engineers and developers shipping their first RAG or chatbot feature who need a starting test strategy. The layered approach (cheap rules, then an LLM judge with explanations) scales up to customer support bots, which Gupta mentions as the obvious next use.

## Related Conf42 talks

- [Automated Evaluation for your RAG Chatbot or Other Generative Tool](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot) by Abigail Haddad at Conf42 Large Language Models 2024.
- [Who Judges the AI Agent? LLM-as-Judge for Testing Non-Deterministic Code Generation](https://www.conf42.com/AI_Agents_2026_Liran_Yushinsky_testing_judge_codegen) by Liran Yushinsky at Conf42 AI Agents 2026.
- [From Benchmarks to Business Impact: Evaluating Generative AI in Production](https://www.conf42.com/Observability_2026_Srikanth_Devarakonda_llms_evals_benchmarks) by Srikanth Devarakonda at Conf42 Observability 2026.

[Watch Robin Gupta's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Robin_Gupta_test_systems_process).

[Watch the talk on YouTube](https://youtu.be/Tc8D5o1Ht-M).

## Watch the talk

[AI vs. AI: How to Test AI Systems Using AI](https://www.conf42.com/Large_Language_Models_LLMs_2025_Robin_Gupta_test_systems_process) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
