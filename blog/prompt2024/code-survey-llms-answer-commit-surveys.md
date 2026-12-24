# Make the LLM fill in a survey for every Linux kernel commit

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/code-survey-llms-answer-commit-surveys

In short: Yusheng Zheng (eunomia-bpf) at Conf42 Prompt Engineering 2024 on Code-Survey, which has LLMs answer surveys about commits to map how the eBPF subsystem evolved

You can't paste the Linux kernel into a context window, and RAG is far better at finding a function than at explaining why a subsystem keeps breaking. Yusheng Zheng, founder of eunomia-bpf, presented Code-Survey at Conf42 Prompt Engineering 2024: treat the LLM as a survey participant, hand it a structured questionnaire about each commit, and turn years of patches and mailing-list prose into a dataset you can query. His team pointed it at the kernel's eBPF subsystem and got answers about feature history, coupling between components and where verifier bugs come from.

## What kind of understanding is missing?

LLMs already find bugs and write functions, so they understand code at some level. Zheng is after higher-level questions: how new features affect stability or performance, whether components have lifecycle stages, how a feature changed over time, which files attract bugs and which components depend on each other. The answers help with software design, bug studies, root-cause analysis, code review, new debugging and CI tools, and onboarding newcomers to open source projects.

Traditional methods (static analysis, manual review) are slow and incomplete, and they miss the context buried in commit messages, emails and discussions. The usual LLM tricks don't fit either. In-context learning hits the context limit. RAG depends on accurate retrieval, so it's best at small, precise questions about specific snippets. Fine-tuning is costly and risks overfitting on limited data. None of them handles design questions that span many files and a long history.

## How does Code-Survey work?

The premise, as Zheng put it: "what if we could ask every developer to take a survey about everything they contribute during the development process?" Asking the humans isn't practical, so the LLM stands in for them, on the grounds that "software development is a social activity", Yusheng Zheng said at Conf42 Prompt Engineering 2024, and its records can be surveyed.

The pipeline:

1. Human experts and LLM agents agree on the high-level questions.
2. They identify the data types and sources needed to answer them.
3. They design survey questions, for example the main type of a commit, with fixed choices such as bug fix or new feature, plus a description and hints for context.
4. Each survey definition becomes a form containing the commit details and the questions, and the LLM fills one in per commit, across thousands or hundreds of thousands of commits.
5. Humans or more LLM agents check the results, and the questions get refined where needed.

The output is a tagged, structured dataset you can query, analyse quantitatively and chart.

## What did it find in eBPF?

They chose eBPF because they know it well enough to verify the findings (eunomia-bpf works on it), because it evolves fast and is complex, and because Linux is developed through emails and patches, which is exactly the unstructured record the method needs. The early results:

- **Feature history.** The attach events show how use cases shifted: eBPF began with networking and has grown into tracing, profiling, security hooks, struct_ops and more.
- **Coupling.** The syscall interface and the libbpf library change together; new helpers and kfuncs usually mean updating the eBPF verifier too; runtime features such as BPF links touch several components at once.
- **Bugs.** Adding new eBPF instructions tends to bring more bugs into the verifier, with a clear overlap between instruction additions and verifier bug counts.

The full report is on GitHub and in the arXiv paper ([2410.01837](https://arxiv.org/abs/2410.01837)), and the tool is at [github.com/eunomia-bpf/code-survey](https://github.com/eunomia-bpf/code-survey).

## How do you stop the survey-taker from making things up?

The best practices carry over to any LLM tagging job: predefined tags and categories so answers are standardised, agent workflows that review and refine their own answers, an explicit not-sure option so the model doesn't invent an answer when information is missing, pilot testing with iterative refinement of the questions, consistency checks for contradictory answers, and running the survey several times to average the results.

He's frank about the limits. LLMs still misread and hallucinate, incomplete data leaves gaps, and human experts are still needed to design the survey and validate it. Next on the list: more automation with agents, a robust evaluation framework, stronger models such as o1, and the same treatment for LLVM, Kubernetes and Apache projects.

## Who should watch

Kernel and eBPF people curious about their subsystem's history, researchers doing empirical software engineering, and anyone who has to tag a mountain of unstructured text with an LLM and wants the answers to hold up. It's short and to the point.

## Related Conf42 talks

- Sooter Saalu on [writing custom eBPF programs for observability](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf) at Conf42 Observability 2025.
- Anais Dotis on [how kernel programming escaped the kernel](https://www.conf42.com/Observability_2026_Anais_Dotis_ebpf_linux_networking) at Conf42 Observability 2026.
- Israel Heringer on [efficient code reviews](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) at Conf42 DevOps 2024.

[Watch Yusheng Zheng's talk](https://www.conf42.com/Prompt_Engineering_2024_Yusheng_Zheng_linux_llm_codebases)

[Watch the talk on YouTube](https://youtu.be/mW0c_3KRAoQ).

## Watch the talk

[Can LLMs Understand the Linux Kernel? An LLM-Powered Approach to Understanding Large Codebases](https://www.conf42.com/Prompt_Engineering_2024_Yusheng_Zheng_linux_llm_codebases) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
