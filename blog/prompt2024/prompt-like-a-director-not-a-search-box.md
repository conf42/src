# Prompt like a film director, not like a search box

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/prompt-like-a-director-not-a-search-box

In short: Charlie Reynolds (CTR Consulting) at Conf42 Prompt Engineering 2024 on clarity, imagination, orchestrating specialised AIs and iterating on prompts.

Ask an LLM "what's the weather?" and you get what you deserve. At Conf42 Prompt Engineering 2024, [Charlie Reynolds](https://www.conf42.com/Prompt_Engineering_2024_Charlie_Reynolds_promptengineering_science_art), founder of CTR Consulting and a fractional CTO, gave a short, upbeat primer arguing that good prompts need two things engineers tend to undervalue: precision about what you want, and the imagination to ask for something you don't already know.

This is a short first talk on prompting, aimed at people early in their AI use. Seasoned prompt engineers can skip it.

## Why does a specific prompt get more than you asked for?

His running example is the weather. "What's the weather?" is vague. "What's the weather in Paris next Tuesday morning for my business trip?" gets a forecast, and often a bonus: because you said why you're asking, the model may suggest what to do in Paris given the conditions. Context is a cue the model will use, and you can feed its extras back in to refine the next prompt.

The content-generation version: not "generate an article about AI" but a 500-word article on AI's impact on healthcare using statistics from the last five years.

## What does he mean by orchestration?

Chaining specialised AIs, each with its own prompt, so one's output becomes the next one's input. A text generator, then a sentiment analyser, then a summariser. Or a pipeline that summarises a pile of articles, passes the summaries to a model specialised in spotting bias, then hands everything to a third that assembles a final output with the bias removed.

The customer service example is the most practical: a chatbot talks to the customer while a separate model tuned for sentiment watches for frustration and decides when a human should step in. The catch he flags is that each component needs real clarity about what it is expected to produce, or the pieces won't fit together.

## How should you approach writing prompts?

His three parts:

- **Clarity and imagination.** Think of yourself as a director guiding actors: picture the final performance, then write prompts that lead there.
- **Context and orchestration.** Complex tasks need contextual prompts per model and a clear contract between them.
- **Iteration and refinement.** As in software, each pass gets closer.

He frames the whole thing around Einstein's line that imagination is more important than knowledge. Asking an AI about what you already know wastes most of it. "The next time you interact with AI, don't just ask it for an answer, imagine the possibilities," Charlie Reynolds said at Conf42 Prompt Engineering 2024. His last tip is cheap and underused: ask the model itself what is suboptimal about your prompt and how to improve it.

## Who should watch

Managers, product people and developers new to prompting who want a quick mental model, and anyone who needs to explain orchestration to a non-technical team. There is no code or tooling; for depth, pair it with the more technical talks below.

## Related Conf42 talks

- [Dan Cleary](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified) of PromptHub on why prompts that usually work go off the rails, from the same event.
- [Maxim Salnikov](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job) of Microsoft on whether prompt engineering is an art, a science or a job title.
- [Batandwa Mgutsi](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents) of BBD on orchestrating layered agents.

[Watch the talk on YouTube](https://youtu.be/dbc-zMn1UZo).

## Watch the talk

[Prompt Engineering: Mastering the Art and Science of AI Communication](https://www.conf42.com/Prompt_Engineering_2024_Charlie_Reynolds_promptengineering_science_art) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
