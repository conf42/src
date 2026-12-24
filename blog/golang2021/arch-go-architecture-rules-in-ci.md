# Your architecture rules belong in CI, not on a Confluence page

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/arch-go-architecture-rules-in-ci

In short: Francisco Daines (Walmart) at Conf42 Golang 2021 on Arch-Go, his tool that checks Go code against architecture rules written in YAML, in CI

Every team has architecture rules, and most of them live in a wiki nobody opens after the second sprint. At Conf42 Golang 2021, Francisco Daines, Senior Software Developer at Walmart in Chile, presented [Arch-Go](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation), an open source testing tool he wrote that keeps those rules in a YAML file in the repo and fails the build when the code drifts from them.

He is upfront about the lineage: Arch-Go is strongly inspired by ArchUnit, the Java library for architecture tests. The talk is a tour of what the Go version checks and how to wire it in.

## Why can't code review catch this?

He lists four problems with architecture guidelines as most teams keep them:

- **Versioning.** If you believe in evolutionary architecture (he recommends the book by Neal Ford, Rebecca Parsons and Patrick Kua), the rules change, and those changes need recording.
- **Outdated guidelines.** Francisco Daines said at Conf42 Golang 2021: "In a daily basis we work with the code base, not with the confluence system." A couple of months later the document describes a different codebase.
- **Quality degradation.** Code review and pair programming are good, but with many rules, someone forgets one in some pull request, and nobody notices the drift.
- **Metrics.** If you want to know whether guideline compliance correlates with lead time or other delivery metrics, you have to measure compliance first.

The rules he means are the ones you would otherwise write in prose: in a layered service, presentation packages may only call business logic; persistence calls nobody; a clean architecture codebase has its own version of the same constraints. Or, from his abstract, the classic unwritten rule: "Don't call repository components from components in the presentation packages".

## What can Arch-Go check?

You install it with `go get`, drop the YAML rules file in the project root and run `arch-go`. Every rule is evaluated, so the result lists all the gaps rather than stopping at the first, and the run ends as succeeded or rejected. There are five rule types:

- **Dependency rules**: which packages a package should only depend on or should not depend on, by pattern, plus an allow-list of external modules. His example permits the go-sql-driver MySQL package and forbids another MySQL client.
- **Content rules**: a package should only contain, or should not contain, functions, methods, interfaces or structs. Put a struct in an interfaces-only package and the check fails.
- **Function rules**: maximum parameters, maximum return values, maximum lines per function and maximum public functions per file, for teams that prefer passing a struct over a parameter list.
- **Naming rules**: structs implementing a given interface must match a pattern, so implementations of a `Processor` interface end in Processor. He notes this is a judgment call, since a struct implementing two interfaces is free to be named anything.
- **Cycle rules**: no import cycles. Because the Go compiler already refuses import cycles, he flags this one as under evaluation and possibly deprecated later.

## Why does it describe rules in plain English?

YAML lets you write the same document many ways, block style or inline, and both versions pass the schema. So `arch-go describe` prints the rules in human language, which is the version you can hand to a product owner or another team. A `--html` flag writes a report modelled on the PIT mutation-testing coverage report from the Java world, still a work in progress at the time.

## Where does it run?

The continuous part of the title is simply a pipeline step: after unit and integration tests, before deploy. Because it is one command, he shows it running in GitHub Actions, CircleCI and Bitbucket Pipelines, and in a Docker container. His backlog for the project included validating the rules file itself, JSON as well as YAML, more naming rules and a minimum version check for external dependencies.

## Who should watch

Tech leads on Go codebases with more than one team committing, and anyone who has left the same layering comment on a pull request more than twice. If your service is three packages and one developer, you probably don't need it yet.

## Related Conf42 talks

- Francisco Daines again on [testing 101](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) at Conf42 Golang 2022.
- Dana Scheider on [testing, QA and quality process](https://www.conf42.com/Golang_2021_Dana_Scheider_testing_qa_quality_process) at Conf42 Golang 2021.
- Ranjan Mohan on [Go best practices](https://www.conf42.com/Golang_2022_Ranjan_Mohan_best_practices) at Conf42 Golang 2022.

[Watch Francisco Daines's talk](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation)

[Watch the talk on YouTube](https://youtu.be/LAWdzqBtxL8).

## Watch the talk

[Using Arch-Go to continuously test the quality of our architecture](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
