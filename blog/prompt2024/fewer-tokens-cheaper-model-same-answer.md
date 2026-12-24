# Write the prompt for the priciest model, then walk it down the menu

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/fewer-tokens-cheaper-model-same-answer

In short: Maxim Salnikov (Microsoft) at Conf42 Prompt Engineering 2024 on prompt anatomy, token economics, LLMLingua compression and the tools for LLM apps.

Every token in a prompt is a line item on next month's bill, and Maxim Salnikov of Microsoft spent his Conf42 Prompt Engineering 2024 talk treating prompts the way a developer should: as a component with a cost, a size limit and a test loop. The most practical idea is a model selection strategy: perfect the prompt on the most capable, most expensive model, then step down to cheaper ones until the answers get worse.

He works with developers on cloud, dev tools and AI at Microsoft in Oslo, and the talk is pitched at people building AI-infused applications, though anyone who types into ChatGPT will pick up something.

## What is in a good prompt?

His prompt anatomy uses one running example, a product launch email for $79.99 AI-powered headphones: an instruction, primary data about the product, context about the tone (friendly and exciting), a target format (a JSON object with subject and body fields), an example in exactly that format, and a cue to start the output. The example deliberately repeats the format; doubling down, he explains later, is a legitimate fix when the model drifts.

## Why should a developer care about tokens?

Because the model reads and writes tokens, not words, and both cost and context limits are counted in them. His rule of thumb for English: 100 tokens is roughly 75 words, about four characters a token, with very different ratios in other languages. He points out that prices are falling fast, with GPT-4o much cheaper than GPT-4 while being more capable, but at scale it still adds up.

His tips for slimmer prompts are delightfully unglamorous:

- Watch whitespace; some models count every extra space as a token.
- Try data formats. A short date string took six tokens in his example while a longer one took three, so measure instead of guessing.
- Tabular data separated by pipes or tabs is space-efficient and well understood, no need for JSON keys on every value.
- English is usually the most token-efficient language, because most training data was English.

## The downgrade loop and model mixing

"First of all, try with the most capable, the most performant, and, in many cases also the most expensive model on the market," Maxim Salnikov said at Conf42 Prompt Engineering 2024. Find the best prompt there, drop to the next cheapest model, tune if needed, and keep going while the completion is not worse; when it is, step back up.

In a chain of calls you can also mix: expensive models for generation, cheap ones for summarisation and classification, and a fast cheap model to summarise a big document before it goes to the expensive one.

## Can a model compress your prompt?

Yes, with LLMLingua, an open-source prompt compressor from Microsoft. A compact language model removes non-essential tokens, with up to 20x compression and minimal performance loss according to the project. Run untuned on his headphone email, it went from 84 to 70 tokens, a 17% saving, and the prompt still reads the same to a human.

## Techniques for the day job

The rest is a solid tour: be specific, give examples, order matters (instructions first, maybe repeated at the end), one prompt per task, and tune temperature and top-p for determinism. Give the model an out: in his insurance-routing example, an irrelevant question gets category three instead of being forced into auto or flood insurance. Chain of thought fixes a wrong water-consumption calculation. For hallucinations (Cambridge Dictionary's word of the year for 2023), nothing beats injecting the relevant context and telling the model to use only that, which leads into retrieval-augmented generation.

For tooling he names LangChain and Semantic Kernel for orchestration and Prompt Flow, also open source from Microsoft, for the LLMOps life cycle, available hosted on Azure or as a VS Code extension.

He ends with questions rather than answers: job title or essential skill, simpler or harder with multimodality, and whether human prompt engineers survive competition with LLMs that write prompts.

## Who should watch

Developers about to put an LLM call into production, and anyone whose AI bill is starting to get noticed. Long (about 45 minutes) and broad; the token and model selection sections are the meat.

## Related Conf42 talks

- Konstantinos Passadis of EPAM builds [an end-to-end chatbot with Azure AI Prompt Flow](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot).
- Dan Cleary of PromptHub on [why one prompt doesn't fit every model](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified).
- Tomas Fernandez of Semaphore on [testing LLM-powered applications](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications).

[Watch Maxim Salnikov's talk](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job)

[Watch the talk on YouTube](https://youtu.be/AtaSBySKKH4).

## Watch the talk

[Prompt Engineering: An Art, a Science, or Your Next Job Title?](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
