# Put a security layer between your sales agent and your database

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/security-layer-between-agent-and-database

In short: Batandwa Mgutsi (BBD) at Conf42 Prompt Engineering 2024 on layered AI agents, a proxy-to-experts pattern and hallucination limits for side hustles.

Hiring people is the classic way to grow a side business, and most side hustlers can't afford it. At Conf42 Prompt Engineering 2024, [Batandwa Mgutsi](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents), junior software engineer at BBD, showed how to staff one with AI agents instead: layered agents with a security gate in the middle, a proxy agent that routes questions to experts, and a sober list of ways to keep hallucinations from costing you money.

## Why side hustles, and why agents?

He starts in South Africa, where multiple income streams are a way of life. He cites a 2021 consumer insights survey finding that 30% of middle-class adults run a side hustle, and the cost is burnout. The traditional fix, labour leverage, needs cash the business may not have in a bad month. Agents change the arithmetic. "We can scale our businesses to 150 people and only have one that is human," Batandwa Mgutsi said at Conf42 Prompt Engineering 2024.

His mental model is tidy. An LLM is a black box that turns a prompt into text. Feed one LLM's output into another and you have chaining, or layering. Wrap a chain in an identity, with a name, an email address and a phone number, and you have an agent that can talk to the outside world and to other agents. Several agents working towards one goal is an orchestration.

## How should you layer an agent?

From abstract to concrete. Overloading one prompt with every rule leads to confusion and hallucinations, so split the work. The top layer only needs to know which database holds the answer; the SQL is generated further down. That split also gives you a place for middleware.

The demos run on OAI, an orchestration platform he built for his own projects, though he points out LangGraph, Streamlit or plain Python do the job too. The first is a single-layer agent: Andy, a joke-prone salesperson for a small South African apple farm, on GPT-3.5 with a voice service attached.

The second is the one worth watching. Three layers on GPT-4o: a top layer that receives email (wired to Gmail, faked in the demo because delivery takes 15 minutes), a security layer that checks the sender against an allow list, and a data layer connected to SQL Server with customer and sales tables. An allow-listed sender asks who the customers are and gets real rows from the database. The same question from an unknown Gmail address gets a polite refusal because the sender isn't an authorised user. It is a prompt doing an access check, which should make you nervous for anything serious, but the shape (a dedicated layer that looks at each request in isolation) is the right one.

## What is the proxy-to-experts pattern?

Divide and conquer for agents. A main proxy agent is the single interface; behind it sit specialists, here a customer expert and a sales expert with their data hard-coded into the prompts for the demo. Ask about customers and the proxy fetches the list from the customer expert. In principle the proxy can front a hundred or a thousand experts.

The demo also hands him a live hallucination, which is more instructive than a clean run. Asked how many orders JJ Stores placed in 2024, the proxy replied that its training data stops at October 2023 and told him to check the CRM. Rephrased without the year, it routed to the sales expert and correctly answered four. He reads it as a prompt that should have said how to treat years.

## How do you stop agents losing you money?

He splits it into two levers. Lower the likelihood: pick a model suited to the task, use chain-of-thought and few-shot prompting, add RAG over your own documents (the refund policy page for refund questions), and tune parameters such as temperature. Then lower the impact, because you can never get the risk to zero: run hybrid human-and-agent workflows where the agent prepares a refund and a human clicks the button in the bank, and put observability such as LangSmith in front of the orchestration to catch hallucinations before they reach customers.

## Who should watch

Solo builders and small-business owners curious about agents, and anyone who wants an accessible picture of layering and routing before reaching for a framework. Experienced agent engineers will find the patterns familiar; the hallucination demo is the bit to keep.

## Related Conf42 talks

- [Hilik Paz](https://www.conf42.com/Prompt_Engineering_2024_Hilik_Paz_modelbased_input_validation) of Arato.ai on validating inputs before they reach the LLM, from the same event.
- [Piotr Zaniewski](https://www.conf42.com/Prompt_Engineering_2024_Piotr_Zaniewski_gptscript_automation_fabric) of Loft Labs on GPTScript and Fabric automation.
- [Parvin Gasimzade](https://www.conf42.com/Prompt_Engineering_2024_Parvin_Gasimzade_ethical_ai_bias) of Amazon on prompting against bias and hallucination.

[Watch the talk on YouTube](https://youtu.be/2iBv8LBfHo0).

## Watch the talk

[AI Orchestration: Getting Super Agents to Complete a Mission](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
