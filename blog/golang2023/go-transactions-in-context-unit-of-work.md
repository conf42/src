# Hide the transaction in the context, keep the repository clean

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-transactions-in-context-unit-of-work

In short: Ilia Sergunin (Avito) at Conf42 Golang 2023 on transaction management in Go with repositories, a context-based transaction manager and unit of work

Every Go repository pattern tutorial looks clean until the second table, and then `*sqlx.Tx` starts leaking into every method signature. At Conf42 Golang 2023, Ilia Sergunin, Senior Software Engineer at Avito, walks one shop example from a naive repository to nested transactional use cases. His answer is to store the transaction in `context.Context` behind a transaction manager, and to reach for unit of work when business transactions run long.

Avito runs Go in more than a thousand microservices and handles about 300 million visits a month. His team's own domain, reselling smartphones, has more than 20 states between seller and buyer, so the problem is not academic.

## What should a repository hide?

Saving, loading and mapping, so use cases think about the domain and not the database. One repository per model, because a repository that handles several models becomes a super-repository that is hard to change and test. His `User` has a nested `Profile` in the domain, but they are two tables in the database, and the repository converts between the two views. That alone needs a transaction, so a failure between the two writes cannot corrupt data.

## How does the transaction leak?

Step by step. Registration must save the user and publish a message to a queue, so it begins a transaction and passes `tx` into the repository and the publisher. The repository interface now knows about database transactions. Then the business adds checkout without registration, a use case that calls the registration use case. Now each use case needs if/else logic to decide whether it owns the transaction or joined one. "But as we know, with great business logics comes great legacy."

His wish list: a simple repository with no transaction argument, nested transactional use cases, transaction control hidden away, and a database you can swap without rewriting use cases.

## Which fixes don't work?

He tries them in order. A `WithTransaction` closure removes the begin/commit/rollback boilerplate but still ties use cases to `sqlx.Tx`. A factory method that returns a repository bound to a transaction adds a temporal dependency: call it in the wrong order and you are outside the transaction. Reflection that injects the transaction into repositories works, but reflection is no golden path and the transaction still travels through use cases.

Other languages don't help much. SQLAlchemy passes the session explicitly. Django and PHP use globals because each request gets its own thread or process. Java and C# use thread-local storage. Go has no goroutine-local storage, getting a goroutine ID takes hacks that a new release could break, and the Go team discourages it on purpose.

## Why is context the right place?

Because request-scoped values that die with the request are the accepted exception to the advice against storing anything beyond primitives in a context. The transaction manager checks the context for an active transaction, starts one if there is none, and puts it in the context. Repositories pull the transaction from the context, or fall back to the plain DB connection, through a small getter interface. Nested use cases join the outer transaction automatically.

To make it testable he turns the closure into a `Manager` interface with `Do` and `DoWithSettings` (nested transactions, read-only, timeouts), a generic `Transaction` interface, and per-database settings. A generic `TxDecorate[In]` wraps any use case that follows one convention, a `Handle` method taking an args struct, so transaction handling disappears from use case bodies entirely. The result is Avito's go-transaction-manager library, with adapters for `database/sql`, sqlx, GORM, MongoDB and Redis.

## What does it cost?

He is candid about the drawbacks. It needs Go 1.13 or newer. Other drivers need their own adapter, about 70 lines each. The overhead is about 17%, or roughly 5 microseconds, on an in-memory SQLite benchmark. A benchmark against sqlmock showed only 3.4%, but mostly because the mock is slow, and against file-backed MySQL the overhead disappears into I/O. You must pass context everywhere. And long business transactions are out, because a database transaction holds a connection. In his line count comparison the manager wins once you pass about 1.8 nested scenarios.

## When do you need unit of work?

When a business transaction must span slow calls, such as an external service. Martin Fowler defines the pattern as "maintaining a list of objects affected by a business transaction and coordinating the writing out of changes and the resolution of concurrency problems." In Go that means `RegisterNew`, `RegisterDirty`, `RegisterClean`, `RegisterDeleted`, `Commit` and `Rollback`. Commit opens one short database transaction and writes everything in batches, so updates stay atomic.

The catch is complexity: a full version needs an identity map, a mapper registry and data mappers, plus a plan for auto-increment IDs (generate them in the app). His simplified version just queues callbacks and fits on two slides. For SQL databases he points to `freerware/work`.

## Who should watch?

Backend engineers building service layers in Go who have felt `tx` creep through their code. Dense slides, but every step is motivated by a concrete business change.

## Related Conf42 talks

- Ilya Kaznacheev on [DDD and state machines](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) at Conf42 Golang 2021.
- Herve Ah-Leung on [successful Go for microservices architecture](https://www.conf42.com/Golang_2022_Herve_AhLeung_successful_microservices_architecture) at Conf42 Golang 2022.
- Abhishek Gupta on [Go and Redis](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) at the same event.

[Watch Ilia Sergunin's talk](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern)

[Watch the talk on YouTube](https://youtu.be/aRsea6FFAyA).

## Watch the talk

[Transaction Management and Repository Pattern](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
