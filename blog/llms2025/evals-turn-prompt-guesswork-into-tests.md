# Evals turn prompt tweaking into a repeatable experiment

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/evals-turn-prompt-guesswork-into-tests

In short: Hilik Paz of Arato.ai at Conf42 LLMs 2025 builds a support bot eval suite from vector similarity, JSON schema checks and LLM judges, then iterates to green.

A prompt that looks fine in three manual tries is not a tested prompt. At Conf42 Large Language Models 2025, Hilik Paz, co-founder and CEO of Arato.ai, showed how to replace "looks good to me" with a small eval suite: define what good means per business requirement, mix cheap deterministic checks with model-based judges, run the prompt against a dataset, and only ship when the scores say so.

It's a vendor talk in the honest sense: the live demo runs in Arato's platform, which manages prompts, model configs, datasets and evals. The method travels well beyond it.

## Pass/fail stopped being enough

Paz starts with why software testing needs a new chapter. Traditional APIs have well-defined outputs and error formats. LLMs don't. In his words, "We are moving toward a non-deterministic world" where the same input may come back different on the next call. So the test stops being a boolean and becomes a set of measurements you score, with a target you are either hitting or not.

He gives evals three jobs: be measurable (accuracy, relevance, structure), be repeatable across iterations, and be actionable, meaning a failed score should tell you what to fix in the prompt.

## Three families of evals, two ways to run them

The running example is a technical support bot for a fictional product, which in its first version answers a real question with something polite and useless. To pin down "better", Paz sorts evals into three groups:

- **Content**: compare the actual reply to an expected one from the dataset using vector similarity, check that certain words appear, check that sensitive data doesn't.
- **Format**: the calling code expects a specific JSON schema, so validate the reply against it.
- **Qualities**: is the answer grounded in the documents passed as context, and is it polite (one of the bot's stated requirements)?

Then he splits the mechanics. Rule-based evals (text matching, regular expressions) are fast, cheap and rigid. Model-based evals (an LLM as judge, embeddings for similarity) can ask nearly any question but cost more and are themselves non-deterministic, so you have to read their verdicts with some suspicion. His rule of thumb: deterministic where you can, model-based where you must. Grading a nondeterministic system with another nondeterministic system is fine, as long as you remember you did it.

## The dataset is half the eval

Before the demo, Paz spends a moment on test data, and it's the part teams skip. A useful dataset holds realistic user inputs plus the edge cases and odd inputs real users will type. The prompt becomes a template with placeholders, the dataset fills them, and every eval runs over every row.

## Watching the scores move

The live run is the satisfying bit. Version one fails several evals, including the JSON schema, and the UI shows exactly which inputs failed and why. Paz then adds a detailed example of the expected response format and tightens the instructions, reruns, and also swaps in Claude as a second model. Both models now pass all evals, which tells you the prompt change did the work, not the model swap. A side-by-side of the three experiments shows similarity to the expected answers staying high while the pass rate climbs. Only then does the new prompt go to production, where the same question gets a detailed, multi-option answer.

## Who should watch

Engineers who own an LLM feature and still test it by eyeballing a few chats. It's short, concrete and demo-driven; if you already run eval suites in CI, it's a refresher plus a look at one tool's workflow.

## Related Conf42 talks

- [Automated Evaluation for your RAG Chatbot or Other Generative Tool](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot) by Abigail Haddad (Capital Technology Group) at Conf42 LLMs 2024.
- [Testing LLM-Powered Applications](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications) by Tomas Fernandez (Semaphore) at Conf42 Prompt Engineering 2024.
- [Improving Large Language Model Performance: Scalable Evaluation & Advanced QA for Enterprise AI](https://www.conf42.com/Machine_Learning_2025_Gaurav_Bansal_evaluation_enterprise_language) by Gaurav Bansal at Conf42 Machine Learning 2025.

[Watch Hilik Paz's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals)

[Watch the talk on YouTube](https://youtu.be/osQLWrcE1Kw).

## Watch the talk

[How to evaluate your Evals?](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
