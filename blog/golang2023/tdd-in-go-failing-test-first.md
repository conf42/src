# TDD in Go starts with a test that is supposed to fail

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/tdd-in-go-failing-test-first

In short: Mohammad Quanit (timegram) at Conf42 Golang 2023 on test-driven development with Go's testing package, httptest and table-driven tests

Most teams write the code, then the tests, then discover the edge case in production. At Conf42 Golang 2023, Mohammad Quanit, Product Engineering Manager at timegram, makes the beginner's case for flipping that order in Go, and shows the three testing styles you need to start: plain unit tests, HTTP handler tests with `httptest`, and table-driven tests. Every demo includes a deliberately failing assertion, which is the most TDD thing about it.

This is an introduction, and it says so. If you already write table-driven tests every day, skip to the frameworks and best practices at the end.

## Why bother writing tests first?

His argument is that writing the test first forces you to think like the user of the code and enumerate the cases a feature has to cover before you build it. That catches errors earlier, keeps code modular and refactorable, and cuts debugging time because you already know where the failure can hide. He also says it plainly: "TDD is not just part of merely testing mechanism." It is a way of designing software, a mental model that feels overwhelming at first and gets easier with practice on side projects.

The motivations on his list: a shorter feedback loop when requirements change (you tweak the existing test rather than writing a new one), a lower cost of change, and confidence that a shipped feature does what it should. His team at timegram had just started adopting TDD on their own product. "Test cases should be mandatory for every company," he says.

The cycle itself is the familiar one: write the test, watch it fail, write the production code, run everything, then refactor either side.

## What does the built-in testing package give you?

More than people remember. Tests live in files ending in `_test.go`, functions start with `Test` and take a `*testing.T`, and `go test` finds and runs them. `-v` shows each step, `-cover` reports coverage, and the same package runs benchmarks for performance work.

His first demo has a `HelloWorld` function and a `Sum` over a slice. The `Sum` test passes in five numbers that add up to 15 and asserts 16, so `go test -v` shows one pass and one failure reported through `t.Errorf`. He uses `t.Run` for subtests to keep cases separated.

## How do you test an HTTP handler?

With `net/http/httptest`. His service uses gorilla/mux and has a handler that returns posts from a public JSON API. The test builds a request with `http.NewRequestWithContext`, creates an `httptest.NewRecorder` (a `ResponseWriter` that records what the handler wrote), calls `ServeHTTP` on the handler, decodes the body and checks that exactly 100 posts came back. Change the expectation to 101 and the test fails with a clear message. The same approach covers status codes and specific fields.

One caveat a reviewer would raise: because the handler fetches from a live public API, this is closer to an integration test. In a real TDD loop you would stub that dependency, which is exactly what his later advice on mocks is for.

## Why do gophers love table-driven tests?

Because adding a case becomes one line. He defines a slice of structs with a description, two inputs and an expected value, loops over it with `range`, and runs each entry under `t.Run(tc.description, ...)` so every case shows up by name in the output. One plus two and three plus four pass. He adds ten plus 45 expecting 70, and the output tells you exactly which row broke and that it got 55.

## Which frameworks and practices does he recommend?

For when the standard library feels thin: Gomega for matchers, GoCheck as a richer testing library, Testify for assertions and mocks, GoMock for dedicated mocking, and Ginkgo for BDD-style specs.

His best practices: write the test before the code, keep tests small and focused, run `go test -v`, mock dependencies to simulate real behaviour, check `go test -cover`, automate tests in CI, and keep tests updated whenever requirements or library versions change.

## Who should watch?

Developers new to Go or new to TDD who want a guided tour of the standard tooling in one sitting. Experienced gophers will find little new, but it is a good link to send a junior colleague.

## Related Conf42 talks

- Ivan Pesenti on [building a complex app with TDD](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd) at the same event.
- Francisco Daines on [testing 101](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) at Conf42 Golang 2022.
- Julien Breux on [testing with Testcontainers](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) at Conf42 Golang 2024, for when the dependency should be real.

[Watch Mohammad Quanit's talk](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development)

[Watch the talk on YouTube](https://youtu.be/mLuqyFSyBaU).

## Watch the talk

[Test Driven Development & Golang](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
