# Build a coding agent in four steps, from ReAct loop to agent team

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/build-a-coding-agent-react-to-mcp

In short: Zencoder's Alex Shershebnev at Conf42 Machine Learning 2025 live-codes coding agents, from a ReAct prompt to MCP tools and a LangGraph agent team.

The quickest way to stop being mystified by AI coding agents is to build a bad one, then a less bad one. Alex Shershebnev, ML and DevOps lead at Zencoder, did exactly that live at [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025): a plain LLM call, then a ReAct loop with three hand-written tools, then MCP servers, then a four-agent LangGraph team, before showing Zencoder's own agent solving a Jira ticket.

The first three quarters are vendor-neutral and come with a public notebook repository. The last part is a demo of Zencoder's IDE plugin, and he says so.

## Benchmarks are single files; work is not

Shershebnev starts with the headlines that AI will replace mid-level engineers, and with new models beating each other on coding benchmarks. His caution: many benchmarks ask a model to write a function or class for a task, a single-file change. Real work spans many files and sometimes several repositories, so benchmark gains don't transfer one to one.

He also cites a study from about ten years ago finding developers spend around 70% of their time understanding code, requirements and tasks rather than writing code. Agent design patterns line up with that: tool use, planning, reflection and multi-agent collaboration. His analogy is a Roomba, which needs brushes and wheels as well as software to clean a room.

## Step one and two: an LLM, then a loop

The baseline is GPT-4.1 with no tools. Asked for Google's response time, the packages installed locally, or what's new in Python 3.14, it offers commands to run and stale knowledge, because it lives in the cloud with a training cut-off.

Then comes ReAct (reason and act) in a single system prompt: thought, action, pause, observation, answer, with three actions available, ping, bash and a basic web search, plus an example session (how many islands make up Madeira). A short loop parses actions from the model output, runs them and feeds results back. Now it pings google.com, runs pip list and summarises the Python 3.14 release notes. One prompt turned a knowledge base into something that acts.

## Step three: let MCP describe the tools

Hand-defining every action does not scale; imagine one per git subcommand. So he switches to the Model Context Protocol, introduced by Anthropic at the end of November 2024: a JSON-RPC protocol where MCP servers wrap tools and clients like an LLM app or IDE discover their names, descriptions and input schemas. A bash server in Python takes about three lines with the FastMCP class and a decorator.

With Claude 3.7 Sonnet as the model and a JSON config listing four servers, a filesystem server from npm, Brave web search in Docker, a fetch server as a Python package and his bash server, the agent searches the web for release notes and writes a hello-world file to disk. MCP registries already list servers for tools like Grafana and Jira.

## Step four: a supervisor and three virtual engineers

The final notebook uses LangChain and LangGraph to build a hierarchy: a supervisor (think product manager) that routes work to front-end, back-end and DevOps agents, each a ReAct agent with shell, Brave search, filesystem and a human tool for asking the client questions. Subordinates only talk through the supervisor. He notes that in real life you would give each agent different tools, Prometheus or Datadog for the DevOps agent, Figma for the front-end one.

The task: a conference website with an intro page, a talk submission page and a page listing submissions, a React front end, a back-end API, Postgres storage, and Docker Compose. On camera, the agents check installed tools, scaffold directories, run npm installs and start writing code.

## The vendor part

Zencoder ships as a plugin for VS Code and JetBrains IDEs. In the demo it pulls a Jira ticket that needs changes across Python, Go and TypeScript, analyses the repository, creates a branch, commits through a Git MCP server and posts to Slack when finished.

His view of the future is developers as reviewers and managers of virtual junior developers, offloading documentation and tests while keeping enough understanding to debug mission-critical code. Or, as he jokes, finally becoming the goose farmer you always wanted to be.

## Who should watch

Developers who use coding assistants but have never looked under the hood, and anyone who wants a gentle, code-first explanation of ReAct, MCP and multi-agent graphs. If you already run LangGraph in production, the early stages will feel familiar.

## Related Conf42 talks

- [Your AI has too much access: deterministic authorization for coding agents](https://www.conf42.com/Large_Language_Models_LLMs_2026_Sohan_Maheshwar_deterministic_authorization_agents), Sohan Maheshwar (AuthZed), Conf42 Large Language Models 2026
- [From 150K to 22K tokens: context engineering for MCP tool-calling](https://www.conf42.com/Prompt_Engineering_2026_Nishant_Kumar_Thakur_Sonam_Raj_mcp_tokens_context), Nishant Kumar Thakur (Adobe), Conf42 Prompt Engineering 2026
- [Implementing agentic AI solutions in Python from scratch](https://www.conf42.com/Python_2025_Craig_West_agentic_ai_django), Craig West, Conf42 Python 2025

[Watch Alex Shershebnev's talk](https://www.conf42.com/Machine_Learning_2025_Alex_Shershebnev_code_agents_coding)

[Watch the talk on YouTube](https://youtu.be/Pste7lY3oCI).

## Watch the talk

[AI Coding Agents and how to code them](https://www.conf42.com/Machine_Learning_2025_Alex_Shershebnev_code_agents_coding) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
