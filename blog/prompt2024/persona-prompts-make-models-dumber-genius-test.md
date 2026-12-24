# Telling the model it's a genius made it score worst

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/persona-prompts-make-models-dumber-genius-test

In short: Dan Cleary (PromptHub) at Conf42 Prompt Engineering 2024 on why persona prompts don't buy accuracy, and what works instead, from few-shot to meta prompting.

Opening with a flattering job title is the most copy-pasted habit in prompt engineering, and at Conf42 Prompt Engineering 2024 Dan Cleary, co-founder of PromptHub, made the case that it does nothing for accuracy. His talk is a compact field guide to what actually moves output quality: structure, specific instructions, a few good examples, and letting the model help write the prompt.

## Is prompt engineering dead?

He doesn't think so, and his reason is the model's latent space: small wording changes send it to very different places. Ask for code to render an image, then ask for secure code written as if you were John Carmack, and you get drastically different output. He also frames prompting as the first of the three big levers for better LLM output, the one you try before anything heavier, and the one non-technical people can use too. Good prompts, he argues, are a competitive advantage in the same way good UX is.

## System message or user message?

The system message is optional over the API and is for the high-level stuff: role, context, behaviour, output format, content boundaries. The user prompt carries the specific question and its details. He points at the published system prompts from OpenAI and Anthropic as examples worth reading.

## One prompt does not fit every model

Chain of thought is a best practice, yet he cites an experiment where it reduced the performance of Google's PaLM 2. He then walks through a VMware study that combined many openers, descriptions and closers and let models such as Llama 2 optimise their own prompts; the winning prompts looked nothing alike across models. His conclusion is the boring, correct one: test on the model you ship.

## The two practices he pushes on every team

Give the model room to think instead of forcing an instant answer, and use delimiters. His litmus test for the second: hand the prompt to someone else. "I can't tell you how many times I've had a team say, Hey, we're struggling with this prompt. Can you look at it? I look at it and I can't even. See what's going on," Dan Cleary said at Conf42 Prompt Engineering 2024.

## How many few-shot examples?

Most of the gain comes from the first one or two examples, then it plateaus and can even degrade. His starting range is two to five. The examples should be diverse (not only positive reviews in a sentiment task), randomly ordered, and share a common format. He also notes that examples sent as an array of prior messages are technically closer to real few-shot than examples pasted into one prompt, and both are worth testing.

Two smaller templates round it out: according-to prompting, which grounds the answer in a named source such as Wikipedia, and step-back prompting, where the model abstracts the concepts first and then reasons through the task.

## Does persona prompting work?

The headline result comes from a Learn Prompting experiment: 2,000 MMLU questions run under a range of roles. The genius persona was the worst performer, below a persona told it was an idiot. "The genius was actually the worst performing one here," he said. His verdict: personas help tone and style, such as making it sound like a pirate, and are useless for accuracy.

## Let the model write the prompt

Meta prompting, using the LLM to draft and refine your prompt, is the approach PromptHub argues for. He compares three generators: PromptHub's own (tailored per provider, free), Anthropic's in its console, and OpenAI's in the playground, which writes system messages only. His closing formula: meta prompting plus few-shot plus chain of thought, with clear structure and specific instructions, and without over-constraining the model.

It is a vendor talk in the sense that PromptHub's templates and tools appear throughout, but the advice stands on its own and comes with sources.

## Who should watch

Anyone shipping prompts to production who wants evidence instead of folklore, especially teams still opening every prompt with a job title.

## Related Conf42 talks

- Maxim Salnikov of Microsoft on [tokens, model downgrades and prompt tooling](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job).
- Jorrik Klijnsma of Sopra Steria on [putting context inside the conversation](https://www.conf42.com/Prompt_Engineering_2024_Jorrik_Klijnsma_models_vacation_ai).
- Aditi Godbole of SAP on [prompt engineering challenges and best practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices).

[Watch Dan Cleary's talk](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified)

[Watch the talk on YouTube](https://youtu.be/g84JA7Czshs).

## Watch the talk

[Prompt Engineering Simplified](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
