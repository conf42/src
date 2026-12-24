# A first map of GenAI apps, from unstructured data to a RAG chatbot

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/genai-chatbot-primer-crawl-walk-run

In short: Snowflake solutions consultant Shivali Naik at Conf42 Machine Learning 2025 gives an intro to RAG chatbots and a crawl-walk-deploy path to adoption.

Most of the data a company owns has no schema, and that is the whole reason generative AI got interesting for enterprises. Shivali Naik, a solutions consultant at Snowflake, used her [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) session to lay out the basic shape of a retrieval-augmented chatbot, show one she built over her own PDFs, and suggest a staged way to adopt it without trying to do everything in week one.

Set expectations correctly: this is an introductory talk. If you've already shipped a RAG system, you'll recognise every box on the diagram. If you're the person who has to explain those boxes to a team or a manager, it's a tidy twenty minutes.

## AI was already here; ChatGPT changed the adoption curve

Naik opens with a short history: IBM's machine beating Garry Kasparov at chess in 1997, games that tuned themselves to win, Netflix and social feeds recommending what to watch next. Then the chart everyone has seen: ChatGPT reaching a million users in five days, against roughly two and a half months for Instagram. Threads got there faster still, but her point is that ChatGPT is used for work by researchers and office workers alike, which is a different kind of adoption than a social feed.

## The problem is the 90% with no schema

Her framing of why this matters: most enterprise data is unstructured. Emails, chat logs, clinical notes, pathology reports, images, audio, video. Without a predefined schema you can't write a simple SELECT and start your analysis, so traditional databases struggle. Generative models fill the gap with text understanding, summarisation, document classification and conversation that keeps context across follow-up questions.

She contrasts old-style bots, predefined and unable to learn, with LLM-backed ones that are context aware and improve with data and feedback.

## The stack fits on one slide

The architecture is the classic one. A question gets embedded, the embedding is matched against a vector store of chunked documents, the relevant chunks come back, and the LLM turns them into an answer. Her shopping list: a large language model, an embedding store, vector search functions, and a framework for the UI on top.

Her own demo was a chatbot over a stage of PDFs, one of them her resume. She chunked the files into a vector store, wrote a function to fetch relevant chunks, kept chat history so follow-up questions could be summarised with context, and wrapped prompt and completion functions around it. Anyone who has asked a model about their own CV will appreciate the choice of test document.

## Clean the input, then expect a training period

The practical warnings are worth hearing. Ingest from every source into one staging location and transform it first, because stray special characters will break your Python scripts. After deployment, plan for a three-to-six-month period where real user questions teach you what the bot gets wrong. Add thumbs-up and thumbs-down feedback so bad answers become signal.

Her adoption path is crawl, walk, deploy. Crawl: get the data in, clean it, chunk and vectorise. Walk: build the decision engine that defines which parameters matter and what a good versus a bad answer looks like. Then put it in front of users and watch.

## Where she sees it going

Multimodal bots that mix voice and text, agents that act (her example: GPT-4 finding a highly rated hotel deal for her dates and offering to book it), AI-built data engineering workflows, and more governance and safety tooling so cautious companies can adopt it inside a framework. She closes with WALL-E's idle humans versus a new era of discovery, and leaves the choice to the audience.

## Who should watch

Analysts, data engineers and managers getting their first bearings on GenAI applications, and anyone planning a pilot chatbot over internal documents. Experienced RAG builders can skip to the related talks.

## Related Conf42 talks

- [A gentle introduction to vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases), Zain Hasan (Weaviate), Conf42 Machine Learning 2023
- [Automated evaluation for your RAG chatbot or other generative tool](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot), Abigail Haddad (Capital Technology Group), Conf42 Large Language Models 2024
- [Measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations), Ofer Mendelevitch (Vectara), Conf42 Large Language Models 2024

[Watch Shivali Naik's talk](https://www.conf42.com/Machine_Learning_2025_Shivali_Naik_intelligent_generative_applications)

[Watch the talk on YouTube](https://youtu.be/iNrGVuDMsTM).

## Watch the talk

[Harnessing the Power of Generative AI for Intelligent Applications](https://www.conf42.com/Machine_Learning_2025_Shivali_Naik_intelligent_generative_applications) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
