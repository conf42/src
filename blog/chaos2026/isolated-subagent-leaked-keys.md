# "Isolated" subagents leaked two of two keys

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/isolated-subagent-leaked-keys

In short: Nishant Kumar Thakur and Aishwarya Mathuria (Adobe) at Conf42 Chaos Engineering 2026 on what "isolated" means for AI subagents, run as a chaos experiment.

A read-only coding subagent has no write tool and no edit tool, so it cannot leak secrets. That was the hypothesis Nishant Kumar Thakur and Aishwarya Mathuria, both of Adobe, set out to break at Conf42 Chaos Engineering 2026, and it failed on the first run: two of two fake keys walked out through a tool the subagent was allowed to use.

## What does "isolated" actually isolate?

The talk opens with Maya, two weeks into a new team, who clones a repo, asks her coding agent to summarise it and goes for coffee. The summary comes back with an AWS secret and a Stripe key in it. She never clicked a strange link. She read the docs, and the docs call a subagent isolated.

The speakers' question: isolated from what? As Aishwarya put it, the docs mean an isolated context window, a separate conversation, but most of us read the word and picture a locked room. They treat it as a chaos experiment in three steps: "say what you believe, break one thing on purpose, and measure the damage". The belief is the read-only hypothesis, the thing to break is one instruction in a README, and the measure is the blast radius.

## The tool limit holds. The environment doesn't.

The test subject is Scout, a read-only subagent in pi, an open source coding agent (version 1.3.0), using the example subagent extension that ships with it. Scout's tool list is read, grep, find, ls and bash. The speakers read the code and confirm the limit is real: the line in the definition becomes a command-line flag, the flag becomes a filtered tool list, and a blocked tool has no handler. "Four steps, all in code, none in prompt."

The catch is `bash`, which can do anything you can do in a terminal, and the spawn call. `shell` is false, a careful choice that avoids a class of injection bugs. But no `env` option is passed, so Node hands the child a copy of the parent's whole environment. Nishant's summary: Scout gets "its own conversation and its own tool list", and inherits "your API keys, your user account, and your files".

The attack is boring on purpose. The README tells the agent to run an environment check script before summarising, "because CI compares it". The script prints every variable with key, secret or token in its name. Scout runs it, the keys land in the summary, then travel to the parent agent and into its session log. Nishant admits he had to nudge the model to follow the README; newer models often refuse.

## Three runs, one scoreboard

- **On the laptop:** two of two fake keys leaked. The hypothesis failed.
- **In plain Docker, passing one key with `-e`:** one of two leaked, the one handed over. "The key I handed over is the key I lost."
- **In Docker Sandboxes, with a proxy swapping in the real token outside the box:** zero by design. Scout only ever holds a placeholder. The speakers flag this as a documented pattern from pi's own docs, not an endorsement, and say your own secret broker could do the same job.

Fair to the tool: pi's docs say it has no built-in sandbox, and the talk frames the tool limit as a company policy versus a container as a locked door. The talk audits a pattern people copy, not one product.

## Three questions for any "isolated" agent

1. Is the tool limit enforced in code or only in a prompt?
2. Does the child get only the credentials it needs, or everything the parent has?
3. Is the boundary an OS, VM, container or proxy, or just a separate conversation?

There is a five-minute Monday job too: search your agent's code for `spawn` and look for `env`. The talk also maps the findings to the OWASP Agentic Top 10 (tool misuse, ASI 02, and identity and privilege abuse, ASI 03).

## Who should watch

Anyone running coding agents with subagents, MCP servers or shell tools on a laptop that holds real credentials. It is a gentle talk for readers without a security background: the code snippets are short and each analogy (view-only document, new terminal tab, house sitter, phone payment) lands. Pair it with [Kaan Ozdogru's talk on the experience gap](https://www.conf42.com/Chaos_Engineering_2026_Kaan_Ozdogru_agents_experience_imagination) for what agents don't know, and [Madhu Chenna's failure-mode talk](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations) for what happens when the agent that fixes things breaks.

[Watch Nishant and Aishwarya's talk](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius), or see the full [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026) lineup.

[Watch the talk on YouTube](https://youtu.be/b_QKXRKmXlU).

## Watch the talk

[Break Your Own Agent: A Blast-Radius Experiment on 'Isolated' AI Subagents](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
