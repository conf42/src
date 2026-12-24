# ChatGPT and Copilot are good pair programmers, but they don't read minds

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/chatgpt-copilot-dont-read-minds

In short: Mihaela-Roxana Ghidersa (Signant Health) at Conf42 DevOps 2024 on bringing ChatGPT and GitHub Copilot into daily dev work, one prompt and one project at a time

Mihaela-Roxana Ghidersa, Technical Lead at Signant Health and a Microsoft MVP, gives a practical first tour of ChatGPT and GitHub Copilot at Conf42 DevOps 2024. Her main point is simple and still the one most teams skip: both tools are only as good as the context and instructions you hand them, so treat prompting as a skill and roll the tools out gradually.

This is an intro talk, recorded when GPT-4 was the new thing and Copilot Chat had just landed in the editor. If you already live in an AI-assisted editor, the demos will feel familiar. If your team is still deciding whether to let these tools near the codebase, the integration checklist at the end is the useful part.

## Two tools, two jobs

Ghidersa splits the pair cleanly. ChatGPT is the generalist: natural language in and out, it remembers earlier turns of a conversation, writes and explains code in many languages, and adapts tone and format to what you ask. She uses it well beyond code, from day-by-day holiday plans to getting the tone right in a feedback email.

Copilot is the specialist that sits in the editor. Trained on a large body of source code, it reads your existing code and comments and suggests completions, whole functions, refactorings and tests in real time, and it adapts once you correct it. She pushes back on the idea that it is a crutch for juniors: in her view it is a learning and exploration tool for everyone, because it surfaces patterns and practices as the code grows.

## Prompting is a communication skill

The talk's best line comes before the demos. "As amazing as these tools might be, they don't read minds," Mihaela-Roxana Ghidersa said at Conf42 DevOps 2024. Her prompting advice is compact:

- Give clear, precise instructions, with the details and criteria that matter.
- Know what the tool is built for: text, images or data analysis are different tools.
- Expect to iterate. Read the response, see what was missing (format, language, formality, JSON), and refine.
- Set a persona when it helps, for example asking for an answer as an experienced software architect would give it.

She adds a wry observation: we will patiently rephrase a question five times for a chatbot, then get annoyed when a colleague does not understand us the first time. Learning to prompt might make us better at talking to people too.

## What the demos show

In ChatGPT-4 she asks for the SOLID principles, gets a long answer, then narrows it: real-world examples, short explanations. Then she asks for a presentation outline for "the first principle" without restating which list she means, to show the model keeping context, and finally asks for a shorter version aimed at a twelve-year-old.

In her editor she opens Copilot Chat on an old training project, asks it to explain a selected block of router code, and writes a comment asking for a function that calculates the time between two dates. The suggestions arrive, but generic ones, and she says that was deliberate: a thin project with little context gets thin answers, and a first session in a repo has not yet picked up its patterns.

## How should a team roll this out?

Her integration process reads like a sensible adoption plan:

- Understand the tool's capabilities and set realistic expectations.
- Pick tools that fit the project, the team's skills and existing systems, and that you can configure.
- Integrate gradually: try it on small projects before your product.
- Put quality control on every output you use, and keep giving feedback.
- Mind data privacy, security and bias; use the tools to enhance people, not replace them.

She closes on ethics and long-term impact, including the environmental cost of scaling AI infrastructure, and with a list of starting points: GitHub's Copilot docs, OpenAI's text generation guide, Microsoft Learn on Copilot and building a private ChatGPT with Azure OpenAI, and DeepLearning.AI.

## Who should watch

Developers and team leads who have not yet used Copilot or ChatGPT seriously and want a calm, hype-light introduction, or someone preparing an internal brown-bag on the subject. Experienced users can skip to the integration checklist.

## Related Conf42 talks

- Ajay Krishnan Prabhakaran on [LLM strategies for DevOps](https://www.conf42.com/DevOps_2025_Ajay_Krishnan_Prabhakaran_llms_devops_strategies).
- Abigail Haddad on [automated evaluation of chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot).
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security).

[Watch Mihaela-Roxana Ghidersa's talk](https://www.conf42.com/DevOps_2024_MihaelaRoxana_Ghidersa_integration_leveraging_chatgpt)

[Watch the talk on YouTube](https://youtu.be/R41O6K9sVgk).

## Watch the talk

[AI Integration for Developers: Leveraging ChatGPT and Copilot in Your Long-Term Projects](https://www.conf42.com/DevOps_2024_MihaelaRoxana_Ghidersa_integration_leveraging_chatgpt) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
