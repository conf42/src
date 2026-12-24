# LinkedIn's Hodor sheds just enough traffic to keep services alive

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/hodor-drops-just-enough-traffic

In short: Bryan Barkley and Vivek Deshpande (LinkedIn) at Conf42 Site Reliability Engineering 2022 on Hodor, zero-config overload detection and load shedding

When a LinkedIn service drowns, something called Hodor holds the door. At Conf42 Site Reliability Engineering 2022, Bryan Barkley (Senior Staff Engineer) and Vivek Deshpande (Senior Software Engineer) of LinkedIn explained Hodor - Holistic Overload Detection and Overload Remediation - a framework that spots overload from several root causes and drops just enough requests for the service to recover, with no per-service thresholds to tune.

The no-tuning part is the point. LinkedIn runs hundreds of services on tens of thousands of machines, and hand-configuring each one was never going to happen. Everything shown runs on the JVM, though the ideas travel.

## What counts as overloaded?

Barkley defines it as the point where a service can no longer serve traffic with reasonable latency. The resources that run out can be physical (CPU, memory, network, disk I/O) or virtual (threads, pooled DB connections, semaphore permits). The causes vary too: a 5x traffic spike, a slow downstream applying backpressure up the call chain, or a noisy neighbour on the same host eating CPU while your own metrics look innocent. That spread of causes is why the framework has to be holistic.

Hodor has three parts: overload detectors, a load shedder, and a platform adapter that wires them into Rest.li (LinkedIn's open source RPC framework), gRPC and HTTP servers such as Play.

## Three detectors, one for each way to run out

The CPU detector is the clever one. A lightweight heartbeat thread, running at the same priority as application threads, sleeps for 10 ms and checks whether it woke up on time. If the 99th percentile of a second's worth of wake-up delays exceeds 55 ms, that window is in violation; eight consecutive violating windows and the service is overloaded. Deshpande's rationale: it measures CPU that is actually usable. "Just because you see 30% free cpu on something like top command does not mean that it is useful cpu," he said at Conf42 Site Reliability Engineering 2022. It also works the same on bare metal, VMs or cgroup quotas.

The GC detector tracks the amortised percentage of time spent in garbage collection, in tiers: 10% or more for 30 seconds counts as overload, a lower tier such as 8% needs 60 seconds. The thread pool detector watches queue wait time, which catches a slow downstream without knowing anything about it. In the production cases shown, p90 and p99 latencies jumped by up to 900% when these detectors fired.

## How much traffic should you drop?

Hodor limits concurrency rather than a percentage of requests. The shedder cuts aggressively and lets traffic back in conservatively; a percentage-based shedder kept chasing changing traffic levels in their experiments and lost. Dropped requests return 503 before any business logic runs, so clients can retry them on a healthy host. To stop that turning into a retry storm when the whole cluster is hot, both client and server keep retry budgets.

## Monitoring mode found bugs nobody knew about

Rollout started with detectors in monitoring mode for at least a week per service, correlating firings with latency, CPU and GC data. Some services were not ready, nearly always because of GC, and fixing that often cut CPU use as a side benefit. One team quoted on the slides found that detectors had surfaced behaviour its owners did not know about. The best example: a forgotten setting that periodically wrote thread dumps to disk, freezing the JVM for seconds at a time without ever showing up in high-percentile metrics.

## The 20% that saved the other 80%

The flagship LinkedIn.com app hit a new bug during a data-centre traffic shift. Hodor shed about 20% of requests for a while, and SREs concluded that without it a minor incident would have been a major outage. The team counts over 100 such saves. Next on the list: traffic tiering (drop prefetch and offline requests first), latency-confirmed detection to cut GC false positives, a Netty event-loop detector, and feeding overload signals into autoscaling, which Barkley warns can push the problem further downstream.

## Who should watch

Anyone running a large JVM fleet, or anyone who has tuned a rate limiter per service and hated it. The heartbeat detector alone is worth the 25 minutes.

## Related Conf42 talks

- Christian Elsen and Lerna Ekmekcioglu on [reliable multi-region architecture](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch), also at SRE 2022.
- Aliaksandr Valialkin on [why Kubernetes monitoring is hard](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring).
- Navendu Pottekkat on [SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design).

[Watch Bryan Barkley and Vivek Deshpande's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Bryan_Barkley_Vivek_Deshpande_hodor_overload_linkedin)

[Watch the talk on YouTube](https://youtu.be/7s-mx-IEEkc).

## Watch the talk

[Hodor: Detecting and addressing overload in LinkedIn microservices](https://www.conf42.com/Site_Reliability_Engineering_2022_Bryan_Barkley_Vivek_Deshpande_hodor_overload_linkedin) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
