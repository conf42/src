# Letting an AI Agent Touch a Real Router: Approve, Lock, Snapshot, Test, Restore

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Nebojsa Kosanovic](https://www.conf42.com/speaker_Nebojsa_Kosanovic) (Technical Leader @ Cisco), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Nebojsa_Kosanovic_router_agent_snapshot

## Abstract

Most AI agent demos stop at a chat window, or at a container you can throw away. Our agent changes a physical router in a lab, where one bad step can leave the device broken for the next engineer. This talk walks through the guardrails that make that safe and what each one protects against.

The agent reads a fault report and proposes a test plan. A person approves that exact plan, and if the plan changes afterwards, the approval no longer counts. The runner then locks the router, checks that it is healthy and that nobody else is logged in, and snapshots the configuration before it runs any step. The verdict comes from the router's own output, not from what the agent says happened. If the control checks don't hold, the result is "inconclusive" rather than a false pass. At the end the runner always restores the router, and if the restore fails, it quarantines the router until a person clears it.

I'll show a recorded run on a fault I set up myself in the lab, plus what went wrong while we built this. The same steps work for any system you let an agent change.

## How to cite this talk

Nebojsa Kosanovic, "Letting an AI Agent Touch a Real Router: Approve, Lock, Snapshot, Test, Restore", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Nebojsa_Kosanovic_router_agent_snapshot
