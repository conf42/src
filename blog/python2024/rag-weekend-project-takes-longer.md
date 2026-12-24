# An LLM app in 24 hours, yes. A RAG app, give it longer

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/rag-weekend-project-takes-longer

In short: Joshua Arvin Lat (NuWorks Interactive Labs) and Sophie Soliven (Edamama) at Conf42 Python 2024 on why RAG beats fine-tuning for company knowledge

Can you build a generative AI application in a day? At Conf42 Python 2024, Joshua Arvin Lat, CTO of NuWorks Interactive Labs and AWS Machine Learning Hero, and Sophie Soliven, Director of Operations at Edamama, answer yes for a self-hosted LLM and "it may take a bit more time" once you want it to answer from your own documents. Their talk is an on-ramp to retrieval augmented generation (RAG): what it is, why it is usually a better first move than fine-tuning, and what the AWS plumbing looks like.

Set expectations: this is an introductory talk. Roughly two thirds is concepts, from the AI family tree down to RAG variants, and the build is shown as architecture and a few lines of SDK code rather than a full live coding session. If you have already shipped a RAG pipeline, you can skip it. If you are about to pitch one, it is a tidy 30 minutes.

## Why not just fine-tune the model?

Sophie lays out the customisation ladder by difficulty: prompt engineering at the bottom, then RAG, then fine-tuning, then building your own foundation model at the top. RAG's selling point is that it adds knowledge "without changing pretrained model weights": the model stays as it is, and you fetch context from an external source, typically internal company knowledge bases, and pass it in with the query.

"You don't need to fine tune all the time to get the output you require," Sophie Soliven said at Conf42 Python 2024. Her examples are grounded in e-commerce, which is her day job: a model that knows the catalogue, a customer service assistant that follows the company's own policies, personalised search that knows purchase behaviour.

She also earns the RAG pitch by listing five LLM limitations first: fairness and bias inherited from the training corpus, hallucination, speed and cost, security and misuse (deep fakes, phishing, propaganda), and interpretability, which matters most in healthcare, finance and legal applications. RAG with up-to-date internal sources is offered as a direct answer to the hallucination problem.

## Naive, advanced, modular: which RAG are you building?

The talk splits RAG into three types:

- **Naive RAG**: indexing (chunk the data and embed it into vectors), retrieval, generation. Easy, and it shows: low precision gives misaligned chunks and hallucinations, low recall misses relevant chunks, stale data gives wrong answers, and responses can get repetitive.
- **Advanced RAG**: pre- and post-retrieval strategies to lift retrieval quality, such as sliding windows, fine-grained segmentation and metadata.
- **Modular RAG**: modules you can substitute and rearrange to fit your requirements.

That list of naive RAG failure modes is the most useful checklist in the talk. Each one maps to something you will debug in production.

## What does the AWS version look like?

Joshua takes over for the build. A model is deployed to its own Amazon SageMaker inference endpoint from a notebook or SageMaker Studio using the SageMaker Python SDK: call `deploy` with an initial instance count and an instance type sized to the model. The endpoint is essentially a web server hosting the model. In front of it sit API Gateway and AWS Lambda as the backend, a static frontend on S3, and a database if the application needs one.

The RAG part starts with a folder of PDFs synced to an S3 bucket. Amazon Textract extracts the content, FAISS holds the vectors, and LangChain builds a chain over the endpoint that uses the document context. The difference shows when you ask questions: the answers come from the PDFs, not just the model's training data. As Joshua Arvin Lat put it at Conf42 Python 2024, "we're now no longer limited to what the large language model has to offer."

## So, 24 hours?

Their verdict: a generative AI app in a day is doable. The RAG version takes longer because the time goes into setting up the resources and services, and into getting the data and files right. Anyone who has watched a chunking strategy eat a sprint will nod.

## Who should watch?

Developers and product people new to generative AI who want the vocabulary and one concrete AWS reference architecture in a single sitting. Engineers already tuning retrievers should head to the talks below instead.

## Related Conf42 talks

- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at Conf42 Large Language Models 2024.
- Zain Hasan on [building retrieval augmented chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 Large Language Models 2024.
- Joshua Arvin Lat on [pragmatic machine learning with Amazon SageMaker](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake) at Conf42 Machine Learning 2021.

[Watch Joshua Arvin Lat and Sophie Soliven's talk](https://www.conf42.com/Python_2024_Joshua_Arvin_Lat_Sophie_Soliven_power_augmented_generation_ai)

[Watch the talk on YouTube](https://youtu.be/A-CVWM4P8Sw).

## Watch the talk

[Unleashing the Power of Retrieval Augmented Generation to enhance AI-powered Applications](https://www.conf42.com/Python_2024_Joshua_Arvin_Lat_Sophie_Soliven_power_augmented_generation_ai) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
