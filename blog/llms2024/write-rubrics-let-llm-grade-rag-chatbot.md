# Your RAG chatbot is software, so give it unit tests graded by an LLM

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/write-rubrics-let-llm-grade-rag-chatbot

In short: Abigail Haddad (Capital Technology Group) at Conf42 LLMs 2024 on testing RAG chatbots, from string matching and embeddings to LLM-graded rubrics.

Most RAG chatbots get evaluated by someone asking a few questions and squinting at the answers. At Conf42 LLMs 2024, Abigail Haddad, Lead Data Scientist at Capital Technology Group, makes the case for treating them like any other software: write automated tests, and when the output is a paragraph of text, let an LLM grade it against a rubric you wrote.

## How bad was the weekend demo?

She opens with her own failures. The first was a weekend RAG demo built with LangChain and Gradio, about 80% of it borrowed from someone else's Colab notebook, meant to answer questions about Shiny for Python, a library too new to be in GPT-4's training data. It made things up and got things wrong. She knew it was not usable, but she could not say how unusable, because she had no evaluation strategy.

The second, a chatbot over the California traffic code with a Streamlit front end, worked better. But when the team had to choose which open source model to run underneath, the method was still running a list of questions through several models and reading the answers by hand.

## Why automate it?

The usual reasons apply: you will break things, and you want to find out on a branch before the merge. LLM tools add another: you keep making choices (the model, the system prompt, response length, temperature), and every change needs quick feedback on whether things got better or worse.

Her scoping point is useful. The tests are not meant to cover everything a user might ask. If you could write every question and its expected answer, "you wouldn't need a generative tool, you would need a frequently asked questions page" plus a search box. The goal is to pick representative question types and test those.

## Three ways to check a paragraph

**String matching**: exact matches, substrings, regex, edit distance, keyword lists. Her example is a unit test that calls the tool's API and checks the response contains something shaped like an email address. Fine for very short factual answers; otherwise, don't ship it.

**Semantic similarity**: embed the response and the target answer (she mentions projecting text into around 760 dimensions) and compare the distance against a threshold. It handles synonyms and context, but nuance slips through, especially as answers get longer. An important detail can be missing while the vectors still look close.

**LLM-led evals**: write what you are looking for and let an LLM do the grading. The judge does not have to be the model behind your product; you might run a small open model in production to save money and still use GPT-4 for tests, since each run costs pennies or less. Her examples include a closeness score from one to ten between actual and target text, and a pass/fail rubric for a set of instructions that must contain all seven steps. She uses Marvin, a Python library that turns a rubric into a full prompt and gets structured output back from OpenAI models. Rubrics can also return scores with a pass threshold, say four to seven steps out of seven.

The strongest example is the wolf, goat and cabbage river-crossing puzzle, which trips up some models once you rename the objects. One rubric accepts both the five-step and the seven-step solution (the longer one adds two trips with nothing on board), and the LLM grades both correctly. String matching or embeddings cannot do that.

## Tests that need no rubric

Rubric tests need a written answer for each question. For new questions on the fly, she points to two reference-free checks she got from Athina AI: was the answer contained in the retrieved context, and does the response fully answer the question? Neither proves accuracy, which has to be defined per question, but both run on any question, on your logs, or in real time as a step before the user sees a response that failed.

"Write some tests and treat your LLM like real software, because it is real software," Abigail Haddad said at Conf42 LLMs 2024. She adds that this complements user testing rather than replacing it, and that she is not affiliated with either tool she recommends.

## Who should watch

Anyone with a RAG chatbot heading to a client demo, and data scientists who want a test harness before choosing between models. It is a short, practical talk with code-level examples.

## Related Conf42 talks

- Ashwin Phadke on [whether your LLM actually works](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ashwin_Phadke_llm_work_everyone), also at Conf42 LLMs 2024.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations).
- Robin Gupta on [testing AI systems using AI](https://www.conf42.com/Large_Language_Models_LLMs_2025_Robin_Gupta_test_systems_process).

[Watch Abigail Haddad's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot)

[Watch the talk on YouTube](https://youtu.be/OikG1kjbvP0).

## Watch the talk

[Automated Evaluation for your RAG Chatbot or Other Generative Tool](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
