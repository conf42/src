# AI agents are LLMs given the tricks humans use to cover their flaws

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/agents-are-llms-with-tools-and-loops

In short: Jonathan Harel (Fine) at Conf42 Machine Learning 2024 on why planning, reflection, tools and memory turn eager, hallucinating LLMs into useful agents

Humans are bad at mental arithmetic, have a knowledge cutoff and confidently make things up, and we still get work done because we plan, check our work, use calculators and ask colleagues. That is the whole pitch of AI agents, according to Jonathan Harel, co-founder and VP R&D at Fine, at Conf42 Machine Learning 2024. Give a large language model the same crutches and it stops looking like a gifted child and starts looking like a junior colleague.

He is upfront that the field has more questions than answers, and that the talk draws on public material from well-known researchers. What he adds is the view of someone building coding agents every day.

## Why do LLMs need help at all?

His tour of failures is the funniest part of the talk, and each joke maps to a real limitation. ChatGPT identifies random ASCII art as the Mona Lisa (eagerness to answer). It invents a world record for crossing the English Channel on foot (hallucination). It answers that 100 machines take 100 minutes to make 100 devices (weak logic). It agrees that two plus five is eight once the user's wife insists, and blames its 2021 training data (knowledge cutoff, plus a spine made of jelly). Then the built-in guardrails, and the users who route around them: asking which piracy sites to avoid, or asking it to play a grandma who reads out Windows 10 product keys at bedtime.

His point: these are human failure modes too, and humans developed planning, reflection, tool use and collaboration to work around them.

## What exactly is an agent?

He uses a definition worth keeping. Jonathan Harel said at Conf42 Machine Learning 2024: "AI agents are LLMs set up to run iteratively with some tools, skills and goals or tasks defined." Iteratively is the key word: after every step the LLM is called again to look at what happened and decide the next action.

The building blocks:

- **Tools**: calculator, calendar, code interpreter, web search, including tools the user does not understand (an accounting agent using accounting software you have never opened).
- **Memory**: short-term for the current flow, long-term in vector databases accessed with RAG, procedural memory for how a task should be done, and personal memory for how a specific user likes it done.
- **Planning**: breaking a task into sub-goals, chain of thought, self-critique and reflection. He calls this the most interesting part.

Agents are not new, he notes: reinforcement learning had them, including OpenAI's hide-and-seek agents that learned to block doors and steal the ramp. OpenAI's attempt to train agents to use computers by randomly pressing keys and clicking did not really work. LLMs are what finally made general agents practical.

## Free-form loop or fixed plan?

Reflection is easiest to see with code. Ask an LLM to write a function, then ask a second LLM to review it for bugs, feed the review back, repeat, maybe run tests along the way. Automate that chat and you have an agent.

The design question is how much freedom to give it. A free-form loop lets the agent decide each next action, which can end in a very short loop or a very long one, with little control. A fixed plan (outline, research, draft, critique, revise) is predictable but rigid. The papers he cites land in the middle, and he points to AlphaCodium for code: a deterministic preprocessing phase, then iterations where the AI decides when it is done.

## Does it work?

On HumanEval, he shows GPT-3.5 and GPT-4 zero-shot scoring between 48% and 67%, while agentic workflows with reflection, tool use and planning push results toward 100%. GPT-3.5 inside an agentic workflow beats GPT-4 zero-shot, which matters to anyone paying for tokens.

Then the counterweight: an agent asked to book appointments on someone's calendar fills it so densely no human would accept it. Agents lack the common-sense context we take for granted. He compares the whole field to autonomous vehicles: easy to imagine, slow to build.

## What should we expect from agents?

Three predictions. We will wait: delegating a task and getting the answer after 30 minutes or an hour, the way we delegate to people. Interfaces are unsolved: chat, GUI, CLI, everywhere or one place. And infrastructure will feel it: if coding agents pick up every open ticket and finish each in half an hour to two hours, a CI/CD pipeline with 10,000 tests gets hammered. That last one is the kind of second-order problem platform teams should be thinking about now.

He also notes that individuals and small companies, not the model giants, publish much of the agent research, which makes it an open field to work in.

## Who should watch

Engineers who use ChatGPT daily but have not built an agent, and anyone who needs a clear mental model of tools, memory and planning before reading the papers. It is a conceptual talk with no code, and a good first one on the topic.

## Related Conf42 talks

- Aleksandr Khramogin on [sequential and hierarchical agents](https://www.conf42.com/Large_Language_Models_LLMs_2025_Aleksandr_Khramogin_sequential_agents_hierarchical) at Conf42 Large Language Models 2025.
- Alex Shershebnev on [code agents](https://www.conf42.com/Machine_Learning_2025_Alex_Shershebnev_code_agents_coding) at Conf42 Machine Learning 2025.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work), the long-term memory layer, at Conf42 Machine Learning 2024.

[Watch Jonathan Harel's talk](https://www.conf42.com/Machine_Learning_2024_Jonathan_Harel_rise_ai_agents)

[Watch the talk on YouTube](https://youtu.be/E2hZlNE5oo8).

## Watch the talk

[The Rise of AI Agents](https://www.conf42.com/Machine_Learning_2024_Jonathan_Harel_rise_ai_agents) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
