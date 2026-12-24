# AWS generative AI in one sitting, from Trainium to a boto3 call

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/aws-genai-stack-bedrock-tour

In short: Samuel Baruffi (AWS) at Conf42 Cloud Native 2024 on the AWS GenAI stack, from chips and SageMaker JumpStart to Amazon Bedrock and live Python calls

If you want the whole AWS generative AI stack explained bottom to top in under an hour, this is the map. At Conf42 Cloud Native 2024, Samuel Baruffi, Senior Global Solutions Architect at AWS, walks from GPUs and custom silicon through Amazon SageMaker JumpStart to Amazon Bedrock, then finishes in a terminal calling Claude 3 Sonnet and Amazon Titan with a few lines of Python.

It is a survey talk by an AWS architect about AWS services, recorded in early March 2024, days after Anthropic released Claude 3. Treat the model list as a snapshot; the architecture choices it explains have aged better than the version numbers.

## The real decision: pay for the instance or pay per token?

The most useful distinction in the talk is about billing, not models. SageMaker JumpStart is a hub of pretrained models you deploy with a click, onto instances in your own account. You pay for that instance every minute it runs, busy or idle. Samuel spells it out: you are not paying per token, you are paying for the whole instance, which can get expensive depending on the model.

Bedrock is the other end: one API, foundation models as a service, priced on demand per input and output token, with no GPUs to manage. That makes it the cheap place to iterate. JumpStart (and fine-tuning big models like Falcon 180B there) is for when you need control over the hosting.

Under both sits the hardware. The slides trace the NVIDIA lineage on EC2 from the CG1 instance's Fermi GPUs to P5 with H100s, and AWS's own chips: Trainium for training, which he puts at up to 40% better price performance than comparable GPUs, and Inferentia for inference.

## What Bedrock actually gives you

At recording time Bedrock had seven model providers: AI21 Labs (Jurassic-2), Anthropic (Claude), Cohere (Command and Embed), Meta (Llama 2), Mistral AI (Mistral 7B and Mixtral 8x7B), Stability AI (Stable Diffusion XL 1.0) and Amazon's own Titan models. Claude 3 Sonnet was live, with Opus and Haiku coming soon, all multimodal with 200K context.

On top of the models he goes feature by feature:

- **Customization**: drop labeled data in a private S3 bucket and Bedrock fine-tunes Titan, Cohere or Llama 2 models for you. He calls it a last resort, after prompt engineering and RAG.
- **Knowledge bases**: managed RAG. Documents in S3, embeddings from Titan or Cohere, vectors stored in a database such as OpenSearch Serverless, then semantic search feeds the right chunks to the model.
- **Agents**: give a model instructions and an OpenAPI spec, and it calls Lambda to hit your API, for questions such as a live stock price that a model alone would hallucinate.
- **Guardrails** (preview): deny topics like investment advice on input and output.
- **Batch mode** and **model evaluation** (both preview): bulk inference from S3, and automatic or blind human evaluation across models.

Data sent to Bedrock is not used to train the base models and is encrypted by default, with VPC endpoints if you want traffic to stay off the public internet.

He also lists six AWS databases with vector support (OpenSearch, DocumentDB, MemoryDB for Redis, RDS and Aurora PostgreSQL with pgvector, and Neptune) and Amazon CodeWhisperer, free for individuals with a Builder ID.

## The demo is the part to steal

The demo starts in the Bedrock console's playground: a poem about AWS from Claude 3 Sonnet, a side-by-side comparison of Claude 3 against Claude 2.1, Stable Diffusion images of a cat on the moon. The good trick is the menu that shows the exact API request behind each playground run, so you can copy the payload instead of guessing it.

Then Python with boto3: `invoke_model` for a plain request to Claude 3 Sonnet, the same call pointed at Titan Text with a different body format, `invoke_model_with_response_stream` for chat-style streaming, and a multimodal call that sends a base64-encoded cat photo and gets back an accurate description. "All what I've done here is probably less than a penny because it's all on demand," Samuel Baruffi said at Conf42 Cloud Native 2024. The code is based on the public Amazon Bedrock samples repository on GitHub.

One practical tip: enable model access in the Bedrock console first. It costs nothing, and nothing works until you do.

## Who should watch

Developers and architects starting with generative AI on AWS who want the service map and a working first API call. If you already ship on Bedrock, skip to the demo or pick a talk on running it in production.

## Related Conf42 talks

- Mohammed Fazalullah (AWS) on [building and orchestrating serverless generative AI applications](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless), from the same event.
- Suraj Muraleedharan (AWS) on [operational excellence for LLMs with Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational).
- Zain Hasan (Weaviate) with [a gentle introduction to vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases).

[Watch Samuel Baruffi's talk](https://www.conf42.com/Cloud_Native_2024_Samuel_Baruffi_mastering_generative_aws)

[Watch the talk on YouTube](https://youtu.be/2awCEVyi_Lc).

## Watch the talk

[Mastering Generative AI: Harnessing AWS GenAI for Your Solutions](https://www.conf42.com/Cloud_Native_2024_Samuel_Baruffi_mastering_generative_aws) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
