# Why LLMs that never write code still train on code

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/code-in-pretraining-helps-non-code-tasks

In short: Antara Raman Sahay of Helmerich and Payne at Conf42 LLMs 2025 walks through Cohere research on how code in pre-training lifts reasoning and knowledge tasks.

General-purpose models that were never meant to write code still eat a lot of it during training. At Conf42 Large Language Models 2025, Antara Raman Sahay, a software engineer at Helmerich and Payne, walked through Cohere research that asks the obvious question, to code or not to code, and found that code in the pre-training mix helps with natural language reasoning and world knowledge too, not just code generation.

This is a paper walkthrough, and a friendly one. Sahay explains the research rather than presenting her own experiments, which makes it a good primer on how training data choices get tested.

## The phases, explained with a childhood

Before the results, Sahay lays out the stages of training: pre-training (learn the structure of language from vast text), fine-tuning (adapt to a task), continual pre-training (add knowledge without losing the old), a cool-down phase (the learning rate drops and high-quality data gets priority) and evaluation. Her analogy maps them to a life: parents and school as pre-training, college as continual pre-training, and a career as cool-down, where you learn more slowly but specialise. It's cute and it sticks.

## Four robots, three exams

The experiments train models with different recipes and test them on natural language reasoning, world knowledge and code generation. Sahay presents them as four robots: one trained on text only, one on an equal mix of code and text, one on the balanced mix and then continually pre-trained on text, and one trained on code first and then on text.

The results she reported: the code-initialised model did best at natural language reasoning, the balanced-then-text model at world knowledge, and the balanced-only model at code generation. Scaling from 470 million to 2.8 billion parameters made every robot better at everything, which is the least surprising result in machine learning and still nice to see confirmed.

## How much code, and what kind

Sweeping the code share from 0% to 100% in a 200-billion-token run showed different curves per task. Natural language reasoning peaked around 25% code and 75% text. World knowledge went the other way, dropping as code increased. Code generation rose with the code share, so the all-code model won there.

Code quality mattered as much as quantity. Sahay compared variants that add markup languages such as HTML and CSS, code-adjacent data such as GitHub issues, StackExchange and Jupyter notebooks, and synthetically generated code. The synthetic code variant gave the best performance. Adding code in the cool-down phase also beat cooling down without it.

The headline numbers she quoted from the study: code in pre-training boosted natural language reasoning by 8.2%, the cool-down with code was crucial for world knowledge, and code-heavy models beat text models by about 12 times on code tasks.

## The recipe

Her takeaways are a practical checklist for anyone building or choosing models: use a balanced mix of code and text from the start, add synthetic code to help both code and language tasks, and keep code in the cool-down phase. If your job is mostly code, pick a code-heavy model; for general tasks, a balanced one. Open questions she flagged: what happens when synthetic code goes past the shares tested, and more elaborate cool-down phases.

## Who should watch

Engineers who use LLMs daily and want a mental model of why training mixes look the way they do, and anyone choosing between general and code-specialised models. It's an accessible summary, not a reproduction; read the paper for the full method.

## Related Conf42 talks

- [From 173 Billion Documents to Training Data: A Beginner's Tour of LLM Data Processing](https://www.conf42.com/MLOps_2026_Nicolo_Brandizzi_llm_training_documents) by Nicolo Brandizzi (Fraunhofer IAIS) at Conf42 MLOps 2026.
- [AI Coding Agents and how to code them](https://www.conf42.com/Machine_Learning_2025_Alex_Shershebnev_code_agents_coding) by Alex Shershebnev (Zencoder) at Conf42 Machine Learning 2025.
- [Can LLMs Understand the Linux Kernel? An LLM-Powered Approach to Understanding Large Codebases](https://www.conf42.com/Prompt_Engineering_2024_Yusheng_Zheng_linux_llm_codebases) by Yusheng Zheng (eunomia-bpf) at Conf42 Prompt Engineering 2024.

[Watch Antara Raman Sahay's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Antara_Raman_Sahay_making_models_process)

[Watch the talk on YouTube](https://youtu.be/8myEkqEs_iU).

## Watch the talk

[What goes into the making of LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2025_Antara_Raman_Sahay_making_models_process) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
