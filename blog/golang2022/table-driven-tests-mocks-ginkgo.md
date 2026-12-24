# Go testing from first test to Ginkgo, minus the copy-paste

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/table-driven-tests-mocks-ginkgo

In short: Francisco Daines (Walmart) at Conf42 Golang 2022 on Go unit testing basics, table-driven tests, testify mocks, test packages and BDD with Ginkgo

If your Go test file is the same function copy-pasted forty times with different numbers, this talk is your intervention. At Conf42 Golang 2022, Francisco Daines, Principal Software Engineer at Walmart and maintainer of the Arch-Go architecture testing tool, walked through testing in Go from the first `go test` to behaviour-driven development with Ginkgo and Gomega, with live demos at every step.

It is a 101 and says so in the title. It is also a well-ordered one, and the section on where to put your test files is worth it even for people who have been writing Go for years.

## Why bother: the death spiral

Daines opens with Kent Beck's "no time for testing" death spiral from *Test-Driven Development: By Example*: more stress means less testing, less testing means more errors, more errors mean more stress. Automated tests break the loop because the computer can rerun the same battery in seconds after every change.

He also gives the two arguments that work on non-engineers: fewer production errors save money, and shipping more often with higher quality keeps customers. On strategy, he shows Mike Cohn's testing pyramid next to Kent C. Dodds' testing trophy and declines to crown a winner. "There is no rule of thumb to select the right testing approach," Francisco Daines said at Conf42 Golang 2022.

## The standard library goes a long way

Everything starts with the built-in `go test` tool and the `testing` package, nothing to install. The first demo is an `AddNumbers` function: a file ending in `_test.go`, a function starting with `Test`, and a check that fails. He then swaps the bare fail call for `t.Errorf` so the failure tells you expected 55, got 56, on which line.

Next comes the fix for copy-paste tests: table-driven tests. Define a slice of structs with inputs and expected results (1, 2, 3 gives 6; 1 and 100 give 101; an empty input gives 0), loop over it, and run each row as a subtest with `t.Run`. Adding case number 101 becomes one line. He names each subtest after its input, so a failure points straight at the offending row.

He also covers testable examples: functions named `Example...` that print to standard output, are checked against an `Output` comment, and show up on the package's Go documentation page with a runnable playground. Tests and documentation in one function.

## Assertions and test doubles, via testify

For assertions he prefers testify. The demo highlights the difference between `assert.Equal` on two slices, which cares about order, and `ElementsMatch`, which does not, plus `Contains` and friendlier failure output.

The test doubles section lists the five variants (dummy, fake, stub, spy, mock) and then makes the design point that actually matters: you can only stub a dependency cleanly if your business code depends on an interface, not on a concrete SQL driver. With that in place, a stub is just a struct in the test file that satisfies the interface. Mocks go one step further with testify's `mock` package: bind specific inputs to specific return values, limit how many times a call may happen, and fail the test when the code calls the mock with arguments nobody configured.

## Where should test files live?

Go convention puts tests in the same directory and the same package as the code, and the compiler leaves `_test.go` files out of builds. Daines recommends the other allowed option: same directory, but a separate package with the `_test` suffix. That way the tests can only reach exported functions, so you test the package's public interface, and you drop back to the internal package only when a private function genuinely needs exhaustive tests.

## BDD with Ginkgo and Gomega

The closer is behaviour-driven development, aimed at the gap between acceptance criteria written in human language and tests written in code. His example is a user story about a dean checking scholarship eligibility (medicine students with a GPA over 80 qualify), turned into `Describe`, `Context` and `It` blocks with Gomega expectations, so each test reads like its acceptance criterion.

## Who should watch

Go newcomers, and teams where testing is still the thing that happens when there is time. Experienced gophers can skip to the test-package and mocking sections.

## Related Conf42 talks

- Francisco Daines on [using Arch-Go to test your architecture](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation) at Conf42 Golang 2021.
- Mohammad Quanit on [test-driven development in Go](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development).
- Julien Breux on [testing with Testcontainers in Go](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) at Conf42 Golang 2024.

[Watch Francisco Daines's talk](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101)

[Watch the talk on YouTube](https://youtu.be/VlI7Ke9JYV4).

## Watch the talk

[Testing in Go: 101](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) at Conf42 Golang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
