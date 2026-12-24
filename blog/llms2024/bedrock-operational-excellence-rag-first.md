# Before you fine-tune on Bedrock, check whether RAG already does the job

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/bedrock-operational-excellence-rag-first

In short: Suraj Muraleedharan (AWS) at Conf42 LLMs 2024 on running LLMs on Amazon Bedrock like any workload: RAG first, invocation logs, metrics, NeMo Guardrails

Everyone wants to fine-tune, and most of them don't need to. At Conf42 LLMs 2024, Suraj Muraleedharan, Principal Architect for Platform Engineering in Global Financial Services at AWS, took the operational excellence pillar of the AWS Well-Architected Framework and applied it to large language models on Amazon Bedrock: choose models on speed, precision and cost, reach for RAG before fine-tuning, and turn on invocation logging, metrics and guardrails before anyone calls it production.

It is an AWS architect talking about an AWS service, so expect Bedrock throughout. The operational advice travels well beyond it.

## What changes from MLOps to LLMOps?

Less than the acronyms suggest. Muraleedharan runs through the design principles first: operations as code, frequent small reversible changes, refining procedures, anticipating failure, learning from it, and observability for actionable insights. A Bedrock API is still a dependency you version, deploy and watch.

The real difference is the model lifecycle. Classic MLOps trains one model per task and retrains it when new data arrives. A foundation model is trained once on everything, then reused across projects through prompting, RAG or fine-tuning. People still matter more than tooling, and as Muraleedharan said at Conf42 LLMs 2024, "Conway's law doesn't change much when it comes to deploying a software".

He splits users into providers who build models from scratch, tuners who adapt them with domain data, and consumers who only prompt. The roles are transferable, and each needs different skills.

## How should you pick and customise a model?

Model selection comes down to three trade-offs he sees in the field: speed, precision and cost. Some customers will give up a little precision for a much cheaper model when the token volume is large.

Customisation is a ladder: prompt engineering, then retrieval augmented generation, then fine-tuning, then continued pre-training, with complexity, cost and time rising at each step. His field observation is the line to remember: "What has been observed is in majority of the cases, rag is good enough." Fine-tuning needs far more compute and expertise, raises harder questions about proprietary data, and risks under- or overfitting on a thin dataset. His advice is to benchmark prompting against RAG before going further, with a clear business reason for each extra rung.

On Bedrock, Knowledge Bases provide managed RAG, covering ingestion, retrieval and augmentation, with session context for multi-turn chats and automatic citations. Fine-tuning takes labelled data from S3 and produces a private copy of the base model. At the time of the talk that covered Llama 2, Cohere Command and Amazon Titan models, with Anthropic's Claude not yet supported, and continued pre-training was for Titan Text with unlabelled data.

## How do you call it?

The workhorse pattern is API Gateway to Lambda to Bedrock, the same serverless pattern teams used before Bedrock existed. Lambda can be swapped for EC2, ECS or EKS. The code is a `bedrock-runtime` client in boto3, a body with the prompt, max tokens and temperature, and `invoke_model` with a model ID. The catch he flags: the request and response payload shape differs per model, so switching from Claude to Titan or Llama is not just a new ID. Outside Lambda, use temporary credentials, and if no AWS SDK is available, sign the request with SigV4 yourself.

## What can you observe out of the box?

Invocation logging, switched on at the Bedrock level, writes each prompt and response to S3, CloudWatch or both. His sample asked Claude to explain the three-body problem with a 300-token cap and got 296 output tokens back, a good reminder to check how close you run to the limit. CloudWatch gets invocations, invocation latency, client and server errors, throttles, and input and output token counts without extra work. Model evaluation, then in preview, scores models for accuracy, toxicity and robustness on built-in or your own prompt datasets.

## Where do guardrails sit?

For safety he uses NVIDIA NeMo Guardrails as a shim between the caller and the Bedrock model. Its config defines five kinds of rails: input rails that can reject a user message, dialog rails that steer how the model is prompted, retrieval rails that can drop a RAG chunk, execution rails, and output rails. That is how you keep a bot on topic and enforce standard operating procedures. Examples are in the aws-samples amazon-bedrock-workshop repository on GitHub.

## Who should watch

Platform and SRE teams who own a Bedrock account and need the operating checklist, and architects about to approve a fine-tuning project who should first ask for the RAG benchmark.

## Related Conf42 talks

- Indika Wimalasuriya on [an observability maturity model for Bedrock apps](https://www.conf42.com/Large_Language_Models_LLMs_2024_Indika_Wimalasuriya_aws_observability_maturity) at the same event.
- Samuel Baruffi on [RAG on AWS](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) at Conf42 LLMs 2024.
- Mohamed Najaaf on [responsible AI guardrails with Bedrock](https://www.conf42.com/Machine_Learning_2025_Mohamed_Najaaf_guardrails_responsible_bedrock) at Conf42 Machine Learning 2025.

[Watch Suraj Muraleedharan's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational)

[Watch the talk on YouTube](https://youtu.be/GSteZj7Y3MQ).

## Watch the talk

[Operational excellence for your LLMs using Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
