# When one agent chain runs out of context, hire a manager agent

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/hierarchical-agents-manager-worker-pattern

In short: Aleksandr Khramogin of LogicBoost at Conf42 LLMs 2025 on manager-worker agent hierarchies, structured messages, context budgets and failure recovery.

A single agent, or a neat chain of them, works until the task needs more specialities than one context window can hold. At Conf42 Large Language Models 2025, Aleksandr Khramogin, AI engineer at LogicBoost, laid out the hierarchical alternative: manager agents that only plan and coordinate, narrow worker agents that execute, and explicit rules for messages, context and failure, built with tools such as LangChain and CrewAI.

## Why sequential agents hit a wall

Khramogin lists the failure modes of linear chains, and they'll sound familiar to anyone who has stuffed one prompt too many. Context windows saturate, forcing a trade between focus and completeness. Generalist agents are mediocre at specialised subtasks. Performance degrades as complexity grows, any failed link breaks the chain, and work that could run in parallel runs in a line. He reported that in their benchmarks, sequential approaches lost 40 to 60% of their performance when task complexity doubled.

He is also fair about the alternatives. Centralised control is simple but a bottleneck, decentralised swarms are resilient but inconsistent, pipelines suit standard workflows but not open-ended decomposition, and fixed role-based teams are good for collaborative work like content creation. Hierarchies are his pick specifically for complex decomposition.

## Managers that refuse to do the work

The architecture borrows from org charts. Manager agents at the top analyse the task, decompose it, assign subtasks, manage dependencies and integrate results. Worker agents in the middle each get a narrow system prompt for one domain: research, writing, code, data analysis, reasoning, verification. Tool agents at the bottom talk to APIs and databases. The key design rule is that the manager never tries to solve the problem itself, only to split and coordinate it. It's the one manager everyone wants.

## Messages and context are the real engineering

Two sections carry most of the practical value. First, inter-agent communication: five message types (task assignment, status update, dependency request, verification request, integration summary), each with an explicit schema, standard metadata and declared dependencies. He reported that structured protocols cut error rates by 60 to 70% versus unstructured messages in their testing.

Second, context management, which he calls the hardest part. The three enemies are flooding (too much irrelevant context), starvation (missing what's needed) and fragmentation (related facts spread across agents). His four countermeasures: summarise at each level so managers see summaries and workers see detail, share on a need-to-know basis, push reference material into a vector store for retrieval, and keep a shared memory that agents query selectively.

## Design for failure, and know the break-even

Hierarchies fail in new ways: workers fail tasks, dependencies get mismanaged, instructions lose meaning between layers, and context or API rate limits run out. Khramogin's answer is recovery that adapts to the failure type instead of blindly retrying; he said this recovers 83% of failures without a human in their production systems.

The honest bit is the cost curve. For a task with one to three subtasks, a sequential chain is cheaper and faster. He put the crossover at roughly five to eight subtasks, past which the hierarchy wins on errors, time and cost. His worked example is a project-planning system where a manager splits a high-level objective, a marketing campaign for a Q3 product launch, into work streams for research, task breakdown, resourcing, timelines and documentation.

## Where to start

His roadmap: begin with one manager and two or three well-defined workers, add structured messages and dependency handling, then failure recovery, then tune context and tokens. Use a strong reasoning model for managers and cheaper models for routine workers, plus structured logging and semantic checks on output quality, not just uptime. Treat the specific percentages as the speaker's own measurements; the patterns stand on their own.

## Who should watch

Engineers whose single-agent prototype is getting stuck on long, multi-skill tasks. If your agent does one thing well, this talk mostly tells you to leave it alone.

## Related Conf42 talks

- [Orchestrating AI Agents with Pattern Matching](https://www.conf42.com/AI_Agents_2026_Michael_Haim_orchestration_patterns_determinism) by Michael Haim (Zindell Technologies) at Conf42 AI Agents 2026.
- [AI Orchestration: Getting Super Agents to Complete a Mission](https://www.conf42.com/Prompt_Engineering_2024_Batandwa_Mgutsi_ai_orchestration_superagents) by Batandwa Mgutsi (BBD) at Conf42 Prompt Engineering 2024.
- [From Agents to Systems: Orchestration, Recovery, and Economics](https://www.conf42.com/MLOps_2026_Rajesh_Gupta_agents_orchestration_economics) by Rajesh Gupta (Skan AI) at Conf42 MLOps 2026.

[Watch Aleksandr Khramogin's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Aleksandr_Khramogin_sequential_agents_hierarchical)

[Watch the talk on YouTube](https://youtu.be/-VIsJfPngh8).

## Watch the talk

[Beyond Sequential Agents: Orchestrating Hierarchical LLM-Based Agents for Complex Task Decomposition](https://www.conf42.com/Large_Language_Models_LLMs_2025_Aleksandr_Khramogin_sequential_agents_hierarchical) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
