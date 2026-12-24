# 35 load tests, 24 hours, 77% better cost efficiency on Kubernetes

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/ml-tunes-kubernetes-and-jvm-configs

In short: Stefano Doni (Akamas) at Conf42 Site Reliability Engineering 2021 on letting ML tune container limits and JVM flags against SLOs instead of hand-tuning

Nobody hand-tunes 800 JVM flags; they copy the ones from the last service and hope. At Conf42 Site Reliability Engineering 2021, Stefano Doni, CTO of Akamas, shows the alternative: an SRE writes down the goal and the SLOs, and a machine learning optimiser runs load test after load test until it finds a configuration that beats the baseline. On Google's Online Boutique demo, it found one that improved cost efficiency by 77% in about 24 hours.

This is a vendor talk: the optimiser is Akamas's own product, and the results are from the company's runs. The method behind it is worth knowing regardless of the tool.

## Why is configuration an SRE problem at all?

Stefano anchors it in the Google SRE book's tenets: change velocity within SLOs, capacity planning, efficiency. Configuration hits all three. He shows a Java service whose CPU use dropped 75% after a JVM reconfiguration on day three while serving the same load, and another where the baseline configuration crashed under load and the tuned one held.

Three things make it hard. The parameter count keeps exploding:

> "a JVM has more than 800 parameters, a MySQL database more than 500"

Stefano Doni said that at Conf42 Site Reliability Engineering 2021, adding that AWS shipped over 100 new EC2 instance types in a single year. Effects are counterintuitive, too: in one example, allocating less memory to a MongoDB database made it run much faster. And release cadence has gone from months to days, so manual tuning by an expert falls behind every sprint.

## How does the optimisation loop work?

Five steps, fully automated: apply a configuration (JVM options, Kubernetes resource settings), apply a workload with an existing load testing tool, collect KPIs from existing monitoring, score the result against the goal, and let the ML pick the next configuration to try. Brute force is not an option when the space has billions of combinations; the optimiser learns which parameters matter and converges.

The SRE's job moves up a level: define the goal, the constraints and the load scenarios, then review what comes out.

## What did it find on Kubernetes?

The target was Online Boutique, ten microservices in Go, Node.js, Java and Python, with Locust for load, Prometheus for pod metrics and Istio for service-level metrics. The optimiser tuned 22 parameters (CPU and memory limits per container) while watching 275 KPIs.

The goal was to maximise frontend throughput divided by cloud cost, priced at AWS Fargate rates of $29 per CPU per month and about $3 per GB of memory. Constraints: p90 latency at or under 500 ms and a Locust failure ratio at or under 2%.

After 35 iterations in 24 hours, cost efficiency went from 0.29 to 0.52 transactions per second per dollar per month. The best configuration cut CPU limits for most services but raised CPU and memory for two under-provisioned ones, product catalog and recommendation. Throughput also rose 19%, and p90 latency peaks fell 60%. That is the part a human tuner rarely gets right: shrinking everything except the two services that were quietly the bottleneck.

## And on the JVM?

The second case kept container sizes fixed and tuned 32 JVM options on the Java ad service, with one SLO: average response time no higher than 100 ms. The baseline sustained 74 TPS before breaking the SLO; the best configuration reached 95 TPS, a 28% gain. The winning changes: max heap up roughly 250%, garbage collector switched from G1 to Parallel, fewer GC threads, and adjusted heap regions and object ageing thresholds. Eight options turned out to matter most.

## Who should watch

SREs who own capacity planning and are tired of resource limits set by folklore, and performance engineers curious how goal-driven optimisation is framed. Bring your own scepticism about the numbers being a vendor's showcase, but the goal and constraint definitions are a good template for any tuning exercise, automated or not.

From the same conference, [Hari Krishnan on shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) and [Suraj Muraleedharan on the performance of container workloads](https://www.conf42.com/Site_Reliability_Engineering_2021_Suraj_Muraleedharan_performance_container_workloads) pair well with this. For the money side, see [Michael Levan on Kubernetes cost and resource optimisation](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization).

[Watch Stefano Doni's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Stefano_Doni_MLdriven_automated_performance_tuning)

[Watch the talk on YouTube](https://youtu.be/923XbIE0e1c).

## Watch the talk

[Let the machines optimize the machines: ML-driven automated performance tuning](https://www.conf42.com/Site_Reliability_Engineering_2021_Stefano_Doni_MLdriven_automated_performance_tuning) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
