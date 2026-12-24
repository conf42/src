# Agentic AI in layers, and why autonomy should be a dial

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/agentic-ai-layers-and-graduated-autonomy

In short: Google DeepMind ML engineer Naman Goyal at Conf42 Machine Learning 2025 maps agentic AI: planning, memory, tools, ReAct vs plan-and-execute, graduated autonomy.

An agent that asks permission for every step is safe and useless; one that never asks is useful until it isn't. Naman Goyal, a machine learning engineer at Google DeepMind, gave a research-level map of agentic AI at [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025), and the idea most worth taking home is that autonomy should be a context-sensitive dial, set by risk and reversibility, rather than a single switch.

This is a survey talk. No code, no demo; instead a structured tour of the technical foundations, the two dominant operating frameworks, the research frontiers and the ethics, with figures drawn from published studies.

## From text generators to goal-driven systems

Goyal traces the arc in three steps. Early LLMs like the first GPT-3 were powerful but reactive: prompt in, text out. Then came deeper contextual understanding, still inside the input-output paradigm. Now there are systems you give an objective and they work out the steps, coordinating across tools, platforms and APIs with minimal human guidance.

## Four layers that make agency possible

He stacks the foundations bottom up:

- **Hierarchical planning:** break goals into sub-goals, tasks and operational steps, sometimes with recursive refinement. He cites studies where this beats flat planning on complex tasks, with success rates around 45% higher.
- **Long-term memory:** episodic memory for events, semantic knowledge bases for concepts and working memory for the current context, to get past the context window. Explicit semantic knowledge has shown accuracy gains of up to 37% on some domain tasks.
- **Tool integration:** web search, code execution, document analysis and other software. Tool-using implementations reached nearly three times the success rate on complex information-gathering tasks.
- **Decision autonomy:** on top, the agent decides when and how to use the layers below.

## ReAct or plan-and-execute: it depends on the weather

ReAct, formalised around late 2022, runs tight loops of observe, reason, act and observe again. It shines in dynamic environments and on multi-hop information gathering; Goyal cites 31% higher completion rates on benchmarks such as HotpotQA and WebShop, and better error recovery because feedback arrives immediately.

Plan-and-execute writes a detailed plan first and executes it methodically, replanning only when something big goes wrong. It suits stable, structured environments and avoids the overhead of constant reasoning; he cites stakeholder ratings about 24% higher on consistency in domains like urban planning. His conclusion: neither wins everywhere, hybrids are emerging, and choosing the framework for the context matters.

## Autonomy as a graduated framework

The levels run from suggest-only, where a human approves every step, through supervised operation with verification at key points, to bounded independence inside predefined safety parameters, and finally near-full autonomy where humans set goals and handle major exceptions. The right level depends on task risk, reversibility of actions, the agent's confidence and domain sensitivity. He reports studies where such context-sensitive boundaries cut unnecessary human interventions by as much as 64% while maintaining safety. For anyone shipping agents, that is the slide to screenshot.

## The frontiers

Multi-agent systems assign roles, as MetaGPT does with product manager, architect and programmer; experiments with AutoGen found structured agent-to-agent communication improved completion by about 37% over centralised approaches. Embodied agents connect LLM reasoning to robots through vision-language-action models, with systems like RT-1 and RT-2 following natural-language instructions. Continual learning needs to avoid catastrophic forgetting, and he cites 24 to 38% higher success after repeated interaction cycles. Meta-learning aims at agents that pick their own learning strategies and might need 40 to 65% fewer examples for new tasks.

## Ethics is a design input

The last section groups risks into alignment (value drift, purpose validation), control (kill switches, behaviour boundaries, human-AI protocols), societal impact (displacement, equitable access) and accountability (decision audit trails, recourse). He argues for value-sensitive design throughout the lifecycle, and notes that ethics and governance research still trails capability work.

## Who should watch

Engineers and product leads who want a structured mental model of agent architectures before choosing a framework, and researchers looking for an overview with pointers. Treat the percentages as figures from the studies he cites, each in its own setting, not as general guarantees.

## Related Conf42 talks

- [Autonomy with guardrails: operating agentic automation in high-risk production systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_Ajay_Athitya_Ramanathan_autonomy_guardrails_operating), Ajay Athitya Ramanathan (FourthSquare), Conf42 SRE 2026
- [Prompt engineering for agentic safety assurance in physical AI](https://www.conf42.com/Prompt_Engineering_2026_Vraj_Patel_safety_physical_assurance), Vraj Patel (Apptronik), Conf42 Prompt Engineering 2026
- [Agentic automation: how it will change business process operations](https://www.conf42.com/Large_Language_Models_LLMs_2025_Manish_Ballal_automation_process_operations), Manish Ballal (AWS), Conf42 Large Language Models 2025

[Watch Naman Goyal's talk](https://www.conf42.com/Machine_Learning_2025_Naman_Goyal_generation_text_agentic)

[Watch the talk on YouTube](https://youtu.be/JX-AgMgs1GQ).

## Watch the talk

[Beyond Text Generation: The Rise of Agentic AI and Its Transformative Potential](https://www.conf42.com/Machine_Learning_2025_Naman_Goyal_generation_text_agentic) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
