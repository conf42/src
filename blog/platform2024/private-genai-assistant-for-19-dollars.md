# A private team GenAI assistant on AWS serverless for $19 a month

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/private-genai-assistant-for-19-dollars

In short: Samuel Baruffi (AWS) at Conf42 Platform Engineering 2024 on an open-source, serverless Bedrock assistant with shared prompt templates for platform teams

Fifty engineers, five prompts a day each, Claude 3 Haiku behind it: $19.32 a month, everything included. At Conf42 Platform Engineering 2024, Samuel Baruffi, Principal Global Solutions Architect at AWS, walks through an open-source GenAI assistant that runs entirely in your own AWS account on serverless services and Amazon Bedrock, and shows why the interesting feature is not the chat box but shared prompt templates.

He is upfront that this is an AWS sample, not a product to deploy and forget: "It's not a full fledged solution," Baruffi said at Conf42 Platform Engineering 2024. Treat it as an architecture pattern to fork.

## Why would a platform team build its own?

Baruffi's pitch is aimed at platform engineers specifically. Developer self-service, navigating a stack where AWS alone has more than 200 services, and consistent security and compliance all benefit from GenAI. The argument for hosting it yourself rather than buying a subscription is control: authentication, authorisation, data retention and encryption all live in your account, under your policies.

The solution is called Improve Employee Productivity with a GenAI Assistant, in the aws-samples GitHub organisation.

## What can users actually do?

- **Playground:** pick a model, send a prompt, get a streamed answer. Nothing new, as he says himself.
- **Templates:** the real value. A template stores a model choice, a system prompt and user data with a `${variable}` placeholder. Templates are private (creator only) or public, which here means visible to every authenticated user of your deployment, not the internet. A team can curate a product-naming or Python bug-fix template once and everyone reuses it, with advanced users able to inspect the system prompt and tweak temperature, top-k and top-p.
- **Multimodal input:** all the Claude 3 models used support images, so a template can take a photo alongside text.
- **Chat with templates:** conversations keep context, so you can fix buggy Python, ask for a Node.js rewrite, then a summary.
- **History:** every interaction is stored in a database you own.

The demo also shows code-aware formatting with copy buttons, generating a CloudFormation template for an EC2 instance and a VPC.

## How is it built?

Everything is pay-as-you-go; nothing is provisioned for months ahead. The nine services and their jobs:

- **CloudFront + S3 + AWS WAF:** host the React UI, terminate HTTPS, and filter DDoS, SQL injection, XSS or whole countries.
- **Amazon Cognito:** sign-in, integrated with both APIs so unauthenticated calls are denied by API Gateway.
- **API Gateway REST + Lambda:** templates, history and the rest of CRUD, with functions in Python and JavaScript.
- **API Gateway WebSocket + Lambda:** the streaming path. The browser holds a WebSocket, a Lambda calls Bedrock, and the gateway routes tokens back to the right connection.
- **DynamoDB:** chats, templates and history, encrypted by default, with retention you control.
- **S3** again for uploaded images, which the streaming Lambda fetches at inference time.
- **Amazon Bedrock:** one API to the models, billed per input and output token. Baruffi states that Bedrock does not store prompts or use them to train models.

Deployment uses AWS SAM (CloudFormation underneath) driven by a single `deploy.sh` that takes a region and an admin email, deploys back end, front end and default templates, and creates the first user. CloudShell or Cloud9 work if you would rather not install Python, SAM, Node.js and jq locally.

## What does it cost?

The estimate in the talk, for us-east-1, 50 users, five uses a day, 500 input and 200 output tokens per request, with $16.51 of non-Bedrock services in every row:

- Claude 3 Haiku: $19.32 a month
- Claude 3 Sonnet or Claude 3.5 Sonnet: $50.26
- Claude 3 Opus: $185.26

He compares Haiku's total with a single person's $20-plus chat subscription. The caveat he gives himself is fair: prices change, regions differ, and Bedrock was not in the AWS pricing calculator at the time, so check the numbers for your own setup. The talk was recorded in August 2024, so the model line-up has moved on since.

## Who should watch

Platform teams asked to provide a sanctioned internal AI assistant, and anyone who wants a worked example of streaming LLM responses through API Gateway WebSockets. It is an AWS-centric talk by an AWS architect, so expect AWS services throughout.

## Related Conf42 talks

- Murali Mallina on [building a serverless GenAI platform](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform), the same event.
- Omer Farooq on [LLM SecOps](https://www.conf42.com/Platform_Engineering_2024_Omer_Farooq_llm_secops), for the security side of the same kind of app.
- Baruffi's earlier [tour of AWS networking](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu) at Conf42 Platform Engineering 2023.

[Watch Samuel Baruffi's talk](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock)

[Watch the talk on YouTube](https://youtu.be/ihTsMpOiwpU).

## Watch the talk

[Crafting a Secure and Scalable Generative AI Solution with AWS Serverless and Amazon Bedrock](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
