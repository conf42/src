# Your CPU limit can turn 100 ms into 3.6 seconds, so test it

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/kubernetes-limits-need-chaos-and-load-tests

In short: Henrik Rexed (Dynatrace) at Conf42 Site Reliability Engineering 2022 on validating Kubernetes requests, limits and quotas with chaos and load tests

Henrik Rexed, Cloud Native Advocate at Dynatrace, opened his Conf42 Site Reliability Engineering 2022 talk with a measurement that should worry anyone who copies resource limits from a blog post: the same workload answered in about 100 milliseconds without CPU limits and close to 3.6 seconds with them, purely from CPU throttling. His fix is not to drop limits, but to stop guessing them and prove them with chaos experiments plus a steady load test.

## How does Kubernetes end up killing your workload?

Henrik starts with a refresher on pod states (pending, creating, running) and then the eviction story. One app on a node eats resources, the node comes under pressure, and Kubernetes evicts a pod and reschedules it elsewhere. On a good day users barely notice. On a bad day every node is saturated, or your taints and tolerations leave nowhere to go, and the evicted workload simply doesn't come back.

Eviction follows quality of service classes, which come from what you declare. Requests equal to limits makes a pod Guaranteed, requests below limits makes it Burstable, nothing at all makes it BestEffort, and eviction goes in that order: BestEffort first, Guaranteed last. Add resource quotas per namespace so one team's app can't starve another's.

## Requests are Tetris, limits are a contract

His analogies are good. Requests tell the scheduler the shape of the piece so it can play Tetris with your nodes; without them it places a small square that later turns into a huge block. Or a box of chocolates where you only discover the liqueur after biting. Over-requesting is safe but wastes nodes, since the reserved capacity is never used by anyone else.

Limits are the contract on top of that. Memory is easy: load test, see the peak, set it, and if you set it too low you get an OOMKill event. CPU is harder because of the CFS quota inherited from Docker: a core is sliced into 100 ms periods, and a limit of 20 lets you run for 20 ms per period before you're paused. That pause is throttling, and it's where the 3.6 seconds came from. Henrik still recommends limits, at least for memory, as an industry best practice; the lesson is to measure them, not skip them.

## Which experiments validate the settings?

The chaos workflow is classic: write a hypothesis, predict the behaviour, decide what to measure, define the experiment and its rollback, then run it. His three Kubernetes hypotheses: with the right requests and limits the app stays stable; a node drain during maintenance causes no user impact; and under node pressure, correct pod priorities mean no downtime.

To test eviction and maintenance together, drain some nodes, then apply node CPU and memory stress while a constant load test runs. No spike test. "I want to run in a non production environment and I need to measure the user, the impact on the user," Henrik said at Conf42 Site Reliability Engineering 2022. Compare runs with and without limits, watch throttling, tune.

## What do you need to observe?

Metrics and Kubernetes events, layer by layer like an onion: user response time and failure rate, node CPU, memory and pod counts, pod requests and limits against actual usage, and container CPU throttling. On the events side: node pressure, failed scheduling, eviction, OOMKill, unhealthy.

The stack in his demo setup: LitmusChaos (its ChaosHub ships 50+ Kubernetes experiments, including node drain, node CPU hog and node memory hog), k6 for load with its Prometheus output, the Prometheus operator with its Kubernetes metrics exporter, node exporter and cAdvisor for throttling, plus exporters for Litmus and k6, all feeding Prometheus or Dynatrace. Tooling runs on labelled nodes so the experiments don't knock over the observers.

## Removing the human from the pipeline

Running all this from Jenkins still leaves a person staring at dashboards before approving. Henrik closes the loop with Keptn, the CNCF project Dynatrace started, used here as a quality gate: after the test, the pipeline sends Keptn an event, Keptn evaluates the SLIs and SLOs you defined (pod failures, node pressure under 1%), scores the run, and returns pass or fail.

## Who should watch

Platform teams setting defaults for requests and limits, and SREs who suspect throttling behind mystery latency. Expect a methodology talk with a practical toolchain, not a live demo.

## Related Conf42 talks

- Akram Riahi on [chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.
- Noaa Barki and Shimon Tolts on [100 Kubernetes post mortems](https://www.conf42.com/Site_Reliability_Engineering_2021_Noaa_Barki_Shimon_Tolts_100_Kubernetes_Post_Mortems).
- Henrik Rexed again, on [event-driven observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry).

[Watch Henrik Rexed's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Henrik_Rexed_kubernetes_chaos_engineering_production)

[Watch the talk on YouTube](https://youtu.be/ktHxsST8fes).

## Watch the talk

[The Freedom of Kubernetes requires Chaos Engineering to shine in production](https://www.conf42.com/Site_Reliability_Engineering_2022_Henrik_Rexed_kubernetes_chaos_engineering_production) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
