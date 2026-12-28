# Keep API Keys Off Your AI Agent’s Server

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Evgeny Unegovskiy](https://www.conf42.com/speaker_Evgeny_Unegovskiy) (Managing Partner @ Enchant Venture Studio), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Evgeny_Unegovskiy_api_keys_agent

## Abstract

Your AI agent needs to read a support ticket and create a draft. Does it really need the help desk’s API key on its server? In this talk, I’ll take a small agent that reads a long-lived key from `.env` and move access behind a gateway that exposes only the operations the agent needs.

In a demo with a mock help desk, I’ll show the same workflow before and after the change. The agent can still read tickets and create drafts, but it can’t send a reply on its own. I’ll rotate the upstream key without redeploying the agent and show what an on-call engineer can see in the logs when a request is denied.

You’ll leave with a short migration checklist and three tests: the intended workflow still works, an out-of-scope action is blocked, and the upstream key doesn’t appear in the agent’s configuration or logs.

## How to cite this talk

Evgeny Unegovskiy, "Keep API Keys Off Your AI Agent’s Server", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Evgeny_Unegovskiy_api_keys_agent
