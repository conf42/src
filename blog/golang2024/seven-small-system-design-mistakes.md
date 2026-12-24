# Seven system design mistakes that look fine until traffic shows up

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/seven-small-system-design-mistakes

In short: Kirill Parasotchenko (Delivery Hero) at Conf42 Golang 2024 on idempotency keys, outbox queues, jitter, rate and body limits, and retries with backoff

Most outages in distributed systems are not exotic. Kirill Parasotchenko, Senior Software Engineer at Delivery Hero, spends his Conf42 Golang 2024 talk on seven mistakes that every service team makes at least once: missing idempotency keys, network calls inside database transactions, clients that all wake up at the same minute, no rate limiter, no request size limit, no retries, and retries without backoff. Each one gets a small diagram, the failure mode, and the fix.

It is a short, brisk talk, closer to a checklist with worked examples than a lecture, and that is its appeal.

## Why does a retried request count twice?

The first example is an advertisement service that records ad impressions and forwards them to an external ad service, which increments a counter. Latency spikes between that service and its database, the user's client gives up after the counter was already incremented, and retries. The second attempt succeeds too. One impression, a counter of two.

The fix is an event ID: a unique ID per impression, separate from the ad ID, passed all the way downstream so the database can deduplicate. The ad ID says what was shown; the event ID says which showing this is.

## Don't hold a database connection while you wait on someone else's API

Mistake two is a transaction that inserts an ad campaign and then makes a POST to an external service before committing. It works in testing. Under load, with a slow external dependency, every in-flight request pins a pooled connection until the remote call returns, and the pool runs dry.

His fix is a queue, and the simplest one is a table in the same database: insert the campaign and create a job row in one transaction (two SQL statements against one database, so the transaction is safe again), then let a worker pick up the job and call the external service. You trade immediate consistency for eventual consistency and get your connection pool back.

## Two million clients and one cron expression

The third case is a client app that checks for new plugin versions. Organically, that load spreads over the day. Hardcode the check to a fixed time, and all 2 million clients in his example hit the service in the same instant, which is a load test nobody scheduled. The fix: each client picks a random time.

Because you don't always control the clients, the fourth mistake is having no rate limiter in front of the service: a global cap on requests per second, plus per-user limits so one noisy client can't starve the rest, whether the cause is a DDoS or bad client design.

## Rate limits don't stop a 5 GB request body

Limiting the number of requests says nothing about their size. His Go example is a POST handler that reads the whole body into memory; send it 5 GB and the likely outcome is an out-of-memory crash. A single line of Go that caps the body at 500 KB fixes it, and the oversized client gets an error instead of taking the process down.

## Retries need backoff, and backoff wants jitter

Requests to external services fail for boring reasons, so no retries means a high error rate and a poor user experience. But hammering a struggling dependency is worse. Kirill Parasotchenko said at Conf42 Golang 2024 that retrying without backoff against an overloaded service means "we are making things worse, not better, because we don't let the service recover."

He closes with four backoff strategies: linear (a constant wait, say one second), linear with jitter (one second plus a few random milliseconds), exponential (1, 2, 4, 8 seconds), and exponential with jitter. The jitter variants exist for the same reason as the random check-in time earlier: to stop many clients retrying in lockstep.

## Who should watch

Engineers early in their backend careers, and anyone preparing for a system design interview, will get the most from it. Seasoned SREs will recognise every incident and can use it as a ten-minute refresher to send to a new teammate. Apart from the body-limit snippet, it is language-agnostic.

## Related Conf42 talks

- Ivan Lemeshev on [keeping services resilient during traffic spikes](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) at the same event.
- Suraj Modi on [backoff and system resilience](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) at Conf42 Rustlang 2024.
- Rehana Sultana Khan on [rate limiting](https://www.conf42.com/JavaScript_2025_Rehana_Sultana_Khan_rate_limiting_cost).

[Watch Kirill Parasotchenko's talk](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes)

[Watch the talk on YouTube](https://youtu.be/zi0X30n5QQI).

## Watch the talk

[System Design: Simple But Common Mistakes](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
