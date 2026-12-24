# From a twelve-step BERT deployment to three lines of LangChain

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/torchserve-to-langchain-productionization

In short: Deepak Karunanidhi (Novartis) at Conf42 LLMs 2024 on how LLM productionization differs from classic MLOps, and why prompting beats fine-tuning by default

Deploying a fine-tuned BERT model the classic way takes a twelve-step checklist. Calling a foundation model through LangChain takes three lines of Python. At Conf42 LLMs 2024, Deepak Karunanidhi, Associate Director of Data Science and Machine Learning at Novartis, put the two side by side to show how much of the productionization burden moves when you switch from training task-specific models to prompting a foundation model, and what LangChain offers for the part that is left.

Despite the title, this is less a forecast than an introduction: a tour of traditional MLOps, a primer on in-context learning, and a short LangChain demo. Karunanidhi brings more than 15 years in data science and machine learning, three of them mainly in generative AI.

## What did productionizing a model use to look like?

His baseline is BERT, the model that made transformers the default for NLP tasks. The checklist: train or fine-tune on a large dataset, usually on GPUs; tune hyperparameters such as learning rate and epochs; optimise, for example with quantisation; serialise to TensorFlow's SavedModel or PyTorch's TorchScript; serve with TensorFlow Serving or TorchServe; design an API; add load balancing and auto-scaling; monitor latency, throughput and error rates; secure it; build CI/CD; version for rollback; keep optimising.

He spends time on the serving layer. TorchServe exposes inference and management APIs, can host several models in one container, keeps them in a model store on EBS, and serves them over HTTP. The container goes to Amazon ECS or Azure Container Apps behind a load balancer, provisioned with CloudFormation. A CI/CD pipeline retrains and redeploys when production data drifts from the training data, with A/B variants and rollbacks on top.

None of that is wrong, and teams still run it. His point is the sheer amount of process, for a model that does one task.

## What changes with a foundation model?

A foundation model like GPT-4, Claude or Mistral can do many tasks without fine-tuning. You describe the task in the prompt, in context, alongside the input. The pipeline shrinks to cleaning the input, writing the prompt, calling the model, and orchestrating it with a framework such as LangChain or LlamaIndex. That saves the GPU time and the retraining loop.

He doesn't rule fine-tuning out. Some domain-specific tasks need it. But as Karunanidhi said at Conf42 LLMs 2024, "most of the problem can be solved well enough by using the right amount of prompting technique", naming chain of thought, self-consistency and tree of thoughts as the techniques to try first. His prompt example sets a role, an unbiased professor scoring answers from zero to ten, before passing in the input.

## What does LangChain add?

Structure for the part after the prototype. LangChain, in Python or JavaScript, breaks an app into steps (pre-processing, model call, post-processing) that can be chained in sequence or in parallel, and the LangChain Expression Language cuts the glue code. Around it: LangServe turns a chain into a REST API, LangSmith handles debugging, testing, evaluation and monitoring, and templates give deployable reference architectures. He mentions Azure's prompt flow as a similar idea, with each step plug-and-play.

For production he lists scalability for concurrent requests, testing support, monitoring, API-based deployment, and prompt versioning, where prompts are evaluated and refined before release like any other artefact.

## How short is the demo?

Short. After `pip install langchain langchain-openai` and an API key, it is `ChatOpenAI()` plus `llm.invoke()` with a question about how LangSmith helps with testing. Step two adds a `ChatPromptTemplate` with a system message casting the model as a world-class technical documentation writer, piped into the model. Step three appends a `StrOutputParser`, so the chain reads `prompt | llm | output_parser`. That is the whole demo. Deployment, monitoring and evaluation get named rather than shown.

## Who should watch

Data scientists and ML engineers who know the classic MLOps stack and want a map of what carries over to LLM apps, or managers who need to explain why the GenAI project doesn't need a GPU cluster. If you already ship LangChain apps, there is little new here.

## Related Conf42 talks

- Alexandre Evangelista de Souza on [LangChain](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) at Conf42 Golang 2024.
- Suraj Muraleedharan on [operational excellence for LLMs on Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational) at the same event.
- Bongani Shongwe on [running open source LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bongani_Shongwe_opensource_llm_running) at Conf42 LLMs 2024.

[Watch Deepak Karunanidhi's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Deepak_Karunanidhi_future_llms_productionization)

[Watch the talk on YouTube](https://youtu.be/mCh6qtqNBes).

## Watch the talk

[Future of LLM's and Machine learning Productionization](https://www.conf42.com/Large_Language_Models_LLMs_2024_Deepak_Karunanidhi_future_llms_productionization) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
