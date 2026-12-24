# A ReAct agent in Python with LangGraph, Granite and three tools

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/react-agent-in-python-with-langgraph-and-granite

In short: Anna Gutowska of IBM at Conf42 Python 2025 on what AI agents add to LLMs, then a live LangGraph ReAct agent on Granite 3.1 with three tools.

Ask an LLM today's date and it can't tell you; give it a tool and it can. At Conf42 Python 2025, [Anna Gutowska](https://www.conf42.com/Python_2025_Anna_Gutowska_ai_agents_customizing), a data scientist in developer advocacy at IBM, used that gap to explain what an AI agent actually adds to a model, then built one live: a ReAct agent in LangGraph on IBM's Granite 3.1 8B Instruct, with tools for weather, YouTube search and online shopping.

It is an introduction with a working demo, and since the speaker works at IBM, the demo runs on watsonx.ai. The LangChain and LangGraph parts carry over to other model providers.

## Agents are LLMs that plan, call tools and check themselves

Gutowska's definition: a system that autonomously performs tasks for a user by designing its own workflow and using available tools. She breaks it into three stages. Goal initialisation and planning: extract the main goal from the query and split it into subtasks. Tool calling: fill the gaps in the model's training data with external datasets, web search, APIs or even other agents, updating the plan as results come in. Learning and reflection: feedback from other agents or a human in the loop, plus a store of past solutions so the same mistakes aren't repeated.

Her running example is mundane on purpose. "How many vacation days do I have left?" An LLM alone either hallucinates or admits it can't know. The same LLM with a tool that queries an HR database answers correctly. Nothing about the model changed; the system around it did.

## ReAct, not the JavaScript one

The reasoning pattern she uses is ReAct, short for reasoning and action, and "not to be confused with the JS framework", as she has learned once before. The agent extracts subtasks, picks tools, executes, then judges whether the output is good enough and loops if not. She also covers multi-agent systems: centralised designs are easy to coordinate but fail if the central unit fails; decentralised ones are robust but harder to coordinate. Either way, more agents means more chances of malfunction, infinite feedback loops and unpredictable behaviour, so she recommends ways to interrupt the system, human supervision and thorough testing before trusting agents with anything sensitive.

## The demo: tool binding versus a real agent

The notebook (published on GitHub and IBM.com) sets up watsonx.ai credentials, loads Granite 3.1 8B Instruct through LangChain's ChatWatsonx wrapper with temperature set to zero to limit hallucination, and defines three tools: OpenWeatherMap, YouTube search and Ionic, an e-commerce search tool.

The useful moment comes before the agent exists. With only `bind_tools`, asking for YouTube videos about Greece makes the model pick the right tool and extract "Greece" as the argument, but no tool actually runs and no answer comes back. Then `create_react_agent` from LangGraph wraps the same model and tools, and the message trace shows the human message, the AI's tool choice, the tool message with real results, and a synthesised answer with video titles and links. That contrast is the cleanest explanation of the difference between tool calling and an agent you'll find in half an hour.

Two more queries test tool selection: the weather in Athens, which comes back with temperature, wind, humidity and cloud cover, and suitcases under 10,000 cents. That last one is a gotcha worth remembering: Ionic prices are in US cents, so 10,000 means 100 dollars.

## Who should watch

Python developers who have used an LLM API and want to see the step from a model that merely suggests a function call to a system that runs it and answers. People already shipping LangGraph agents will find it basic.

## Related Conf42 talks

- [Building a Production-Ready Voice AI Agent with LangGraph, RAG and Evaluation](https://www.conf42.com/MLOps_2026_Arjun_Thakur_voice_langgraph_rag) by Arjun Thakur at Conf42 MLOps 2026, LangGraph taken to production.
- [From 150K to 22K Tokens: Context Engineering for MCP Tool-Calling](https://www.conf42.com/Prompt_Engineering_2026_Nishant_Kumar_Thakur_Sonam_Raj_mcp_tokens_context) by Nishant Kumar Thakur and Sonam Raj at Conf42 Prompt Engineering 2026, on what happens when the tool list gets long.
- [Beyond Chatbots: How Amazon Bedrock Agents Drive Enterprise AI](https://www.conf42.com/Machine_Learning_2025_Samuel_Baruffi_chatbots_bedrock_enterprise) by Samuel Baruffi of AWS at Conf42 Machine Learning 2025, the managed-service take.

[Watch Anna Gutowska's talk](https://www.conf42.com/Python_2025_Anna_Gutowska_ai_agents_customizing) or the [YouTube recording](https://youtu.be/NQl2tRTrY1Y).

## Watch the talk

[AI Agents: Customizing AI to Your Needs](https://www.conf42.com/Python_2025_Anna_Gutowska_ai_agents_customizing) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
