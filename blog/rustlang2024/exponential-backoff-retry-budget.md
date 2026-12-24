# Retry with backoff, jitter and a budget, not in a loop

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/exponential-backoff-retry-budget

In short: Suraj Modi (Uber) at Conf42 Rustlang 2024 on exponential backoff with jitter and a retry budget that took a MySQL-backed service to five nines

A failed call is not a failed request, as long as you retry it politely. At Conf42 Rustlang 2024, Suraj Modi, a software engineer at Uber, shows how exponential backoff with jitter, plus a clear idea of how much time the caller has left, lifted a MySQL-backed Uber Eats service to five nines of availability inside a 100 ms latency SLA.

The code on his slides is Rust. The idea is not. Modi says as much: the concept is ubiquitous and does not depend on the language.

## An orchestrator that does not give up on the first error

Modi's example is the Uber Eats home feed. Your phone sends one request to an orchestrator, which fans out to data providers: one for the stores near your geohash, one for whether each store can take an order right now, one for the deals in the area. The first two answer. The third returns an error.

The orchestrator has two options. It can fail the whole request and make the client retry, which throws away the work the first two providers already did. Or it can retry only the failed call after a short delay. If the second try fails as well and the third succeeds, the client never learns anything went wrong. The feed loads a little slower, and nobody refetches the stores or the orderability status.

## Five knobs, and one of them is a function

The retry wrapper he shows takes the call itself (a gRPC call, an HTTP call, a database query) and a handful of parameters:

- the maximum number of attempts;
- an initial delay before the first retry;
- a maximum delay, so waits cannot grow without limit;
- a jitter factor that adds randomness to every delay;
- a function that decides whether the error is worth retrying at all.

Linear backoff, Modi explains, means waiting five seconds, failing, and waiting five seconds again. Exponential backoff retries early and then spaces attempts further apart, so you recover fast from a blip without hammering a struggling service. The jitter matters just as much: if ten callers hit the same upstream together, you do not want ten synchronized retries arriving at the same instant, because that may leave the upstream in a state where it cannot recover.

## Whether an error is retriable is a product decision

The retry predicate is the part people skip. A 404 on a store lookup usually means stop. But in an eventually consistent system, where a write reached the leader and the followers have not caught up, the first two reads can return not found and the third can succeed. Modi's point is that this totally depends on how you built the system.

He walks through the usual HTTP suspects: 408 is a transient server condition, 429 means you are being rate limited and should come back after the rest of the traffic has been served, 502 may be an upstream problem. A 500 is a judgement call. None of these lists are prescriptive, he says, they are guides.

## The request is a time budget

The idea worth stealing is his framing of the deadline. In his words: "every time you get a request, you can think about it as the client giving you a budget." If the client allows five seconds and the first error comes back after one, there are four seconds left for retries before you must answer.

He applied this to a service that renders the skeleton of a store: a tree of UUIDs for sections, subsections and items, later hydrated with details. It ran on a database built on top of MySQL and took requests in the hundreds of thousands. Without retries, every database error became a failed request and availability suffered. After adding exponential backoff, Modi reports availability rose to five nines while staying within a 100 millisecond latency SLA.

## Nobody can hand you the right numbers

Initial delay, maximum delay, attempt count: how do you pick them? Modi is blunt that you cannot look them up. His advice is to build a simple load test against the service you depend on, watch how it behaves under each kind of error, and tune from there. "This is something that you discover with trial and error."

## Who should watch

Anyone with a retry loop in production, whether it is written in Rust, Go or Java. It is a compact talk, so a good first look at the topic rather than a long deep analysis. It will not teach you Rust, and it does not claim to. You will leave with a checklist for any retry wrapper and the budget habit.

Pair it with [Vishnu Chilukoori and Srikanth Gangarapu on Rust in data engineering](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming) if you want the Rust side of heavy-traffic pipelines, or with [Venkatesh Kunchenapalli (Flexport) on platform engineering](https://www.conf42.com/Rustlang_2024_Venkatesh_Kunchenapalli_platform_engineering_devops_experience) if you are the one who has to roll such a wrapper out to every team.

[Watch Suraj Modi's talk](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing)

[Watch the talk on YouTube](https://youtu.be/koRM1AqjZkU).

## Watch the talk

[Boosting System Resilience with Exponential Backoff in Distributed Computing](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
