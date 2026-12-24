# Don't ask the baker for a recipe, ask the songwriter for a song

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/context-belongs-inside-the-conversation

In short: Jorrik Klijnsma (Sopra Steria) at Conf42 Prompt Engineering 2024 on putting the context inside the conversation instead of bolting on act-as roles.

The best prompt engineering lesson Jorrik Klijnsma ever got came from a holiday in Porto. At Conf42 Prompt Engineering 2024, the Senior Front-end Engineer at Sopra Steria told the story of letting ChatGPT plan a trip for a couple with little travel experience, and the takeaway he brought home: stop telling the model who to pretend to be and write the context into the conversation itself.

It is a short, gentle talk, good for anyone who uses chat models every day and wants a better mental model of why some prompts land and others don't.

## Why does a large language model need a different travel guide?

His first insight is about adapting to the place you're in. On holiday, dinner, schedules and even language work differently, and doing things the way you do them at home simply fails. Models are the same: they are language models, and he thinks we forget that far too easily. "It's even in a name, a large language model, but we are so easily deceived by the power that AI has, that our conscious filters, are easily bypassed," Jorrik Klijnsma said at Conf42 Prompt Engineering 2024.

His example is the classic one. Ask who the son of Mary Lee Pfeiffer is and you get a confident, wrong answer. Ask who the mother of Tom Cruise is and the model gets it right. Same fact, different context, different knowledge. With images we spot the weird fingers and impossible roller coasters at a glance; with text we have no such built-in filter, because reading is something we had to learn.

## Formatting is context, too

The packing list ChatGPT gave him came back nicely formatted, which pointed him to the next lesson: structure tells the model what each part of the prompt is. He walks through the building blocks:

- backticks for code snippets, triple quotes for quoted material, line separators between sections
- headings with a colon, ordered and unordered lists
- inline emphasis: placeholders for values you fill in later, capitals for the word that matters, key-value pairs
- XML tags, which he finds work especially well with Anthropic's Claude for labelling sections

## The techniques he picked up along the way

He covers the standard toolkit with one fun extra. Role prompting, the act-as-someone opener, is the famous one. Zero-shot and few-shot prompting trade freedom against control, with the caveat that few-shot output can get stuck on the examples you gave.

The extra is the unfinished chat prompt, which he says he first hit by accident: write a fake chat with, say, an Apple support employee, stop exactly where the employee would answer, and let the model complete it. The chat frame supplies the context, so the answer comes back in the right shape.

## What is wrong with casting the model as a baker?

The sharpest part of the talk is a pastry shop on the boulevard. The baker behind the counter asks which pie you want, and you reply: give me the recipe for your best apple pie. It feels odd in person, because the context is plainly wrong. In a prompt, he argues, nobody notices.

He calls the fix implicit conversations. A bare request for summer road trip song lyrics could be asked of an 11-year-old or a hit songwriter, and the sentence gives the model no clue which. Compare a prompt that tells the artist their music is amazing to listen to on a road trip and asks, after five number one hits, what the lyrics of the new road trip song will be. The context now sits inside the request, and he expects a better song back. His point about role prompts is that an actor playing a profession is not as good as the profession itself, so let the conversation imply the expert instead of casting one.

## Who should watch

People who prompt chat models daily and never formalised it: front-end developers, product folks, anyone whose prompts are one long sentence. It is an intro, about 20 minutes, with no code or benchmarks. If you build LLM systems for a living, the implicit-conversation idea is the bit worth stealing.

## Related Conf42 talks

- Dan Cleary of PromptHub puts data behind the persona question in [Prompt Engineering Simplified](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified).
- Charlie Reynolds on [the art and science of AI communication](https://www.conf42.com/Prompt_Engineering_2024_Charlie_Reynolds_promptengineering_science_art).
- Maxim Salnikov of Microsoft on [prompt anatomy, tokens and tooling](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job).

[Watch Jorrik Klijnsma's talk](https://www.conf42.com/Prompt_Engineering_2024_Jorrik_Klijnsma_models_vacation_ai)

[Watch the talk on YouTube](https://youtu.be/1gzfEGBO5yY).

## Watch the talk

[A Large Language Model Took Me on Vacation](https://www.conf42.com/Prompt_Engineering_2024_Jorrik_Klijnsma_models_vacation_ai) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
