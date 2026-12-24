# Your Polly retries add up to 22 seconds: chaos-testing .NET services

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/dotnet-polly-chaos-strategies

In short: Akbar Dizaji (Skedda) at Conf42 Chaos Engineering 2026 on injecting latency with Polly chaos strategies and finding a 22-second retry stack.

A retry policy with a 2-second timeout and exponential backoff looks sensible on a slide. Run it against a dependency that is just slow, and the user waits 22 seconds. At Conf42 Chaos Engineering 2026, Akbar Dizaji, a senior software engineer at Skedda, shows how to find that out in .NET by injecting latency and faults with Polly's chaos strategies instead of killing pods.

It is a code-first talk built around a live demo of two small APIs, so it suits anyone who already has Polly retries, timeouts and circuit breakers in a codebase and has never seen them fire.

## Why does application-level chaos matter?

Akbar splits chaos into two levels: infrastructure (killing pods and nodes, degrading network links) and application (injecting latency, exceptions and bad responses in code). He works on the second. His example chain: a bank gateway answers slowly, the payment API waiting on it piles up threads, the order API calling the payment API queues requests, and the storefront's checkout is slow or down. A small latency, he says, can become a large thread or memory problem.

He also separates stability from resilience. A stable system tries to stay in the same state; a resilient one expects disruption and adapts and recovers. And, in his words, "Resilience you have never tested is an assumption."

## What's the experiment?

The five-step loop is: define steady state, identify the risk, simulate it by injecting delays or faults, observe via monitoring, logs and user experience, then learn and fix. He recommends running this locally, in dev or in a sandbox rather than production.

The demo has a browser UI, an order API and a payment API. The order API carries the protection: three retries with exponential intervals of 2, 4 and 8 seconds (jitter off for the demo, on in production), a circuit breaker, and a two-second timeout on each HTTP call. The payment API carries the chaos: a custom `InvalidOperationException` and a five-second delay, both at an injection rate of 1, meaning every request. Rates run from 0 to 1 and come from app settings, so you can switch them off.

## Where do 22 seconds come from?

Each of the four attempts waits two seconds before its timeout, and the gaps between attempts are 2, 4 and 8 seconds: 8 + 14 = 22. Every individual setting looked reasonable, and the test caught the sum.

The fix in the demo is a total timeout of five seconds wrapped around the whole pipeline and shorter intervals of 500 ms, 1 second and 2 seconds. Rerunning with the fixed profile gives an answer in about five seconds.

## How does the circuit breaker behave?

Akbar walks the three states with the electrical analogy. Closed passes calls. After three failing calls inside ten seconds the circuit opens and returns "blocked, come back later" without touching the destination, which relieves pressure on it. After 15 seconds it goes half-open and lets one request through; success closes it, failure opens it again. In the demo he turns the chaos off, waits out the window, and shows the half-open probe closing the circuit.

## Polly chaos strategies and Simmy

Polly offers `AddChaosFault` for exceptions (good for retries and breakers), latency injection (good for timeouts), fake outcomes and status codes, and `AddChaosBehavior` for custom actions. Akbar notes that Simmy, the older chaos library with its "monkey policies", was folded into Polly as of version 8.3, where chaos is one more strategy in a resilience pipeline. In Simmy you opted into the monkeys; in Polly the pipeline you build is what runs. The source code for the demo is linked from his slides, and he recommends the Polly documentation's chaos section plus *Chaos Engineering: System Resiliency in Practice* and *Release It!*.

## Who should watch

.NET developers who have copy-pasted a Polly retry and timeout combination and never measured it, and teams that want a first chaos experiment without a cluster. It's a beginner-friendly talk with one clear lesson rather than a production war story; the numbers come from a demo setup built to show the effect, not from a live incident.

Related Conf42 talks: [Surviving a 300% Flash Crowd: State-Safe Autoscaling With Zero Split-Brain Events](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) by Amit Singh Negi of T-Mobile, and [A Timeout Is Not a Failed Action](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg of Intuit, both at the same event.

[Watch Akbar Dizaji's talk](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/bEZ43mFM7Wk).

## Watch the talk

[Chaos Engineering Is Not Just Killing Pods: Testing Resilience in .NET Services](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
