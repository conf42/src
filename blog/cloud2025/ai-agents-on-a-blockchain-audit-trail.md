# Why AI agents and blockchains might need each other

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ai-agents-on-a-blockchain-audit-trail

In short: Shubham Gupta of Noblesoft Solutions at Conf42 Cloud Native 2025 on pairing autonomous AI agents with blockchain for shared data, smart contracts and audit trails.

If an AI agent acts on its own, somebody will eventually ask it to explain itself. At Conf42 Cloud Native 2025, Shubham Gupta, analytics and AI leader at Noblesoft Solutions, made the case that blockchain answers that question: an immutable, shared ledger where agent decisions get recorded, enforced through smart contracts and audited later by every party involved.

It is an architecture-and-concepts talk built on diagrams rather than a demo, so expect a map of the idea, not a repository to clone.

## From tool to co-worker

Shubham opens with two points from Sam Altman's "Three Observations" essay: model intelligence scales with the compute, data and inference you give it, and the cost of a given level of AI falls by roughly ten times a year. His conclusion is that AI is moving from a passive helper in decisions to a virtual co-worker, and software engineering is where that shows first.

He then separates three things that often get blurred:

- **AI automation** runs fixed scripts with fixed rules (his example: a Zapier email integration).
- **AI workflows** manage multi-step processes with defined decision points (Netflix recommendations).
- **AI agents** reason their way to a solution with minimal human input (automated inventory and supply chain management).

That distinction is the most reusable slide in the talk. Plenty of products sold as agents are the middle one.

## What an agent is made of

The agent anatomy has six parts: a learning system, a goal framework, a reasoning engine, memory (short and long term), an interaction layer for APIs and responses, and a safety protocol with ethical constraints and validated outputs. The runtime flow follows: input processing, knowledge base, task planning, reasoning, tool calls through APIs, an execution engine with fallbacks and state, response generation, monitoring and a security layer with authentication, authorisation and audit logs.

Notice that audit logs already appear in the agent's own security layer. The blockchain half of the talk is about making those logs something other parties can trust.

## Where the ledger earns its keep

Shubham's blockchain primer covers the basics: a distributed ledger replicated across peer nodes, public, private and consortium variants, and proof of work or proof of stake for consensus. The properties he cares about are no single point of failure, data that can't be changed once recorded, and every participant seeing the same records.

He lists four reasons to combine the two:

- **Data integrity for AI**, since models are only as reliable as their inputs.
- **Coordination without a central authority**, when many agents from different owners must cooperate.
- **Smart contracts to enforce decisions**, so an agent's choice executes automatically and is harder to tamper with.
- **Auditability**, with agent decisions stored on-chain for later review.

The worked example is supply chain management. IoT sensors and enterprise systems feed AI agents, which raise insights and alerts. A smart contract records the resulting payment on the ledger, and manufacturers, suppliers, retailers, transport providers and warehouses all read the same copy as their source of truth.

## Who should watch

Architects weighing agents for multi-party processes, and blockchain engineers wondering where AI fits. If you want consensus trade-offs or gas costs, this talk stays above that level. Shubham closes with edge AI and federated learning as next steps, and a prediction about 2035 that you can judge for yourself.

## Related Conf42 talks

- Jugnu Misal's [Blockchain-Powered Incident Management](https://www.conf42.com/Cloud_Native_2025_Jugnu_Misal_incident_management_blockchain), same event, uses the immutable ledger for incident records.
- Venkata Anil Kumar Nilisetty's [Transforming Multi-Enterprise Supply Chains with Blockchain-Powered Order Reconciliation](https://www.conf42.com/Golang_2025_Venkata_Anil_Kumar_Nilisetty_blockchain_supply_order) goes deeper on the supply chain case.
- Jyoti Kunal Shah's [Agentic AI for Autonomous Micro-Frontend User Interfaces](https://www.conf42.com/JavaScript_2025_Jyoti_Kunal_Shah_agentic_autonomous_micro) applies agents to UI and microservices.

[Watch Shubham Gupta's talk](https://www.conf42.com/Cloud_Native_2025_Shubham_Gupta_agentic_ai_blockchain)

[Watch the talk on YouTube](https://youtu.be/ifwyWHFeUf4).

## Watch the talk

[Agentic AI & Blockchain: Autonomous Systems for Next-Generation Innovations](https://www.conf42.com/Cloud_Native_2025_Shubham_Gupta_agentic_ai_blockchain) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
