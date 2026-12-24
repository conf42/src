# Break your Kubernetes DNS on purpose, and watch five clients fail

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/kubernetes-dns-break-it-on-purpose

In short: Mostafa Aboelnaga (SolarWinds) at Conf42 Chaos Engineering 2026 on DNS chaos experiments and why healthy probes and resolver timeouts mislead.

Before any HTTP request leaves a pod, a name has to become an address, and almost nobody tests that step. At Conf42 Chaos Engineering 2026, Mostafa Aboelnaga, an engineering manager at SolarWinds, takes a healthy Kubernetes cluster and breaks its DNS while five copies of the same front end, each with a different client strategy, run under identical load. His conclusion: "healthy is not the same as working".

## Why does DNS fail in such confusing ways?

He walks the path: the kubelet writes a resolv.conf in each pod pointing at the cluster DNS IP, a virtual address that kube-proxy maps to a CoreDNS pod. The pod resolver (glibc or musl) sends UDP with a five-second timeout and two attempts, so one dropped packet costs five seconds and two cost ten, before connect is even called. None of that shows in your HTTP timeout, because clients start that clock after the socket connects.

It fails in three shapes: silence (packets dropped), a fast failure, and slowness (a throttled CoreDNS or slow upstream) where nothing errors and everything just gets slower. There is also the `ndots:5` detail: a name with fewer than five dots tries the search domains first, so a name like api.stripe.com produces guaranteed NXDOMAINs inside the cluster before the real query leaves, doubled again for A and AAAA records.

## What does the experiment look like?

A deliberately boring shop app: a front end calling catalog and cart services by name. The chaos comes from a roughly 150-line Python UDP proxy that the front end's resolv.conf points at, with knobs for added latency, drop percentage and forced server failure, scoped to one namespace. The five clients: naive (resolves on every request), pooled (only on connect), cached (keeps the last answer when in doubt), resilient (resolves every time but fails fast and retries), and strict (takes itself out of rotation if it cannot resolve a dependency). Each experiment starts with a written hypothesis: CoreDNS gone, DNS slow, DNS lossy, and a rollout in the middle of the outage.

## What did the scoreboard say?

No row and no column was all green. A few findings he calls out:

- **Silence, not errors.** With CoreDNS gone the kernel dropped queries, and every naive request hung for ten seconds before failing.
- **Healthy was not working.** Four variants stayed ready through the whole outage while failing every request, because their probes asked questions the process could still answer. The strict one asked the right question and got punished: its dependency check in readiness removed all replicas together, and a one-second probe timeout could not tolerate a two-second DNS answer.
- **The resilient client was the worst in the slow case.** A one-second resolver timeout against two-second DNS turned a slow service into a dead one.
- **Pooled looked like the hero, but was lucky.** It only resolves on connect, so the outage stays invisible until a reconnect, and rollouts cause reconnects at the worst moment.
- **Retries fit one failure mode.** They work for lossy DNS (a dropped packet is a coin flip), do nothing for slow DNS, and triple the load on a component that just died.

## What does he recommend?

Make the platform boring first, before making clients clever. That means two or more CoreDNS replicas spread across nodes with a disruption budget and the proportional autoscaler, a node-local DNS cache so most lookups never leave the node (and the rest go over TCP, which sidesteps the conntrack race), fewer queries via short in-namespace names and trailing dots for external ones, and alerts on CoreDNS request duration and response codes. Keep readiness for "can I take traffic", prefer degraded mode over removing yourself, never check dependencies in liveness, and rehearse all of it in a quarterly game day. Set resolver timeouts from measurements and make DNS a first-class client metric.

## Who should watch

Platform and SRE engineers on Kubernetes, and anyone whose retries and probes were configured by copy-paste. The talk includes a recorded demo and a public GitHub repo so you can rerun the experiments; he warns your results may differ, which is the point of writing a hypothesis first. Skip it if you want CoreDNS internals beyond the failure behaviour.

Related Conf42 talks: [Beyond Killing Pods: Chaos Engineering for Kubernetes and Microservices](https://www.conf42.com/Chaos_Engineering_2026_Madhumanti_Majumdar_kubernetes_microservices_pods) by Madhumanti Majumdar of Walmart, [Chaos Engineering Is Not Just Killing Pods](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) by Akbar Dizaji of Skedda, and [The Queue Is Empty, but Something Is Wrong](https://www.conf42.com/Chaos_Engineering_2026_Muhammad_Panji_Muryandi_queue_health_testing) by Muhammad Panji Muryandi of Muzz.

[Watch Mostafa Aboelnaga's talk](https://www.conf42.com/Chaos_Engineering_2026_Mostafa_Aboelnaga_dns_kubernetes_breaking) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/654jNLSb40k).

## Watch the talk

[What Happens When DNS Stops Working? Breaking Kubernetes on Purpose.](https://www.conf42.com/Chaos_Engineering_2026_Mostafa_Aboelnaga_dns_kubernetes_breaking) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
