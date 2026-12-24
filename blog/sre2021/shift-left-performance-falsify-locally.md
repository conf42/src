# You can't run 10,000 RPS on a laptop, but you can disprove things there

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/shift-left-performance-falsify-locally

In short: Hari Krishnan (Polarizer Technologies) at Conf42 Site Reliability Engineering 2021 on shift-left performance testing by falsifying hypotheses locally

Shift-left performance testing sounds impossible: production is a hybrid cloud with load balancers and firewalls, and your laptop is, in Hari Krishnan's case, an 8 GB MacBook Pro gasping under a Gatling run. At Conf42 Site Reliability Engineering 2021, Hari Krishnan, CEO of Polarizer Technologies, argues you don't need to reproduce production locally. You scale down the trend instead of the load, use your laptop to falsify performance hypotheses cheaply, and save staging for verifying the ones that survive. Then he shows a dockerized setup, Perfiz, that turns existing Karate API tests into Gatling performance tests.

## Why late performance testing breaks your sprints

The usual cycle: developers write code, a performance tester builds an environment and scripts, load hits staging or production, a report comes back, the developer digests it. Finding issues that late means an equally long loop to fix them, and the higher environments are contested, with every developer queueing to check their own fix.

In a sprint it gets worse. Feature one goes to the performance tester, the developer moves on to two, three and four, and the feedback on one and two lands mid-sprint when nothing can change. Sprint three becomes the hardening sprint, a washout spent fixing earlier work.

## Scale down the trend, not the problem

How do you scale down a pair of KPIs like throughput and latency? Keep the aspect ratio? Keep RPS and relax response time? His honest answer: you can't, not in a truly representative way. What you can scale is the shape of the expected behaviour, and use it to invalidate hypotheses.

The logic is the green apple. To verify that all green apples are sour you would have to eat every one; to falsify it, one sweet apple is enough. Hari Krishnan said at Conf42 Site Reliability Engineering 2021: "on the left hand side we're learning through falsifiability, and on the right we are confirming our learning through verifiability."

His first example: as throughput rises exponentially, response time should degrade only logarithmically, at loads up to 10,000 RPS. Locally he tests the same trend at much lower rates and finds latency degrading exponentially, so the hypothesis is disproved without touching staging. He fixes it on the laptop. The local pass is inconclusive, so he verifies in the higher environment, where it holds until about 1,000 RPS and then falls off. Back to the laptop to reproduce and fix. Staging only got used where it was strictly needed.

## The with-and-without experiment

His favourite is the A/B check. The system hit 10,000 RPS at 80% CPU; a cache was supposed to deliver 1 million RPS at the same utilisation. Neither number fits on a laptop. At whatever max CPU your machine reaches, measure RPS without the cache (X) and with it (Y). If X is less than Y, the cache makes a difference and is worth taking upstream. If not, you've learned it locally, and he has seen many caches that were, in his words, just there for moral support.

## Repurpose the API tests

The other half of shift left is effort. Developers write API tests; performance testers write load scripts that generate the same requests and assert less about the response. On one team he worked with, developers wrote Karate API tests while the tester wrote Gatling scripts in Scala: duplicated work, inconsistent coverage, and a tester without the developer's view of the architecture. His fix is to reuse the API tests as perf tests, like turning a road car into a rally car.

Tool sprawl (load tool, metrics store, dashboards, glue code) gets one answer: containerize the whole setup and develop it locally like code, so the same stack runs on a laptop and in staging.

## The Perfiz demo

Perfiz, which his team built on those principles, takes a Karate feature file and runs it as a Gatling simulation via the Karate-Gatling integration, configured with a YAML file and no Scala. Metrics go to Prometheus and the results show up in Grafana in real time. The demo uses the Karate demo Spring Boot project: init, point the YAML at the greeting feature, start the stack in Docker, run the test, and watch one constant user for 30 seconds then three for 15 seconds appear in Grafana. API test to performance test in about five minutes.

## A template for scientific rigor

He closes on mindset: performance testing as a learning activity through spikes, not a verification step at the end. His continuous evaluation template lists the problem, baseline and target KPIs, the hypotheses, one falsifiability and one verifiability experiment per hypothesis, and the validated learning. Walking it through the cache example uncovers a near-100% miss rate from a TTL that's too short, then 40% misses from evictions, tested locally by shrinking the cache rather than growing it, before the target 10x on staging.

## Who should watch

Developers and performance testers tired of hardening sprints, and teams using Karate who want load testing almost for free. The falsify-locally idea is worth the time even if you never touch the tool.

## Related Conf42 talks

- Stefano Doni on [ML-driven automated performance tuning](https://www.conf42.com/Site_Reliability_Engineering_2021_Stefano_Doni_MLdriven_automated_performance_tuning), from the same event.
- Adelina Simion and Andy Kuszyk on [load testing with f1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1).
- Pablo Chacin on [shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing).

[Watch Hari Krishnan's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing)

[Watch the talk on YouTube](https://youtu.be/iIr5xgwJWAI).

## Watch the talk

[Shift Left your Performance Testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
