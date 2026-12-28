# SIGTERM mid-sentence: draining pods that are on a phone call

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Tanisha Sharma](https://www.conf42.com/speaker_Tanisha_Sharma) (Developer Relations Engineer @ Bolna (YC F25)), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Tanisha_Sharma_sigterm_draining_pods

## Abstract

A rolling update replaces a pod. For a stateless HTTP service that's routine: the kubelet sends SIGTERM, a few in-flight requests fail, the client retries. Now put a voice agent in that pod. It's holding a live phone call over a WebSocket with three minutes to go, and the caller hears the agent stop halfway through a sentence. You can't retry a human.

This gets real on 20 January 2027, the day before this event, when OpenAI shuts down its first gpt-realtime snapshots. Every team running voice on them ships a rollout to pods that are mid-call.

I debug voice agents at Bolna, a voice AI platform, by reading what each stage of a call cost, turn by turn. Before that I was DRI for high-severity incidents on Microsoft's Azure Core Compute team. This talk breaks a small open source voice service on Kubernetes with an ordinary rollout, then fixes the shutdown path: readiness that fails the moment SIGTERM arrives, a preStop hook, a grace period sized to a real call instead of 30 seconds, and a draining state. A PodDisruptionBudget covers node drains. KEDA scales on concurrent calls, and pod-deletion-cost stops scale-in from picking the busiest pod. OpenTelemetry shows what the caller actually heard.

You leave with a shutdown checklist for any workload with long-lived connections: WebSockets, streaming LLM responses, game servers, voice.

## How to cite this talk

Tanisha Sharma, "SIGTERM mid-sentence: draining pods that are on a phone call", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Tanisha_Sharma_sigterm_draining_pods
