# Who Gave Your AI Agent a Credit Card?

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Sahithya B A](https://www.conf42.com/speaker_Sahithya_B_A) (Senior Software Engineer @ Zensar Technologies), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Sahithya_B_A_ai_agent_credit

## Abstract

AI agents can plan, reason, call tools, delegate tasks, and execute workflows autonomously. But every decision comes with a cost. A runaway agent loop, excessive retries, unnecessary LLM calls, or poorly coordinated multi-agent workflows can turn a promising AI application into an expensive infrastructure nightmare.

So, who is keeping track of what these autonomous agents are spending?

In this talk, we'll explore the hidden economics of agentic AI systems and the engineering challenges of controlling their costs. We'll examine how token consumption, model selection, context growth, tool execution, retries, and inter-agent communication contribute to unexpected spending.

We'll then dive into practical engineering patterns for building cost-aware AI systems, including:

- Setting token and execution budgets for individual agents.
- Implementing model routing based on task complexity.
- Preventing runaway loops and controlling unnecessary retries.
- Optimizing context management, caching, and tool calls.
- Tracking cost attribution across multi-agent workflows.
- Introducing budget-aware orchestration and execution guardrails.

Through architectural examples and practical scenarios, attendees will learn how to give AI agents autonomy without giving them an unlimited spending allowance.

Because building intelligent systems is impressive. Building intelligent systems that know when to stop spending is even better.

## How to cite this talk

Sahithya B A, "Who Gave Your AI Agent a Credit Card?", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Sahithya_B_A_ai_agent_credit
