# agentctl: A CLI for Managing AI Agents and MCP Servers Like Infrastructure

A talk at [Conf42 Cloud Native 2026](https://www.conf42.com/cloud2026) by [Andrew Espira](https://www.conf42.com/speaker_Andrew_Espira) (Founding Engineer @ Kustode), April 23 2026. Page: https://www.conf42.com/Cloud_Native_2026_Andrew_Espira_ai_agents_automation

Video: https://www.youtube.com/watch?v=FmXbubd43P4

## Abstract

You have `kubectl` for pods, `docker` for containers, and `helm` for charts. But what do you use to register, health-check, start, stop, and discover the growing fleet of AI agents and MCP servers running on your machine and in your cluster? `agentctl` is a zero-dependency Go CLI that treats AI agents and Model Context Protocol servers as first-class managed services. It provides the same operational primitives you expect from infrastructure tooling — registration, lifecycle management, health checks, tagging, auto-discovery, and a live TUI dashboard — applied to the new layer of AI services that's quietly becoming load-bearing in cloud-native stacks.

This talk is a live walkthrough of building and using `agentctl`:

**Part 1 — The problem (5 min)**

You're running Ollama locally, three MCP servers across Cursor and Claude Desktop, a LiteLLM proxy, and two custom agents. They're all managed differently — some are Docker containers, some are Node processes, some are just "I left a terminal tab open." There's no unified view. Health checking is manual. When one crashes overnight you find out the hard way.

**Part 2 — Registration and lifecycle (8 min)**

We register agents and MCP servers with typed metadata: transport (stdio, SSE, HTTP), confidence thresholds, endpoints, commands, and tags. `agentctl agent start` launches the process, captures the PID, streams logs to `~/.agentctl/logs/`, and tracks status. `agentctl mcp health` probes endpoints or checks PIDs for stdio transports. Everything persists to a single JSON file — no database, no daemon.

**Part 3 — Auto-discovery (7 min)**

`agentctl discover` scans three sources in parallel: running processes (matching ~30 known signatures including Ollama, LM Studio, CrewAI, LangServe, and any `node` process with "mcp" in its name), well-known ports (11434, 1234, 4000, 3000, etc.), and MCP config files from Claude Desktop, Cursor, and VS Code. New services are registered automatically. Re-runs are idempotent.

**Part 4 — The dashboard (5 min)**

`agentctl dashboard` renders a live terminal UI refreshing every 3 seconds — agents, MCP servers, recent API calls, health status, confidence scores, all in one view. It's the `htop` for your AI service layer.

**Part 5 — Confidence-gated decisions (5 min)**

Each agent carries a confidence score (0–1) that maps to a tiered decision framework: green (≥0.85, auto-proceed), yellow (0.60–0.85, notify-proceed), red (<0.60, escalate). We show how this integrates with the broader incident automation platform to gate which actions an agent can take autonomously.

**You'll leave with:**

- A working pattern for managing AI agents as infrastructure primitives
- The auto-discovery approach for finding agents and MCP servers across your environment
- A confidence-gating framework applicable to any autonomous agent system
- The tool itself — pure Go, zero dependencies, install with `go install`

## Key takeaways

- agentctl is a zero-dependency Go CLI that treats AI agents and MCP servers as managed services, with registration, start and stop, health checks and log viewing, much like kubectl does for pods.
- agentctl discover finds agents automatically from running processes, well-known ports such as Ollama's 11434, and MCP config files from Claude Desktop, Cursor and VS Code.
- agentctl dashboard is a live terminal view, like htop for the AI layer, showing which agents are running, which MCP tools they call and their health.
- Instrumenting agents lets you apply SRE practice to them: push metrics to Grafana, define SLOs and SLIs, and track token usage and hallucinations with an audit trail of the reasoning chain.
- Confidence gating maps an agent's score to tiers: auto-proceed at 0.85 or above, notify and proceed from 0.60, and escalate to a human below 0.60.

## How to cite this talk

Andrew Espira, "agentctl: A CLI for Managing AI Agents and MCP Servers Like Infrastructure", Conf42 Cloud Native 2026, April 23 2026. https://www.conf42.com/Cloud_Native_2026_Andrew_Espira_ai_agents_automation

## Transcript

Hi, I'm Andrew Espira, founding engineer at Kustode, and one of the biggest challenge we've been facing for the last couple of months was how to manage AI agents. The complexity that gets involved with running MCPs and subagents being spun across different CPS making multiples parallel tool calls across. Different services. So we build agentctl as a command line based interface tool to allow us to be able to manage agents across different environments. So the problem technically is like you have hundreds of agents running across, 50 or so environments or within a single environment performing multiples to hundreds and thousands of tasks, and all these agents need a way or us. Operational side. We need a way to be able to see what are these agents doing, which tools they're calling. We need a way to have a full visual view, unified view of extensive how these agents are operating within the environments, which data they're attaching, which services they're calling, which tools they're using, and we also need to audit the reasoning behind. Why they are doing Operation X and Operation Y. So agentctl allows us to define a state file, and then add the different agents location within the deployment environment and then. We can auto discover, which will automatically discover the agents based on the file. And also you can do discover, which is like you pass it directly as a parameter, which will automatically pick the agents from wherever they are from the source. And then this allows you to run different c like commands that you can interpret or interact with the agents. Or see what the agents are doing from logs to performance metrics. Take this you are in a Linux environment. You run htop. You want to see memory, you want to see ram usage, you want to see disk space and all those information. So this is same thing, but now we are more focused towards the deep view into agents and then MCPs. And then one of the things we realized was more like, all these agents need guardrails. They need you need a way to be able to validate whatever response, whatever decision, whatever reasoning they're making the data they're using. Is it correct to inform or prompt or the decision they are basically making for that? Angle or aspect there in the context of the information they're trying to retrieve or give feedback to a user and all those information. So all this now, this is what we pull as. Metrics that now define the SRE principles behind the whole agent workflows that we run. And we apply all the SRE principles patterns across all the agents within our environment. And the beauty of all these is all these metrics. We push them into the different monitoring tools. We have a Slack, we can. We have dashboard that we see end to end visibility into the agents performing and all these things. So now I'll just walk through the CLI aspect agentctl agent list. So this list, all the agents that, right now available in my local machine and agents that have been registered, and if I do agentctl dashboard. So the dashboard shows me how the agents, what they're currently doing real time. Calls they're making which tools they are calling within the MCPs. Now we are connecting to casa, MCPs, we have Ollama, LM Studio and we can see what exactly they're all doing. And if we do, let's see, Ollama. Agent it shows a Ollama agent that we are running on it. And then agentctl, let's try something like if you want to check the health. Of all the agents that we have, you can see the health status of the agents that we're running currently, locally. And you can also let me pick one of the agents and then one of the agents agentctl Sentinel. And then we want to see logs and then limit, let's say limits to set that I can see the logging. The agents are doing, but all this is possible because we are doing instrumentation and telemetry on the agent side. So we are capturing all these metrics. And then you can also build, we talked about the SRE principles. You can integrate all this into Grafana dashboards or whatever tool you were using for your observability. And you can have a deep view of all the agents, you can integrate, SLOs, SLIs, and then when you talk about things like token usage hallucination, you can monitor all those based on how the agents are reasoning and the beauty of all this, you can also. Now do reasoning trust, which is more like you narrowing deep into how the agent is reasoning throughout the context of response on the call or the tools that calling and everything. Information. So you can see the audit trail and then. You can see when the agent is hallucinating at what stage is hallucinating. And you can also put where you're talking about the confidence gating, which will now all alert on hallucinations and things like that, and see the reasoning chain across. And then you can ate them and map them to different metrics, performance metrics. And then you can also have performance metrics that you're just measuring across the MCPs and the agents that you are managing across different fleet of the environments that you have. Yeah. Also, the beauty of it, you can also integrate things like GER to check the different endpoints, the agents out, and also the API or the MCP tools they're calling and all those information. So all that brings us to the aspect of this is a simple Go-based tool that you can easily run on your own and it's really available on the GitHub URL that's there and, yeah. So we can connect on LinkedIn, and I would like to give a warm thanks to Conf42 for giving me this opportunity to showcase how you can reduce the complexity that exists within this new field of agent to simplicity and how you can bring in the SRE principles. Into managing agents and agentic infrastructure for your organization, for your projects and other environments.
