# One feedback app, four Bedrock upgrades, and the chunking fix

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/bedrock-feedback-bot-rag-agents-flows

In short: Sandeep Kumar P of AntStack at Conf42 LLMs 2025 grows an internal peer-feedback app from one prompt to RAG, an agent and Bedrock flows.

Ask engineers to rate their peers from one to ten and everyone gets a ten. At Conf42 Large Language Models 2025, Sandeep Kumar P, Principal Solutions Architect at AntStack and an AWS Community Builder, used that very human problem to walk through four stages of adding AI to one internal app on Amazon Bedrock: a prompt, a knowledge base, an agent, and a multi-step flow.

It's a practical, console-level tour. If the words RAG, embeddings and agents feel overloaded, this is the talk that explains them with one running example.

## Stage one: let the model do the rating

AntStack had built a feedback app so project managers on different sprint schedules could collect peer feedback in one place. The data was centralised, but the scores were useless. So the team asked a model to read the written feedback and rate it on three categories (productivity, positive energy and reliability) from one to five.

They used the Bedrock chat playground to try the same prompt across models side by side, with latency and token counts shown so cost is visible early. Then came consistency, via plain prompt-engineering rules: give the model a role (an evaluator), describe the action with positive and negative cases (unrelated comments score minus one), define the variables, and fix a JSON output format. Bedrock's prompt builder let them test variants, and one demo makes the point well: changing a single line from lenient to strict visibly shifts the scores from the same model.

## Stage two: a knowledge base, and the chunking surprise

After about three months they had roughly 500 pieces of feedback, so they pointed a Bedrock knowledge base at an S3 bucket of it. Sandeep explains vectors, dimensions, indexes and embeddings with a fruit example, then walks the setup: default parser, Titan embeddings, OpenSearch Serverless via quick create, hybrid search.

The lesson worth the price of admission is chunking. With default chunking, asking for one person's feedback returned a summary of everyone's. Switching to no chunking, with one file per person so each file became a single chunk, and retrieving one source chunk per query fixed it. Your chunking strategy is a data model decision, not a default.

## Stage three: an agent as the bouncer

The chatbot let anyone ask about anyone. The fix was a Bedrock agent whose instructions extract the requester's email and whether the question is about themselves or someone else, then call an action group: a Lambda function that checks an admin list. Admins may query others (useful for mentors preparing a session); regular users get a polite refusal. With that guard in place, the bot went out to everyone so people could ask about their own feedback any time.

## Stage four: divide and conquer with flows

The ambitious version answers "how can I improve my career?" by combining feedback, skill sheets, current role and next-role expectations. Rather than one giant prompt, he built it as a Bedrock flow, a step-function-like map of prompts, Lambdas, conditions and knowledge base calls: identify intent, check the role, end early if unauthorised, classify the question, query the knowledge base, enrich with role and skills data, then summarise. Splitting it up also means a small, cheap model can do the classification step instead of a large one.

On cost, he notes that knowledge bases and agents carry no separate charge; you pay for tokens and the underlying resources such as the vector store and Lambdas. On effort, he said rebuilding the whole thing takes him under 30 minutes, and his first attempt with flows took under two hours.

## Who should watch

Developers on AWS who want to see the Bedrock building blocks in one coherent story, and anyone who needs a clear explanation of RAG for their team. It's an AWS-specific walkthrough; the chunking and authorisation lessons apply anywhere.

## Related Conf42 talks

- [Operational excellence for your LLMs using Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational) by Suraj Muraleedharan (AWS) at Conf42 LLMs 2024.
- [Vectoring Into The Future: AWS Empowered RAG Systems for LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) by Samuel Baruffi (AWS) at Conf42 LLMs 2024.
- [Vector Embeddings and RAG Demystified](https://www.conf42.com/Machine_Learning_2025_Veliswa_Boya_rag_embeddings_vector) by Veliswa Boya (AWS) at Conf42 Machine Learning 2025.

[Watch Sandeep Kumar P's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Sandeep_Kumar_P_data_insights_amazon)

[Watch the talk on YouTube](https://youtu.be/El7svovB8sY).

## Watch the talk

[LamRAG : From Data to Constructive Insights using Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2025_Sandeep_Kumar_P_data_insights_amazon) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
