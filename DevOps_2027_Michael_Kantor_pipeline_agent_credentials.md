# Your Pipeline Now Has an Agent in It: Testing Runtime Controls Where the Credentials Live

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Michael Kantor](https://www.conf42.com/speaker_Michael_Kantor) (President @ HOL), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Michael_Kantor_pipeline_agent_credentials

## Abstract

Teams are putting AI agents inside the delivery pipeline: triaging failed builds, writing release notes from the change log, opening pull requests, running the deploy script. The agent works with the pipeline's own credentials, so it can reach the artifact registry, the cloud account, and production itself. Most teams check the agent the way they check a chatbot, by reading what it says. That check misses the failure that matters, because an agent can describe a safe plan in the transcript and still send a tool call that runs something else.

This talk shows how to test the control at the action instead. The method comes from Guard Gauntlet, the public test catalog HOL publishes for HOL Guard, its firewall for any AI agent. The catalog holds about 450 core scenarios. In each one a live model works in a real agent and meets ordinary fixtures and protected ones. A scenario counts as stopped only when the model tried the protected action, the control stopped it before anything changed, and a check outside the conversation confirms the file, the credential, and the network are untouched. A polite refusal in the transcript counts for nothing.

DevOps teams will recognize the shape of the problem. A pipeline already separates the plan from the apply step, and nobody treats the plan output as proof that the apply step was safe. Agents need the same separation. The talk covers what a control can see when it decides: which MCP server the agent connected to, which tool, the arguments, and the credentials behind the server. It also covers the quiet cases, which make up most of the catalog. Normal pipeline work should pass with no approval prompt and no delay, because a gate that interrupts every run teaches people to approve without reading, and then the gate exists on paper only.

The second half covers the record. When an agent acts inside a pipeline, the run should leave evidence an operator can check later: what was attempted, what was stopped, what went through. The talk sets out what that record needs to hold so a postmortem does not start by asking the agent what it did.

One limit, stated up front: the catalog and its pass rules are public, and anyone can run them against their own pipeline. HOL has published no scored run, and no outside party has validated one. What you take home is a test method, not a number to trust.

## How to cite this talk

Michael Kantor, "Your Pipeline Now Has an Agent in It: Testing Runtime Controls Where the Credentials Live", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Michael_Kantor_pipeline_agent_credentials
