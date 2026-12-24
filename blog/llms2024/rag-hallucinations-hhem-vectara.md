# RAG cuts hallucinations, and a small open model checks what is left

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/rag-hallucinations-hhem-vectara

In short: Ofer Mendelevitch (Vectara) at Conf42 LLMs 2024 on why RAG reduces hallucinations and how the open HHEM model scores answers against their sources

Ask GPT-3.5 whether Will Smith ever hit anyone and it will tell you, with great confidence, that there is no record of it. At Conf42 LLMs 2024, Ofer Mendelevitch, head of developer relations at Vectara, used that answer to open a talk on hallucinations in retrieval augmented generation: why RAG reduces them, what it takes to build RAG yourself, and how Vectara's open source hallucination evaluation model, HHEM, scores a response against the facts it was given.

A fair warning on scope: despite the title, measurement is a short section. Most of the talk is the case for RAG, the do-it-yourself architecture, and a walkthrough of Vectara's RAG-as-a-service with three demos. It is a vendor talk, but the architecture part is vendor-neutral and worth the time.

## What is a hallucination, exactly?

Mendelevitch's definition is the useful one. As he put it at Conf42 LLMs 2024, "hallucination is when the LLM can actually give you a good response that looks very authentic and looks very convincing, but it's actually wrong." The Will Smith answer is wrong for a reason everyone watching the Oscars two years earlier knew.

RAG attacks this by not making the model rely on memory. Before answering, the system asks a retrieval engine for relevant chunks of your data and puts them in the prompt as facts. In enterprises that data is usually private, so the model could not know it anyway.

## What does do-it-yourself RAG involve?

More than one box on a diagram. On the ingest side: pull documents from databases, SaaS tools such as Jira or Notion, or files on S3 and Dropbox; extract text from PDFs and slides; chunk it (a page, three paragraphs, two sentences, and the choice affects quality more than people expect); run each chunk through an embedding model that turns text into a vector of roughly 1,000 floats; and store the vectors in a vector database.

On the query side: embed the user's question, retrieve the closest chunks, build a prompt along the lines of here is the question, here are the facts, and send it to an LLM such as GPT-4, Claude or Llama 2. Optionally validate the answer with a guardrails product before it reaches the user, and optionally take an action, like opening a Jira ticket.

Each step is a system to run and pay for, with DevOps and ML engineers to maintain it. Mendelevitch's point is that it gets much harder when you go from ten documents to a million.

## Why RAG beyond fewer hallucinations?

His list: answers come with citations, so users can check them; no training step, so your data does not leak into a future model; it is cheaper than retraining; and his favourite, per-person access control. If HR documents sit in the corpus, the retrieval engine can leave them out of the facts unless the person asking is allowed to see them.

## How do you measure what is left?

This is HHEM. Give it a set of facts and the LLM's response, and it tells you whether the response is consistent with those facts. It is open source on Hugging Face, and Vectara uses it to run a public leaderboard ranking LLMs by hallucination rate, which shows that models differ, and by how much.

The demos make it concrete. AskNews crawls BBC, NPR, CNN and other sources daily and answers questions such as whether AI should be regulated, with clickable citations, and can answer in German from English sources. The same app with HHEM adds a confidence check after generation, here run through Hugging Face inference, and labels the answer high confidence. A third demo is a chatbot over 100 to 150 crawled IRS pages that handles follow-ups such as which conditions make tuition deductible. Mendelevitch adds the obligatory warning to use a tax advisor, not his demo.

## Who should watch

Developers about to build their first RAG app who want the full pipeline in one diagram, and teams weighing build versus buy. If you came for evaluation methodology, the HHEM section is a pointer to the model and leaderboard rather than a how-to.

## Related Conf42 talks

- Zain Hasan on [building chatbots with retrieval augmented generation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at the same event.
- Samuel Baruffi on [RAG on AWS](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) at Conf42 LLMs 2024.
- Arjun D Sureshbabu on [hallucinations in LLMs](https://www.conf42.com/Observability_2026_Arjun_D_Sureshbabu_llms_hallucinations_nlp) at Conf42 Observability 2026.

[Watch Ofer Mendelevitch's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations)

[Watch the talk on YouTube](https://youtu.be/Iif64GuH5m4).

## Watch the talk

[Measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
