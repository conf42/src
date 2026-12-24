# Let an LLM do the first pass of your Well-Architected review

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/well-architected-reviews-with-bedrock-rag

In short: Shoeb Bustani of AWS at Conf42 LLMs 2025 demos a Bedrock RAG sample that reads your architecture doc and drafts a Well-Architected review.

Anyone who has sat through an AWS Well-Architected review knows the drill: six pillars, a long list of questions, and a reviewer who has to read your 40-page design doc first. At Conf42 Large Language Models 2025, Shoeb Bustani, Senior Solutions Architect at AWS, showed a sample application that does that first read for you. You upload the architecture document, and Amazon Bedrock with Anthropic's Claude drafts answers to the framework questions, with recommendations, risks and citations back to the official documentation.

This is an AWS talk about an AWS sample built on AWS services. The design choices behind it transfer well beyond the console, though.

## Why reviews stop scaling

Bustani sets up the problem quickly. The Well-Architected Framework has six pillars (operational excellence, security, reliability, performance efficiency, cost optimization, sustainability) plus lenses for specific domains such as data analytics or financial services, and you can define custom lenses for your own standards. As cloud footprints grow, manual reviews become slow and resource-hungry, different teams apply the principles inconsistently, and new services keep shifting what best practice means. A review is meant to be a continuous activity, which is exactly what humans with calendars are bad at.

## Prompting alone isn't enough, so it's RAG

The obvious first idea is to turn every framework question into a prompt and loop through them. Bustani walks through zero-shot, few-shot and chain-of-thought prompting and then explains why that falls short: limited context, poor memory, and no access to the actual framework documentation. So the sample uses retrieval-augmented generation. The Well-Architected documentation is downloaded from the public AWS site, chunked, embedded and stored in a Bedrock knowledge base backed by OpenSearch Serverless. For each question, relevant passages are retrieved and ranked, then combined with the content of your uploaded document in the prompt.

## Quick mode for authors, deep mode for reviewers

The demo used a fictitious payment-processing solution with a 37-page architecture document. The app offers two analysis types. Quick mode bundles all questions for a pillar into one prompt, which Bustani pitches as a way for an architect to mark their own homework before facing an architecture review board. Deep mode answers each question separately and integrates with the AWS Well-Architected Tool: it creates a workload, ticks the best-practice choices the model thinks apply, fills in the notes and saves a milestone. The tool then computes risks from those choices, giving the human reviewers a baseline to start from rather than a blank form.

A detail worth stealing: when the document lacks the information to answer a question, the prompts make the model say so instead of guessing. Every review starts with a generated solution summary, and a chat panel lets you ask follow-up questions against either the summary or the full document. In the demo, a question about EC2 instance types failed against the summary and succeeded against the document, which is a nice live example of why grounding matters.

## The plumbing

The whole stack deploys with AWS CDK: a Streamlit front end on EC2 behind an Application Load Balancer and CloudFront with WAF rules, Cognito for users, S3 for uploads, SQS to trigger a Lambda that starts a Step Functions workflow, Textract to extract document text, and DynamoDB for run state. Bustani points to a blog post he co-authored and the code in the AWS samples repository.

## Who should watch

Cloud architects and platform teams who run Well-Architected reviews at scale, and anyone building a RAG system that has to answer a fixed questionnaire against a long document. The architecture walkthrough at the end is the most reusable part.

## Related Conf42 talks

- [Operational excellence for your LLMs using Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational) by Suraj Muraleedharan at Conf42 Large Language Models 2024.
- [Measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) by Ofer Mendelevitch at Conf42 Large Language Models 2024.
- [Beyond Chatbots: How Amazon Bedrock Agents Drive Enterprise AI](https://www.conf42.com/Machine_Learning_2025_Samuel_Baruffi_chatbots_bedrock_enterprise) by Samuel Baruffi at Conf42 Machine Learning 2025.

[Watch Shoeb Bustani's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Shoeb_Bustani_aws_reviews_architecture) or the [YouTube recording](https://youtu.be/Dzl9ipXv2g0).

## Watch the talk

[Accelerate AWS Well-Architected reviews with Generative AI](https://www.conf42.com/Large_Language_Models_LLMs_2025_Shoeb_Bustani_aws_reviews_architecture) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
