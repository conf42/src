# From go mod init to a scratch container in one sitting

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/go-basics-to-scratch-container

In short: Huseyin Babal (Hazelcast) at Conf42 Golang 2021 on Go basics for beginners, from modules and table tests to cross-compiled binaries in Docker

Most Go intros stop at Hello World. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners), Huseyin Babal, Software Development Team Lead at Hazelcast Cloud, runs the whole beginner loop in one session: start a module, write variables and functions, test them with table tests, measure coverage, and ship a binary in a multi-stage Docker build on a scratch image. It is a 101, and a well-ordered one: theory first, then the same steps live in GoLand.

## What does a Go project need before the first line of code?

A Go binary from golang.org and a module. He opens with go mod init plus a version control URL, which leaves you with a single go.mod file holding the module path and Go version. Dependencies appear there under require, and go list -m all shows both your direct dependencies and the recursive ones they pull in. GitHub is the common case, but GitLab, Bitbucket or a self-hosted VCS work too.

For editors he lists vim-go (with :GoRun), GoLand with a run configuration, and VS Code with Ctrl+F5. Then the first rule worth remembering: a package named main builds an executable; any other name, such as a math package, is a library.

## The syntax tour, with the gotchas newcomers hit

The language section moves quickly through the parts that trip people coming from other languages:

- **Variables**: var with a type, or := to declare and assign in one go. Slices with or without a preset length, two-dimensional slices, and maps (student ID to name, in his example).
- **Functions**: multiple return values (he compares them to Scala tuples) and the visibility rule. A function name starting with a lowercase letter stays private to the package; an uppercase one is exported.
- **Control structures**: if and switch without parentheses, a for loop that doubles as the infinite loop when you drop the condition, and range as Go's stand-in for for-each.
- **The compiler is strict**: declare something and not use it, and the build complains. The underscore is how you tell it you don't care about the index.

The live demo earns its keep with a deliberate mistake. He declares a slice with length two, assigns a third element, and gets an index out of range panic. Remove the extra line and the missing values fall back to zero, the default for int. Small thing, exactly the kind of thing a beginner needs to see once.

## Tests that tell you what broke

Testing uses the built-in testing package, with testify for assertion-style checks and mockery or golang/mock for mocks (he leaves mocking for another session). The first example tests a Fibonacci function that should return 610; the second turns it into a table test, a slice of structs with input and expected values looped over in one function.

In the demo he plants wrong expected values in the table on purpose, watches the test fail with the wanted and got numbers, and fixes the table. His aside on the workflow is the right instinct for beginners. "But normally you don't change test code most of the time," Huseyin Babal said at Conf42 Golang 2021.

Coverage comes from go test -cover, and -coverprofile writes a file for an HTML report or a CI tool such as Sonar to enforce thresholds. His demo package sits at 50% because the multiply function has no test yet.

## Why cross-compiling matters for containers

He skips CI products and goes to what they all consume, the artifact. go tool dist list prints the supported OS and architecture pairs (darwin/amd64 in his case), and setting those for go build gives you a binary for that target. That binary is what makes Go containers small: a first stage builds from the golang image and runs go mod download and go build, and a second stage starts from scratch, copies only the binary and sets it as the entry point.

## Who should watch

Developers new to Go who learn best by watching someone type, and anyone who wants the modules-to-container path in one place. Experienced Gophers can skip it.

## Related Conf42 talks

- Miriah Peterson on [learning Go when you have never coded](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go), from the same event.
- Francisco Daines on [testing 101 in Go](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) at Conf42 Golang 2022.
- Huseyin Babal again, two years later, on [a Swiss Army knife for SaaS products](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products) at Conf42 Golang 2023.

[Watch the talk on YouTube](https://youtu.be/I2tVnH_JuHI).

## Watch the talk

[Ultimate Guide to Golang Development for Beginners](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
