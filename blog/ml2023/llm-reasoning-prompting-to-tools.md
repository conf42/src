# LLMs reason better when you stop asking them to do arithmetic

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/llm-reasoning-prompting-to-tools

In short: Logesh Kumar Umapathi (Saama Technologies) at Conf42 Machine Learning 2023 on eliciting LLM reasoning with prompting, fine-tuning, iteration and tools

A 175-billion-parameter model can still fumble taking the last letter of three words. At Conf42 Machine Learning 2023, Logesh Kumar Umapathi, Lead ML Research Engineer at Saama Technologies, toured the research on getting reasoning out of large language models, from chain-of-thought prompting to agents that call tools. The thread running through it: play to the model's strengths and hand its weaknesses to something else.

It is a literature review of roughly a dozen papers, delivered as a guided reading list. Umapathi works on biomedical NLP and code generation and maintains mutate, an open source package for synthesizing data with LLMs.

## Why does reasoning need eliciting at all?

He opens with a small ChatGPT experiment: asked to concatenate the last letters of a short list of words in one go, the model got the letters wrong. Broken into three questions (what are the words, what are their last letters, now join them), it got every step right. His explanation is that these models are trained for completion, not reasoning: "It still has the tendency to do text completion."

Reasoning in the literature is measured in three buckets: mathematical (GSM8K, SVAMP, AQuA, MAWPS), commonsense (ARC, CSQA, StrategyQA, with questions like whether Aristotle would have used a keyboard) and symbolic (last-letter concatenation and coin flips from Wei et al.). In the GPT-4 technical report he cites, the state of the art on GSM8K and ARC sat at 96% and 92%.

## Prompting the model to show its work

Chain-of-thought prompting (Wei et al., 2022) gives few-shot examples that spell out intermediate steps, and the model imitates them. Self-consistency (Wang et al., 2022) samples several reasoning paths instead of one greedy answer and takes the majority vote.

The paper that gives this post its title is PAL, program-aided language models (Gao et al., 2023). Chain of thought still leaves the arithmetic to the LLM, and as Logesh Kumar Umapathi said at Conf42 Machine Learning 2023, "So we all know that llms lack even simple arithmetic abilities." PAL has the model write the solution as a Python program and lets the interpreter compute the answer, which beat chain of thought across the math benchmarks. Plan-and-Solve prompting (Wang et al., 2023) fixes zero-shot chain of thought by asking the model to first devise a plan, then carry it out step by step.

## Teaching smaller models to reason

The fine-tuning section covers models that learn from their own correct answers. Ni et al. (2023) fine-tune GPT-Neo 2.7B on self-sampled solutions that match the gold answer, plus partially correct ones whose intermediate steps match. STaR (Zelikman et al., 2022) bootstraps rationales and, when the answer is wrong, hints the correct answer so the model writes a rationale for it; GPT-J's few-shot-then-fine-tuned score went from 5.8 to 10.7. Fu et al. (2023) distil chain-of-thought steps from GPT-3 into T5 and Flan-T5 models, and Distilling Step-by-Step (Hsieh et al.) trains small models on labels and rationales as separate tasks, letting them beat few-shot results from a 540-billion-parameter model.

## Solving it in rounds, then with tools

Least-to-most prompting (Zhou et al., 2022) first asks for sub-questions, then answers them in sequence. Plan, Eliminate, and Track (Wu et al., 2023) splits an embodied agent into planner, eliminator, actor and tracker modules, which he compares to Auto-GPT and BabyAGI. Describe, Explain, Plan and Select (Wang et al., 2023) plays Minecraft with an explainer that diagnoses failed plans before replanning.

Tool use closes the talk. ReAct (Yao et al., 2023) interleaves thoughts, actions such as a Wikipedia search and observations until the model emits finish. Chameleon (Lu et al., 2023) has the LLM compose a sequence of tools, such as a text detector, knowledge retrieval, a table verbalizer, a Python program and a verifier, for science and tabular math questions.

## Who should watch

Engineers building on LLMs who want the research lineage behind today's agent frameworks in one sitting. It is from April 2023, so it predates much of what came next, but the papers it covers are still the foundation. Bring a notebook for the citations.

## Related Conf42 talks

- Ricardo Covo on [getting more out of LLMs](https://www.conf42.com/Machine_Learning_2024_Ricardo_Covo_unlocking_llm_potential).
- Aditi Godbole on [prompt engineering challenges and best practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices).
- Jonathan Harel on [the rise of AI agents](https://www.conf42.com/Machine_Learning_2024_Jonathan_Harel_rise_ai_agents).

[Watch Logesh Kumar Umapathi's talk](https://www.conf42.com/Machine_Learning_2023_Logesh_Kumar_Umapathi_reasoning_planning_abilities_language_models)

[Watch the talk on YouTube](https://youtu.be/1K6M7o7FTy4).

## Watch the talk

[Unlocking reasoning and planning abilities in Large language models](https://www.conf42.com/Machine_Learning_2023_Logesh_Kumar_Umapathi_reasoning_planning_abilities_language_models) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
