# Autoscaling a stateful service through a 300% flash crowd, safely

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/state-safe-autoscaling-flash-crowd

In short: Amit Singh Negi (T-Mobile) at Conf42 Chaos Engineering 2026 on a PPO autoscaler and a four-step handoff that cut split-brain events from 14 to 0.

The default Kubernetes Horizontal Pod Autoscaler waits for a CPU or memory threshold to break, and by then a flash crowd has already done its damage. At Conf42 Chaos Engineering 2026, Amit Singh Negi of T-Mobile reports a 30-day A/B experiment in which a reinforcement-learning autoscaler plus a strict four-step pod handoff took split-brain events from 14 on stock HPA to zero.

The numbers come from Amit's own testbed and he presents them as his team's results, with no outside replication. What makes the talk worth your time is less the headline than the reasoning about why stateful workloads fail under spikes and how the chaos experiment was designed to expose it.

## Why does a flash crowd break stock HPA?

In the baseline run Amit saw three things: a 30 to 90 second pod readiness lag while containers pulled images and warmed up, p99 latency spiking to 40 to 100 milliseconds over a four-second window as ingress queues backed up, and 14 split-brain events across the test windows.

The split-brain part is the expensive one. A latency spike is temporary, he says, but state corruption outlives the surge. If a stateful pod holding Kafka partitions, WebSocket sessions or in-memory shared state is killed before a safe handoff, two nodes briefly believe they own the same shard. In a high-throughput telemetry workload that means duplicate writes, duplicate events and corrupt aggregates, and nothing crashes loudly, so you may notice hours later.

He names three structural blind spots: metric lag (metrics scraped every 15 seconds against a surge that quadruples load in under five), zero state awareness (pods are terminated by a cool-down timer, not by whether state is safe), and cold-start blindness (traffic goes to a pod as soon as a basic health check passes, before its cache and shared state are warm).

## How was the experiment built?

Two cluster variants ran side by side on 50 bare-metal worker nodes with a stateful telemetry workload and shared shard assignments. Cluster A ran stock HPA. Cluster B ran a Proximal Policy Optimization (PPO) agent. Instead of a gentle ramp, Amit injected a surge from 10,000 to 40,000 requests per second in under five seconds, followed by a sharp drop-off, repeatedly over 30 days.

The PPO policy was exported to ONNX and run in a lightweight C++ inference runtime with a custom Go Kubernetes operator, so decisions land in under half a millisecond without Python garbage-collection pauses. The agent learns leading indicators such as shifts in ingress request velocity and network I/O gradients ahead of CPU, and PPO's capped policy updates keep it from destabilising the cluster.

## The reward function is the control surface

Early RL-autoscaling work, Amit says, rewarded low latency and low pod cost, which teaches an agent to scale down too aggressively and invites split-brain. His reward jointly penalises SLA latency, idle over-provisioning and an explicit state-synchronisation penalty weighted three times higher than SLA violations. That encodes the rule he states plainly: "correctness comes before speed".

## Drain, flush, reassign, terminate

Reward shaping isn't enough, so scale-downs go through a deterministic guardrail in the operator, and no step can be skipped even under oscillating load:

1. **Drain**: remove the pod from new ingress routing and let in-flight requests finish.
2. **Flush**: write uncommitted in-memory buffers to the durable Redis store and wait for an explicit write acknowledgement.
3. **Reassign**: transfer shard ownership tokens and Kafka consumer partitions to a surviving peer and confirm it, removing the 30 to 60 second TCP timeout window where split-brain happens.
4. **Terminate**: send SIGTERM only after the first three are confirmed.

## What did the 30 days show?

As Amit reports it, against stock HPA the PPO cluster's p99 during the 300% surge dropped by 99.9%, to 1.2 milliseconds, because capacity was pre-provisioned ahead of the spike; split-brain events went from 14 to zero, including back-to-back spikes with no recovery window; the 45-second cold-start stalls were eliminated; and compute over-provisioning fell by more than 40%.

The chaos lesson is the one to steal. Standard load tests ramp over five to ten seconds, and a gentle ramp hides state-safety bugs. A sharp surge followed by an oscillation forces the autoscaler to evict underused pods from the previous wave while pods for the next wave are cold-starting, and that overlap is where the race conditions live.

## Who should watch

Platform and SRE engineers running stateful workloads on Kubernetes, especially Kafka consumers, WebSocket fleets and anything with in-memory shard ownership. You don't need to adopt RL to use the idea: the four-step handoff and the abrupt-surge test are useful on their own. It's a results-driven talk with a single, self-reported experiment, so read the numbers as one team's data point rather than a benchmark.

Related Conf42 talks: [A Timeout Is Not a Failed Action: Chaos Testing AI Agent Tool Calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg of Intuit, and [Chaos Engineering Is Not Just Killing Pods](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) by Akbar Dizaji of Skedda, both at the same event.

[Watch Amit Singh Negi's talk](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/HMBON8LS_M4).

## Watch the talk

[Surviving a 300% Flash Crowd: State-Safe Autoscaling With Zero Split-Brain Events](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
