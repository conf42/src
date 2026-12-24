# Chaos testing belongs in your load tests, not just in production

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-testing-belongs-in-your-load-tests

In short: Pablo Chacin (Grafana Labs / K6) at Conf42 Chaos Engineering 2023 on shifting chaos testing left into k6 tests developers already write

Most catastrophic failures in distributed systems come from error handling code nobody tested. Pablo Chacin, Technical Lead for Chaos Engineering at Grafana Labs / K6, used his Conf42 Chaos Engineering 2023 talk to argue that chaos testing should move left, into the load and functional tests developers already run, and showed how the k6 disruptor extension injects faults straight from test code.

The pitch is modest on purpose: before you break production on a Tuesday, check that your service survives the incident you already had.

## Why not just do chaos in production?

Chacin does not argue against production experiments. "Nothing can substitute testing this real stuff," he says. His problem is the adoption bar. He lists four obstacles: experimenting in production assumes battle-tested procedures many teams do not have, the blast radius of killing instances or disrupting the network is hard to predict, results are hard to reproduce, and the tools seem built by and for SREs and DevOps engineers, so developers cannot use them on their own.

Learning from real incidents has its own limits. They are stressful, unpredictable, and you do not get to choose what or when you learn. Game days help, but only for failures you can already imagine.

## Does testing known faults actually help?

This is the honest question at the centre of the talk: if modern systems fail in unpredictable ways, is testing predictable faults in staging just false confidence? Chacin answers with the 2014 USENIX OSDI paper by Yuan et al., *Simple Testing Can Prevent Most Critical Failures*. In that study, 92% of catastrophic failures came from incorrect handling of non-fatal errors, and in 58% of cases the fault could have been caught by simple testing of the error handling code.

The study gets better (or worse, if it is your code). In 35% of cases the error handler fell into one of three patterns: it overreacted and aborted the system on a non-fatal error, it was empty or only logged, or it carried a FIXME or TODO comment. Everyone has written at least one of those this year.

So chaos testing shifts the emphasis from experimentation to verification: from hunting unknown faults to making sure known ones are handled. He frames four tenets: incremental adoption, application-centric testing (faults described as latency and error rates, not infrastructure), chaos testing as code in the tools developers already use, and controlled, reproducible faults with a small blast radius. As he put it, "You cannot be confident from flocky test" - flaky chaos is just noise.

## The Sock Shop incident, replayed in k6

The demo uses the Sock Shop, a polyglot microservices e-commerce demo on Kubernetes. The invented incident: long-running queries overload the catalog database, adding up to 100 milliseconds of latency and some HTTP 500 errors. The catalog team fixes the root cause; the front end team wants to know how its own service copes.

The baseline is a plain k6 load test in JavaScript against the front end: zero errors, about 50 milliseconds of latency. Then the same test gets a second scenario that calls the disruptor, which installs agents in the pods behind the catalog service and injects 100 milliseconds of extra latency plus 10% HTTP 500 responses for the duration of the test. No extra tooling, no separate pipeline: the fault lives in the test file.

The result: latency up by the injected 100 milliseconds and an error rate at the front end of almost 12%. The front end was passing the catalog's errors straight through, with no retries. "I wouldn't be surprised if we find a two to comment in the error handle code," Chacin said at Conf42 Chaos Engineering 2023 - the transcript garbles "TODO", but the joke lands.

From there, the team can add retries, raise the error rate in the test and tune the fix before it turns into a retry storm.

## Who should watch

Developers and QA engineers who own a service but not the chaos tooling, and SRE teams trying to get product teams to care about failure handling. It is a short, clear talk with one worked example, not a tour of the disruptor's internals. If you already run k6, this is the cheapest chaos experiment you will ever set up.

## Related Conf42 talks

- Harsh Mishra on [shift-left chaos testing](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing) at Conf42 DevOps 2024.
- Hari Krishnan on [shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) at Conf42 SRE 2021.
- Kennedy Torkura on [fault injection](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection) at Conf42 Chaos Engineering 2021.

[Watch Pablo Chacin's talk](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing)

[Watch the talk on YouTube](https://youtu.be/Lxtr9h0Xkqc).

## Watch the talk

[Shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
