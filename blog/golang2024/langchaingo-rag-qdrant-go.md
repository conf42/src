# LangChainGo, from one prompt to a RAG pipeline on Qdrant

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/langchaingo-rag-qdrant-go

In short: Alexandre Evangelista de Souza (Indev Web) at Conf42 Golang 2024 on LangChainGo, a Go port of LangChain, from simple prompts to RAG over a PDF with Qdrant

LangChain is usually a Python or JavaScript conversation. At Conf42 Golang 2024, Alexandre Evangelista de Souza, CEO and Founder of Indev Web, shows its Go port, LangChainGo, in a short code-first session: call a model, swap providers by changing three options, stream a response, and then build a small retrieval-augmented generation (RAG) pipeline that answers questions about a PDF stored in Qdrant.

It is a quick tour from a developer based in Brazil, and it reflects the library as it stood in early 2024. Treat it as a map of what LangChainGo covers, not a reference.

## What is LangChainGo?

A port of LangChain to Go. Alexandre's first warning is that the documentation was new and incomplete at the time, so the GitHub repo is where the real picture lives. The building blocks are familiar if you know the Python version: models, vector stores, document loaders, agents, memory and chains. The integration list he reads out is long, including OpenAI, Ollama, Mistral, Google AI, llama.cpp, llamafile, NVIDIA and Perplexity, plus a model from Brazil, with Whisper on the way.

## How little code does a first call take?

Import the packages, create an OpenAI LLM instance and call it with a context and a prompt. Options include temperature and stop words. His test prompt is the start of a sentence about the first man to walk on the moon, so the model only has to finish it.

The useful trick is that anything with an OpenAI-compatible API plugs into the same client. For Groq he sets the model, the token and the base URL, and the rest of the code stays the same. NVIDIA's endpoint works the same way, with a catch he points out: used like that, it could not give him embeddings, so it is no good for the RAG half. He also shows message-based calls with a system message and a human message, a max-tokens setting and a streaming function that prints tokens as they arrive.

## How does the RAG demo work?

The classic pipeline: load a document (a PDF here, though it could be a text file or a database), split it into chunks, embed and save the chunks in a vector store, retrieve the relevant ones for a question, and send them with the prompt to the model.

His vector store is Qdrant Cloud, configured with a URL, an API key and a collection name, though other vector stores would do the job. A helper loads the PDF and splits it into documents, and a second function sends them to Qdrant. Then the lesson every first RAG demo teaches: run the ingest twice and you have stored everything twice. So he splits the program into ingest, which runs once, and query, which only grabs the existing vector store and runs a similarity search.

The query side sets an explicit model (in that version, he warns, do not rely on the defaults), creates an OpenAI embedder, retrieves the matching chunks, adds them to the context and answers through a conversational ReAct agent wrapped in a chain, with a low temperature. Asked about the book in the PDF, it answers with the number it found there. "Very simple, very easy. Thank you for watching," Alexandre Evangelista de Souza said at Conf42 Golang 2024, and for a working RAG loop in Go that is a fair summary.

## Who should watch?

Go developers who want to see whether they can build LLM features without adding a Python service next to their Go one. It is short and moves fast, so keep the LangChainGo repo open alongside it; APIs have moved since.

## Related Conf42 talks

- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.
- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases).
- Pratim Bhosale on [speech-to-text transcriptions with Whisper and Go](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper).

[Watch Alexandre Evangelista de Souza's talk](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain)

[Watch the talk on YouTube](https://youtu.be/mMg1gmmIYLQ).

## Watch the talk

[Langchain with Golang](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
