# A map of AI developer tools, from package managers to RAG

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/ai-dev-tools-tour-embeddings-rag-prompts

In short: Kartheek Medhavi Penagamuri Shriram of Microsoft at Conf42 DevOps 2025 surveys AI across the dev lifecycle and why human judgement stays in charge.

If you want one talk that lays out where AI already shows up in the software lifecycle, this is a compact one. At Conf42 DevOps 2025, Kartheek Medhavi Penagamuri Shriram, Senior Software Engineer at Microsoft, toured AI coding assistants, AI-aware package managers, test generation, embeddings, retrieval-augmented generation and prompt engineering, with one through-line: the tools are collaborators, and human expertise stays at the centre of the project.

It's an overview, not a demo talk, so set expectations accordingly. What it does well is connect pieces that are usually discussed separately.

## Assistants are a second opinion, not an author

Kartheek starts with assistants like GitHub Copilot: real-time suggestions for function outlines, variable names and whole algorithms based on project context. The benefit he emphasises is reduced cognitive load. You no longer have to keep every detail in your head, and the assistant can help with documentation and tests too, which chips away at technical debt. He frames it as a reliable second opinion that lowers the odds of bugs slipping through.

## Your package manager is an underrated AI surface

The less obvious section is about npm, Yarn, Maven and NuGet. Dependency conflicts and version chains are tedious puzzles, and an AI that understands your project's exact dependency set can suggest compatible combinations and code that uses what's already installed. The security angle matters more: scanning for vulnerabilities, tracking signed packages and warning you before you import a risky library. Anyone who has untangled a peer-dependency error at 2am will see the appeal.

## Embeddings and RAG make the advice yours

The most technical stretch explains why AI can understand code at all. Embeddings turn code into numeric representations that capture meaning and structure, so a tool can find similar functions across a large codebase where keyword search would miss them. That helps reuse and consistency and cuts down on near-duplicate implementations.

Retrieval-augmented generation goes further by giving the model your team's documentation, codebase history and style guides, so suggestions follow your naming conventions and architecture instead of generic patterns. Kartheek argues this pays off across a project's whole life, from scaffolding new modules to refactoring legacy ones, because the AI keeps reinforcing patterns your team already approved.

## Prompts decide the quality

Vague prompts get vague or hallucinated code. Specific prompts with project context, the desired outcome and the coding style get much closer to production-ready output, and iterating on prompts is a skill worth building. He recommends teams run short workshops so developers get comfortable prompting, evaluating and iterating, and learn enough about how models are trained to know when to trust a suggestion and when to question it. In DevOps terms, he also points at AI generating infrastructure-as-code configs and watching logs and user behaviour for trouble.

## The responsible part

Kartheek mentions speed gains of up to 60 percent that some teams report, then spends as long on the costs: job displacement, data privacy and bias. For coding assistants, bias can mean quietly favouring certain frameworks or excluding certain patterns, so he suggests periodic audits with varied input styles, documentation of model training data and version history, and review boards or ethics communities to catch problems early. The developer's job shifts toward architecture, critical thinking and cross-team collaboration, and away from boilerplate.

## Who should watch

Engineering managers and team leads building a shared vocabulary before rolling out assistants, and developers who use Copilot daily but haven't thought about where embeddings and RAG fit. If you already run retrieval over your own repos, you'll know most of this.

## Related Conf42 talks

- [Shubham Singh on how AI is changing code review](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review).
- [Yunhao Jiao on why checking AI-written code at the gate is too late](https://www.conf42.com/DevSecOps_2026_Yunhao_Jiao_aicoding_verification_gates), a sharper take on the trust question.
- [Alex Shershebnev on AI coding agents and how to build them](https://www.conf42.com/Machine_Learning_2025_Alex_Shershebnev_code_agents_coding).

[Watch Kartheek Medhavi Penagamuri Shriram's talk](https://www.conf42.com/DevOps_2025_Kartheek_Medhavi_Penagamuri_Shriram_devops_efficiency_tools)

[Watch the talk on YouTube](https://youtu.be/anyiawLFMNk).

## Watch the talk

[Unlocking Developer Efficiency: AI-Enhanced Tools for the Future of DevOps](https://www.conf42.com/DevOps_2025_Kartheek_Medhavi_Penagamuri_Shriram_devops_efficiency_tools) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
