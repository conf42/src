# Your GenAI app is a workflow, so stop writing it as Lambda glue

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/step-functions-genai-without-glue-code

In short: Mohammed Fazalullah (AWS) at Conf42 Cloud Native 2024 on orchestrating Bedrock, Hugging Face and human review with AWS Step Functions instead of code

Calling a model is one line. Calling a model, retrying it, waiting for a transcription job, asking a human to pick a title and then generating an image is a distributed system. At Conf42 Cloud Native 2024, Mohammed Fazalullah, Senior Developer Advocate at AWS, argues that this part belongs in AWS Step Functions rather than in Lambda glue code, and builds a video-titling pipeline out of Amazon Transcribe, Amazon Bedrock, Hugging Face and a human reviewer to prove it.

It is an AWS developer advocate showing AWS services, with working demos and a public sample repository at the end.

## Why not just write the code?

He starts where most serverless apps start: Lambda one calls Lambda two. Then Lambda one also needs Lambda seven, a step fails halfway, and you add a database to track state. Then some steps must run in parallel, some branch on input, and one needs a human to approve a credit limit above the auto-approve threshold. Each of those is doable in code, and each is more code to own. "One thing you have to understand is code is also a liability," Mohammed Fazalullah said at Conf42 Cloud Native 2024.

His small example: a Lambda function that fetches one item from DynamoDB needs the SDK import, parameters, a query wrapped in try/catch, a handler with another try/catch and some serialisation. In Step Functions it is one `GetItem` task with retry, catch and a dead-letter queue configured on the state.

Step Functions in his summary: serverless, pay per use, scales to zero, a drag-and-drop Workflow Studio on top of the JSON-based Amazon States Language (ASL) that you can commit and review in pull requests. It integrates with over 220 AWS services, and the SDK integrations alone expose over 10,000 API actions without custom integration code.

## Three call patterns do most of the work

The talk leans on the three ways a task can wait:

- **Request-response**: call and move on.
- **Job run (`.sync`)**: wait for a long job to finish. Bedrock's create model customization job integration uses it, which suits fine-tuning in data pipelines.
- **Callback (`.waitForTaskToken`)**: pause until someone returns a token. This is how the human gets into the loop, for minutes or months.

Bedrock's optimized integrations, invoke model and create model customization job, are the GenAI hooks. One limit worth knowing: Step Functions carries at most 256 KB of state, so large prompts and outputs go through S3 as input and output locations.

## Prompt chaining, with every step visible

The first demo invokes Llama 2 on Bedrock to summarise a transcript of a 2012 interview between Werner Vogels and Jeff Bezos, with token counts and per-state timings in the execution view. The second is a three-step prompt chain on Cohere Command: name a random city in Southeast Asia, then describe it, then describe it some more, each step appending the previous answer to the context. It picked Ho Chi Minh City. He also shows its failure mode honestly: on another run the third prompt drifted off the city, and the fix is to pass the city explicitly as a field in later prompts rather than trusting the model to keep track.

## The full pipeline: titles, a human, an avatar

The final architecture: API Gateway puts a request on SQS, a Lambda starts the workflow, Amazon Transcribe runs in a wait loop until the transcript lands in S3, then a parallel state asks Bedrock and a Hugging Face model for title suggestions at the same time. Hugging Face is reached through the HTTPS endpoint integration, which uses an Amazon EventBridge connection for auth (OAuth, basic or API key) and a test state to check one step before deploying.

Failures get two treatments. Transient ones retry with backoff so you don't hammer the third party. Hard ones stop the execution, and Redrive restarts it from the failed step once you've fixed the cause, with a redrive count in the event history. The chosen title comes back from the reviewer's page via the task token over AWS IoT Core WebSockets, and Stability AI on Bedrock generates the avatar, returned as an S3 presigned URL. The code is in the `amazon-bedrock-serverless-prompt-chaining` sample on GitHub.

## Who should watch

Serverless developers adding GenAI features to existing apps, and anyone whose LLM prototype has started sprouting retry loops. If you already know Step Functions well, the Bedrock integrations, HTTPS endpoints and Redrive are the new parts.

## Related Conf42 talks

- Samuel Baruffi (AWS) on [the AWS generative AI stack and Amazon Bedrock](https://www.conf42.com/Cloud_Native_2024_Samuel_Baruffi_mastering_generative_aws), from the same event.
- Oskar Neumann (AWS) on [modern application architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions).
- Suraj Muraleedharan (AWS) on [operational excellence for LLMs with Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational).

[Watch Mohammed Fazalullah's talk](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless)

[Watch the talk on YouTube](https://youtu.be/UhmOV51Hp10).

## Watch the talk

[Build and orchestrate serverless generative AI applications](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
