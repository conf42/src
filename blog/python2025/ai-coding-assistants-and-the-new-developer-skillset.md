# AI coding assistants, RAG over your codebase, and the skills to match

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-coding-assistants-and-the-new-developer-skillset

In short: Kartheek Medhavi Penagamuri Shriram of Microsoft at Conf42 Python 2025 surveys AI-assisted development, from code embeddings and RAG to ethics and new skills.

AI assistance now reaches past autocomplete into dependency management, testing, CI/CD and code search, and developers who don't learn how it works will use it badly. That is the case Kartheek Medhavi Penagamuri Shriram, Senior Software Engineer at Microsoft, makes at Conf42 Python 2025 in a broad tour of AI-assisted development and the skills it asks of engineers.

Scope check: this is a big-picture overview rather than a demo. No Python is written on screen and no single tool is walked through. It moves quickly through a lot of territory and quotes plenty of headline percentages (GitHub Copilot speedups, bug reductions, deployment gains) without showing the studies behind them, so treat those as the industry claims they are and check the sources before you put them in a planning doc.

## Assistants are only as good as their context

The most technical and most useful part of the talk is about context. Code embeddings turn source into numeric vectors so a model can search by meaning instead of keywords. Shriram lists three payoffs: finding the right function in a million-line codebase, spotting recurring architectural patterns and redundant code across repositories, and better comprehension of how pieces relate.

Retrieval-augmented generation builds on that. Instead of generating code in isolation, a RAG setup pulls in your documentation, past commits and team coding standards, so suggestions follow your naming conventions and design patterns and need fewer manual fixes. He points out it applies beyond new code too: refactoring legacy systems, scaffolding features and generating tests. If your assistant keeps proposing a logging library you banned two years ago, this is the section for you.

## The pipeline is the other half

Beyond the editor, the talk covers AI in the surrounding machinery: package managers that resolve dependency conflicts and flag vulnerable packages, ML-driven test generation that hunts for edge cases, CI/CD systems that learn from historical builds to predict failures and trigger rollbacks, and monitoring that scans logs for anomalies before they escalate. It also mentions forecasting delivery timelines from project history. The framing is that the gains come when these pieces join up end to end, not from one tool in isolation.

## Prompting and feature depth are team skills

On getting value out of the tools, Shriram's advice is organisational. Write contextual, domain-specific prompts. Use the debugging, refactoring and testing features, not only completion. Run structured learning (hands-on workshops, documentation reviews, real exercises) so the team builds AI literacy: prompt engineering, RAG, what training data does, where models fail.

## Audit trails, bias checks and the developer as orchestrator

The ethics section is practical rather than philosophical. Keep audit trails of AI decisions, training data and deployment details. Run bias detection, including what he calls programming-paradigm bias alongside gender and ethnicity. Set up governance with regular audits and training.

He closes on the role change: developers moving from writing every line to orchestrating AI tools, which means learning LLM APIs, MLOps skills like model versioning and monitoring, and designing systems that stay interpretable. His last point is the one most people agree on: the tools speed up repetitive work, and judgement stays with the human.

## Who should watch

Engineering managers and tech leads building a case for AI tooling, or planning team training, who want the whole map in one sitting. Hands-on developers looking for a Copilot or RAG implementation guide will want something more concrete; the related talks below are closer to that.

## Related Conf42 talks

- [Peter De Tender on exploring Copilot capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) (Conf42 Prompt Engineering 2024)
- [Yusheng Zheng on whether LLMs can understand the Linux kernel](https://www.conf42.com/Prompt_Engineering_2024_Yusheng_Zheng_linux_llm_codebases) (Conf42 Prompt Engineering 2024), a concrete take on LLMs over a huge codebase
- [Christian Denich and Robert Hoffmann on thinking developer productivity before developer platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) (Conf42 Cloud Native 2024)

[Watch Kartheek Medhavi Penagamuri Shriram's talk](https://www.conf42.com/Python_2025_Kartheek_Medhavi_Penagamuri_Shriram_devops_efficiency_tools)

[Watch the talk on YouTube](https://youtu.be/yVd2DID4TOc).

## Watch the talk

[AI-Powered Development: Revolutionizing Developer Productivity](https://www.conf42.com/Python_2025_Kartheek_Medhavi_Penagamuri_Shriram_devops_efficiency_tools) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
