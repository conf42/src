# Do as much reliability engineering as you need, and no more

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/availability-reliability-intermittent-networks

In short: Brian Loomis of Progress Chef at Conf42 Golang 2025 on designing availability and reliability into a distributed job runner that spans flaky networks.

Every customer of a distributed SaaS eventually asks the same thing: what happens to my jobs when the network between you and me goes down? At Conf42 Golang 2025, Brian Loomis, Director of Architecture at Progress, answered it with the process his team used while taking Chef's new DevOps job platform from MVP to a SaaS launch on AWS, and his rule is to engineer exactly the availability your customers will pay for.

This is a long, methodical talk, and it is the one to bookmark if you are about to write your first SLA. It stays high level about Chef internals but is specific about method.

## Availability and reliability measure different doors

Brian separates the quality attributes carefully. Availability is the front door: can the system accept a request for a given share of the operating period, even if processing is delayed behind it? Reliability is the whole business process: does the job, order or payment complete correctly, or end in a known error the user can act on? He measures them at different points: the job submission API for availability, the agent reporting back a finished job for reliability.

The arithmetic matters too. Dependencies in series multiply, so two components at 80% and 85% give you 68%; redundant components in parallel push the number up. Manual recovery, he notes, can get you to two nines, but four nines needs automated recovery and monitoring at several layers. RPO and RTO then decide whether an active-passive failover even fits inside your downtime budget.

## FMEA, without the dread

The design loop is: draw the system and the business process, set goals as an SLA or measurable targets, brainstorm failures with failure modes and effects analysis, change the design using known patterns, test, monitor, and feed root cause analyses back into the next design cycle. His FMEA tip is simple: list failures layer by layer first, and only then rank them by likelihood and start solving. He walks a retail example where online orders and in-store pickup both depend on a bank in a third environment, and points to the Square outage of 2017 and Chick-fil-A in 2021 as case studies.

## Software patterns, in order of cost

His ladder of software techniques starts cheap: let the user retry, then standardize error handling, since an uncaught panic is one of the common ways Go programs fall over. Then store and forward, where the API writes the request to disk before starting a long-running operation so it can restart from the original request. Then backoff and retry, circuit breakers, bulkheads and fallbacks with compensating transactions.

Idempotency gets a good explanation through the payment example: retrying a read is harmless, retrying a charge is not, so you add a transaction reference the processor can recognize. For the Chef job runner that means jobs in flight during an outage are handled deterministically and not reintroduced on recovery. The agents on customer servers also send a regular heartbeat so the backend knows they are alive.

## Go has a community, not a Polly

Brian's point about the ecosystem is candid: .NET has Polly, while Go has a long list on Awesome Go, some of it maintained by a single developer. Netflix's Hystrix port is the reference design but probably too big a hammer; lighter libraries cover circuit breakers, retries and bulkheads. Pick the one that fits your team's Go style and use goroutines idiomatically, because it will end up in many places in your code.

## Test it before you promise it

Testing closes the talk: k6 for load, a look at failpoints, Chaos Monkey for injecting failures, synthetic transactions, and canary tenants that exercise the whole path in production. Metrics in Prometheus and Grafana from day one, because logs alone are a needle in a haystack once many tenants share a system.

## Who should watch

Architects and SREs who owe someone an SLA, and Go teams choosing resilience libraries. His four takeaways are worth the time on their own: you need both infrastructure and software patterns, borrow from systems bigger than yours, do as much as you need and no more, and never advertise an SLA you have not tested.

## Related talks

- [Fred Moyer on SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- [Suraj Modi on exponential backoff in distributed computing](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) at Conf42 Rustlang 2024.
- [Brian Loomis on OpenTelemetry for business insights in Chef360](https://www.conf42.com/Cloud_Native_2025_Brian_Loomis_observability_insights_telemetry) at Conf42 Cloud Native 2025.

[Watch Brian Loomis's talk](https://www.conf42.com/Golang_2025_Brian_Loomis_cloud_platforms_resilience), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/I2wzU9gzRI8).

## Watch the talk

[Surviving the Real-World: Building Resilient Cloud-Native Platforms for Intermittent Networks](https://www.conf42.com/Golang_2025_Brian_Loomis_cloud_platforms_resilience) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
