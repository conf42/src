# Deep health checks need a fail-open escape hatch

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/deep-health-checks-fail-open

In short: Andrew Robinson (AWS) at Conf42 Cloud Native 2021 on deep health checks, soft dependencies with static fallbacks, and when a load balancer should fail open

A health check that only returns 200 tells you the process is up. A health check that also calls your dependencies tells you much more, and can take your whole fleet down when that dependency gets slow. At Conf42 Cloud Native 2021, [Andrew Robinson](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management), Principal Solutions Architect on the AWS Well-Architected team, walked through both sides of that trade with a small Python web app and the load balancer setting that rescues it.

## The demo workload

The app is a recommendation engine: users come in through an internet gateway to an Elastic Load Balancer, which spreads requests over three EC2 instances in an Auto Scaling group, one per availability zone. Recommendations come from an external API backed by Amazon DynamoDB, reached through NAT gateways, one per zone, so a network failure in one zone does not cut the others off. Moving the recommendation call outside the app is the first, simplest piece of loose coupling. Queues or streams would go further.

## From shallow to deep health checks

The shallow version answers the load balancer on a health check path with HTTP 200. It proves the instance and the application are running and nothing more.

The deep version sets an is-healthy flag to false first, then calls the recommendation service inside a try block as part of the check. Only a valid response flips the flag. Healthy returns 200 with some metadata. Anything else returns a 503 with the exception traceback, so whoever looks at the failure has something to go on. The load balancer marks that instance unhealthy and stops sending it traffic. Andrew Robinson said at Conf42 Cloud Native 2021: "This is a behavior that we call fail closed."

## Why would you ever send traffic to unhealthy instances?

Because a deep check couples every instance to the same dependency. If that dependency is slow, instances start flapping, and the failure-count threshold that would replace a single bad host never trips cleanly. In his words, "you may end up with all of the instances flapping at the same time, all go unhealthy at the same time, and then your application isn't available."

So when every target in the pool fails its check, the load balancer fails open and sends requests to all of them. That is the safety net: automation handles single failures, and when everything looks broken at once, the system keeps serving and a human gets to diagnose it. He pairs it with rate-limited thresholds or circuit breakers to turn the automation off before it removes the whole fleet. Test both checks, the shallow and the deep one, and test the failure modes of each.

## Hard dependency, soft dependency, I Love Lucy

The same thinking applies to the request path. Calling the recommendation API directly makes it a hard dependency: if the call fails, the user gets a 502 or 503 and the page is dead. Wrapping it in a try block with a fallback makes it soft. When the call fails, the app serves a predetermined static answer, and his choice of default is excellent: "we'd recommend the tv show I love Lucy to them."

The page also tells the user the recommendation is not personalised right now and shows the error code. Nobody gets their perfect show, but everyone gets a working page, and in a larger application the rest of it keeps working too.

## The rules he leaves you with

- Components should keep working, degraded, when their dependencies are unhealthy. No dynamic answer, then a static one.
- Health checks belong at the application layer (the data plane), not on the underlying infrastructure.
- Fail closed for one bad instance, fail open when all of them fail.
- Use multiple layers of checks, from lightweight to deep, because servers and software fail for very different and very weird reasons.
- Put tracebacks in error responses to cut the cognitive load on the engineer on call.

## Who should watch

Anyone who owns a load balancer config or has written a health endpoint and wondered what it should actually check. The code is short and explained for non-developers. The full architecture and code live in the open-source AWS Well-Architected labs on GitHub, part of a collection of over 100 labs, and he points to the Amazon Builders' Library article on implementing health checks for more depth.

## Related Conf42 talks

- Eduardo Janicas on [static stability with availability zones](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability), the AWS design pattern one level down.
- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong) at Conf42 Chaos Engineering 2023.
- Uma Mukkara on [reliability of cloud native systems](https://www.conf42.com/Cloud_Native_2021_Uma_Mukkara_reliability_cloud_native_systems), also at Conf42 Cloud Native 2021.

[Watch Andrew Robinson's talk](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management)

[Watch the talk on YouTube](https://youtu.be/ltOeI7W2Gok).

## Watch the talk

[Improving reliability using health checks and dependency management](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
