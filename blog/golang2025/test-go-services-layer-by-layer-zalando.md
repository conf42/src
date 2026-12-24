# Test Go services layer by layer, against a real Postgres

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/test-go-services-layer-by-layer-zalando

In short: Nikolay Kuznetsov of Zalando at Conf42 Golang 2025 on testing each layer of a Go service with Testcontainers, mockery, httptest, go-cmp and gofakeit.

A mocked database will happily accept SQL your real one rejects. At Conf42 Golang 2025, [Nikolay Kuznetsov](https://www.conf42.com/Golang_2025_Nikolay_Kuznetsov_testing_go_services), Senior Golang Software Engineer at Zalando in Helsinki, showed how he tests a Go service one layer at a time: repositories against a real Postgres in a container, business logic against generated mocks, and HTTP handlers and routers with `httptest`, each with the library that makes it pleasant.

His running example is a shopping cart for Zalando's pre-owned business, where every item is unique, built with Postgres, the pgx driver and the Gin framework in a hexagonal layout: domain in the middle, ports as interfaces, adapters for the database and HTTP. Nikolay also maintains pgx-outbox, a transactional outbox library for pgx, so the Postgres focus is not an accident.

## Trophy, not pyramid

He starts with the testing trophy, which argues for more integration tests than the classic pyramid allows, because running real dependencies in containers is now cheap and unit tests tend to couple tightly to code. The trophy also adds a static layer at the bottom: linters catching what tests never should have to.

Then four principles for the rest of the talk: test layer by layer, use table tests everywhere, compare every field of the result rather than one or two, and feed tests randomised data instead of the same hardcoded values.

## Repositories get a real database

For the repository layer, the rule is to test against the same Postgres version you run in production, started from Go code so its lifecycle is tied to the tests. Nikolay uses testcontainers-go, which ships modules (he counts more than 30) including Postgres and LocalStack for AWS services like SNS, SQS and S3. A few lines start the container with the right wait strategy and init scripts, and the module hands back a connection string on a random local port, so suites can run in parallel without colliding.

Where to start the container? He recommends testify's `suite` package: `SetupSuite` starts Postgres and builds the pgx pool and repository once, `TearDownSuite` terminates it. He finds that cleaner than `TestMain` or `sync.Once`, and cheaper than a container per test. Even if you forget the teardown, Testcontainers' Ryuk sidecar cleans up stray containers after the run.

For assertions he reaches for go-cmp, which he describes as semantic equality and more powerful than `reflect.DeepEqual`. Its options do the fiddly parts: ignore a `CreatedAt` field, treat nil and empty slices as equal, handle unexported fields, or supply a custom comparer for currency values.

## Services get mocks, handlers and routers get different tests

At the service layer, depend on interfaces and generate mocks. Nikolay notes that golang/mock is deprecated, Uber's fork is incompatible with it, and mockery is now the popular choice: it generates testify-style mocks from interfaces via `go:generate`, with a simpler API. Each table-test case gets its own mock setup function, and `AssertExpectations` at the end confirms the calls happened.

For test data he likes gofakeit, which generates UUIDs, prices, currencies and much more. Because the values change on every run, it occasionally finds a bug a fixed fixture would have hidden.

At the HTTP layer he separates two kinds of test on purpose. Handler tests go deep: build a Gin context from an `httptest` recorder, inject the mocked service, and check status codes, error handling and the decoded body with go-cmp. Router tests stay on the happy path and check the wiring: the route path, parameter extraction and middleware.

He closes with coverage reports (local HTML, or Coveralls for open source), Pact Go for contract tests across services, and testifylint, a linter that flags misuse of testify's `assert` and `require`.

## Who should watch

Any Go developer whose test suite is either all mocks or all end-to-end. It is one of the most code-heavy talks of Conf42 Golang 2025, and you can lift the patterns straight into a service.

## Related Conf42 talks

- [Delightful integration tests in Go applications](https://www.conf42.com/Golang_2025_Manuel_de_la_Pena_testing_go_integration) by Manuel de la Peña, from the same conference and the Testcontainers side of the fence.
- [How to test your code with Testcontainers in Go, and create your first test container](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) by Julien Breux, a hands-on starter.

[Watch Nikolay Kuznetsov's talk](https://www.conf42.com/Golang_2025_Nikolay_Kuznetsov_testing_go_services).

[Watch the talk on YouTube](https://youtu.be/AhfCgPbwjG4).

## Watch the talk

[Practical guide to testing Go services](https://www.conf42.com/Golang_2025_Nikolay_Kuznetsov_testing_go_services) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
