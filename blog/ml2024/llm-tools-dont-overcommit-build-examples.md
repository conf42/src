# The best model changed three times while he wrote the talk

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/llm-tools-dont-overcommit-build-examples

In short: Richard Finlay Tweed (Thought Machine) at Conf42 Machine Learning 2024 on rolling out LLM tools without overcommitting, from local models to RAG

If your company is about to sign a three-year contract with one LLM vendor, Richard Finlay Tweed would like a word. At Conf42 Machine Learning 2024, the Senior Site Reliability Engineer at Thought Machine shares the system patterns he has seen work for rolling out LLM tools inside a business: don't overcommit, build a small library of working examples, let teams self-serve, make the right thing easy, and respect the limits.

He opens with a tl;dl list and the evidence for his first point: between starting the script and recording it, "The best model changed three times," Richard Finlay Tweed said at Conf42 Machine Learning 2024.

## Why not pick one model and standardise?

Because things are moving too fast, and because different use cases benefit from different models. Tweed's advice is to focus on the style of problem and the building blocks, not a vendor. Enforcing a single LLM wastes opportunities; teams will need different tools for different jobs, and that's fine. The same logic applies to contracts: avoid large up-front or long-term commitments, since nobody knows who will be the top performer in six months.

## Examples beat policy documents

Not everyone knows what LLMs are good for. A library of real examples from your own business lets teams copy and improve on something that already works. Pair it with a library of non-examples: data sources you are forbidden by law or contract to use, listed plainly so nobody misuses them by accident.

On policy, he is a realist. Your high performers are already using these tools whatever the rules say. "Just saying no isn't going to stop folks," he said. Give them approved paths, the tools they actually want plus data they're allowed to use with them.

The biggest winners, he argues, are less technical teams. Support teams have user manuals, runbooks and example tickets, exactly the context that makes off-the-shelf models shine, and they shouldn't have to learn to program to use it.

## Architecture one: keep it on the laptop

Tools such as Jan and Ollama run models locally on a modern MacBook or a Windows machine with a dedicated GPU. With remote APIs switched off and only approved models loaded, documents, prompts and results never leave the machine, which suits strict data residency rules. Local clients can also call your approved central services instead of a third-party vendor. It's slower than dedicated hardware, but it's a nearly free way for people to find out whether this style of tool helps them at all.

## Architecture two: RAG with personas

Instead of spending tens of millions training your own model, use an off-the-shelf one with retrieval augmented generation. The user's query goes to your server, which searches a vector database of chunks from your wikis, runbooks and PDFs, builds a prompt (his example: "you are a helpful service desk employee. Help the users as much as you can based on only the information that is provided in the context"), adds the context and question, and sends it for generation.

The middle server is where self-service lives: let teams register personas, each with its own prompt, model and document set. Teams bring the documentation and the use case; the platform team doesn't reinvent middleware each time.

## The limits, stated plainly

LLMs make things up; they generate plausible text with no concept of truth, so keep a human over the loop reviewing output. Their knowledge is outdated, so expect old library APIs. They're better at skeletons than detail: good for a pitch deck's broad strokes, or, as he admits, "make me a bash for loop, for example. I can never get that right." And they get expensive: GPUs have long waitlists, and per-token billing adds up fast once you stuff large documents into every prompt. Estimate costs first.

## Who should watch

Platform, SRE and IT teams asked to provide LLM tooling for the rest of the company. It's vendor-neutral on purpose and short on code, long on sensible defaults.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [self-hosted open-source models](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source) at Conf42 Machine Learning 2024.
- Zain Hasan on [building chatbots with retrieval augmented generation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 Large Language Models 2024.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at the same event.

[Watch Richard Finlay Tweed's talk](https://www.conf42.com/Machine_Learning_2024_Richard_Finlay_Tweed_maximizing_efficiency_tools)

[Watch the talk on YouTube](https://youtu.be/KeAO1lgzoBQ).

## Watch the talk

[Maximizing Efficiency with AI Tools as Catalysts](https://www.conf42.com/Machine_Learning_2024_Richard_Finlay_Tweed_maximizing_efficiency_tools) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
