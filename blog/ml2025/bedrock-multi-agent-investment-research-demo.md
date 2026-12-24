# Amazon Bedrock Agents in practice, a 43-step multi-agent research run

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/bedrock-multi-agent-investment-research-demo

In short: AWS principal architect Samuel Baruffi at Conf42 Machine Learning 2025 shows Amazon Bedrock Agents and a supervisor-led multi-agent investment research demo.

One API call, three minutes, 43 traced steps across four agents: that's what a single investment research question cost in Samuel Baruffi's demo. Baruffi, a principal global solutions architect at AWS, used his [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) talk to explain what Amazon Bedrock Agents manages for you and to walk through a supervisor agent orchestrating specialists over a 10-K, web news and live stock data.

This is a product talk about AWS services, presented by AWS. The architecture patterns transfer to any stack, and the trace walkthrough is the most useful part even if you never touch Bedrock.

## What he means by agent

Baruffi pins the term down: autonomous systems that reason, plan and complete multi-step tasks on behalf of humans. They break an objective into tasks (planning), use tools and knowledge to do them (actions), and watch the results to update the plan until the goal is met (reasoning). His example: instead of checking whether a meeting room is free, an agent checks everyone's calendar, sends invites, monitors replies and follows up with key people who decline.

He quotes Gartner predictions that 33% of enterprise software applications will include agentic AI by 2028, up from under 1% in 2024, and that 15% of day-to-day work decisions will be made autonomously by then. The evolution he sketches goes from simple assistants, to deterministic flows with a router, to single autonomous agents with several tools, to teams of expert agents acting as virtual workers.

## Where Bedrock Agents sits in the AWS stack

The AWS generative AI stack has three layers: infrastructure (SageMaker AI, NVIDIA GPUs, AWS Trainium and Inferentia), Amazon Bedrock as the building blocks, and Amazon Q as the application layer for business users and developers. Bedrock offers serverless access to Amazon and third-party models priced on input and output tokens, plus knowledge bases for managed RAG, data automation for PDFs, guardrails, evaluations including LLM-as-a-judge, prompt caching, intelligent prompt routing and cross-region inference.

Bedrock Agents is the fully managed option for building and deploying agents. Alongside it AWS offers Q agents for productivity and the do-it-yourself route with open source frameworks on Lambda and Step Functions.

## The production problems a managed service targets

Baruffi lists what customers struggle with when moving from proof of concept to production: a fast-changing framework ecosystem, the operational complexity of orchestrating and scaling multiple agents, entitlements so data isn't shared too widely, governance and compliance, and above all observability, meaning tracing every step and running evaluations. His pitch is that the managed service takes on the heavy lifting, while being honest that "You still need to put a lot of work".

Agents get action groups to call your APIs, knowledge base access, a sandboxed code interpreter, managed memory and sessions, guardrails and step-level traces. Multi-agent collaboration, released late in 2024, lets a supervisor delegate to collaborator agents with built-in intent classification for handoffs. Inline agents can also act as MCP clients, treating MCP servers as action groups.

## The demo: a supervisor and three specialists

The Investment Research Assistant supervises three agents. A financial news agent has a web search API and a knowledge base of Amazon's 10-K and 10-Q filings, prepared with Bedrock Data Automation and embedded into an OpenSearch Serverless index. A quantitative analysis agent calls a Yahoo Finance API for prices and ranges. A summariser condenses findings for the supervisor.

The prompt asks for growth opportunities from the latest 10-K, related news, competitors in each area, analyst price ranges for the next 12 months and the past 30 days of price movement. The trace shows the supervisor writing its plan, handing off to the news agent, which searches the knowledge base, then the web for growth initiatives and analyst targets, before reporting back; then the quant agent pulls stock data and recent volatility; then the supervisor synthesises. Step 43 is the final answer, covering AI, AWS, healthcare and Project Kuiper with competitors and analyst ranges.

## Who should watch

Teams on AWS evaluating managed agents versus rolling their own, and anyone who wants to see what a real multi-agent trace looks like step by step. If you are cloud-agnostic, watch for the trace and the production checklist and skip the service tour.

## Related Conf42 talks

- [Engineering production-grade multi-agent systems in the cloud](https://www.conf42.com/Cloud_Native_2026_Sandeep_Mannapur_ai_agents_workflows), Sandeep Mannapur (ServiceNow), Conf42 Cloud Native 2026
- [The retry storm that ate my budget: hidden cost loops in agentic AI](https://www.conf42.com/AI_Agents_2026_Yamini_Rathamsetty_Karthik_Akula_cost_loops_tokens), Yamini Rathamsetty (AWS), Conf42 AI Agents 2026
- [Vectoring into the future: AWS-empowered RAG systems for LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag), Samuel Baruffi (AWS), Conf42 Large Language Models 2024

[Watch Samuel Baruffi's talk](https://www.conf42.com/Machine_Learning_2025_Samuel_Baruffi_chatbots_bedrock_enterprise)

[Watch the talk on YouTube](https://youtu.be/w-pyY7sLVLM).

## Watch the talk

[Beyond Chatbots: How Amazon Bedrock Agents Drive Enterprise AI](https://www.conf42.com/Machine_Learning_2025_Samuel_Baruffi_chatbots_bedrock_enterprise) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
