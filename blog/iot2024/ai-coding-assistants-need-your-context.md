# AI coding assistants are only as good as the context you feed them

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/ai-coding-assistants-need-your-context

In short: Kartheek Medhavi Penagamuri Shriram (Microsoft) at Conf42 IoT 2024 on getting more out of AI coding assistants by sharing repo and package context

An AI coding assistant that can't see your dependencies is guessing which version of your framework you run. At Conf42 Internet of Things (IoT) 2024, Kartheek Medhavi Penagamuri Shriram, Senior Software Engineer at Microsoft, made the case that tools like GitHub Copilot and Cursor pay off once you give them your repository, your packages and clean code to read, and that the developer still owns every line they accept.

Fair warning on scope: despite the IoT conference, this is a general talk on AI-assisted development, and an overview rather than a hands-on demo. It is a tidy map of where these tools help, where they bite, and which skills shift as a result.

## Where does a developer's week actually go?

The starting point is a familiar one. Frameworks multiply, budgets and headcount don't, and a big slice of the day goes to cleaning up rather than building. Kartheek put that slice at nearly 30% of developer time spent on debugging, tech debt and fixing errors. Manual code reviews help, but they miss subtle edge cases and need people to line up their calendars, and without real-time help you are back in the documentation tabs.

His list of assistants is the usual cast: GitHub Copilot, IntelliCode, Tabnine, Kite and, most recently, Cursor. What they offer is completions, early bug and code-smell detection while you type, and refactoring suggestions such as a newer library call that replaces a hand-rolled loop. On the payoff he cited a GitHub Copilot pilot where productivity rose by up to 50%.

## Why does context matter more than the model?

This is the most practical part of the talk. Modern assistants can share repository context with the underlying large language model, and that changes the quality of what comes back. Kartheek's concrete advice:

- **Hook the assistant into your package manager.** With NuGet or npm dependencies visible, suggestions match the libraries and versions you actually use, not whatever was most common in the training data.
- **Know what's under the hood.** Embeddings let the model work on the meaning of your code, and retrieval-augmented generation (RAG) pulls in your own classes, functions and docs, so suggestions follow project patterns.
- **Write code a model can read.** Clear comments, clean code and a consistent style are context too. Share relevant files with the assistant, inside your privacy and security rules.

"Optimizing AI coding tools is not just about using them, it's about integrating them thoughtfully into our development process to maximize their benefits," Kartheek Medhavi Penagamuri Shriram said at Conf42 IoT 2024.

## What do the tools do outside the IDE demo?

He walks through examples by industry: generating boilerplate such as REST endpoints and authentication flows, suggesting faster SQL and data pipelines, fast iteration on rule-based fraud detection in fintech, HIPAA-compliant data integrations in healthcare, and quicker prototyping of game mechanics and rendering optimisations in gaming.

Looking ahead, he expects AI to generate test cases for edge cases, run CI/CD pipelines from historical build data (predicting failures, triggering rollbacks), estimate task timelines, and assist human code reviewers rather than replace them.

## What can go wrong?

The ethics section is more grounded than most. Models learn from existing code, so they can suggest less secure practices or non-inclusive naming; the fix is diverse training data plus regular audits of the output. Developers may merge generated code they don't understand, which is how vulnerabilities sneak in, so review it like any other pull request. And sending proprietary code to an AI service is a data-privacy question: on-premises options and strict access controls are part of the answer.

## Which skills change?

Kartheek's list: learn the tools properly (configuring them, sharing project context, knowing when to reject a suggestion), get good at prompting, and move your time from boilerplate to architecture, algorithms and user experience. He frames the assistant as a collaborator, not a replacement.

## Who should watch

Teams starting to roll out Copilot-style tools who want a checklist of benefits, context tricks and risks to brief their developers with. If you already run RAG over your monorepo and audit generated code, you will recognise most of it.

## Related Conf42 talks

- Peter De Tender on [Copilot capabilities across Microsoft](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) at Conf42 Prompt Engineering 2024.
- Christian Denich and Robert Hoffmann on [developer productivity platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at Conf42 Cloud Native 2024.
- Susanta Kumar Sahoo on [copilots for SRE remediation](https://www.conf42.com/Large_Language_Models_LLMs_2026_Susanta_Kumar_Sahoo_copilots_sre_remediation) at Conf42 LLMs 2026.

[Watch Kartheek Medhavi Penagamuri Shriram's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Kartheek_Medhavi_Penagamuri_Shriram_ai_development)

[Watch the talk on YouTube](https://youtu.be/WoLBnlvcaeo).

## Watch the talk

[Enhancing IoT Development with AI-Powered Tools: Revolutionizing Productivity and Innovation](https://www.conf42.com/Internet_of_Things_IoT_2024_Kartheek_Medhavi_Penagamuri_Shriram_ai_development) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
