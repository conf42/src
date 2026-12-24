# Build pipelines that fail like go test, not like Bash

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/goyek-build-pipelines-like-go-test

In short: Robert Pajak (Splunk) at Conf42 Golang 2023 on goyek, a Go library for build automation compared with Make and Mage

Every Go repo has a Makefile that someone is afraid to touch. At Conf42 Golang 2023, Robert Pajak, Senior Software Engineer at Splunk and the author of goyek, runs the same three-target build (all, fmt, test) through Make, Mage and goyek, and shows why he ended up writing his own library: build tasks should read, log and debug like ordinary Go tests.

He is upfront that this is partly an advert for his project, and the comparison is fair to the alternatives.

## What is wrong with Make?

Nothing fatal. His demo Makefile has an `all` target depending on `fmt` (imported from a shared file so several repos can reuse it) and `test`, which has to run `go test` with coverage, remember the exit code in a shell variable, still produce the HTML coverage report, and only then exit with the saved code. A `help` target parses double-hash comments to print usage, and the shared file pins the shell to Bash because macOS defaults to zsh.

That is the problem in miniature. Anything beyond trivial logic sends him to the docs, old Makefiles or Stack Overflow. Debugging means printing to the console. And making one Makefile behave on Linux, macOS and Windows is hard. Meanwhile most Go programs that stick to the standard library just work everywhere, which is why some SREs he heard from write Go tools instead of shell scripts.

## Why not Mage?

Mage was the first Go-native option he found: plain exported Go functions become Makefile-like targets. Running it through a `mage.go` wrapper with `go run` even pins every developer to the same Mage version through Go modules.

His verdict: "For me, mage is too magical." Target discovery needs special build tags, which often breaks IntelliSense in VS Code or GoLand. Reusing targets from another package needs a magic import comment. Logs from concurrent targets interleave. Without verbose mode a failing build tells you almost nothing, not even which target failed. And the `sh` package has so many near-identical run functions that he never knew which one to call. He respects its community (50+ contributors, 3k+ stars) but never used it in production.

## What does goyek do differently?

"It took me one year to create initial version of Goyek," he said, and the design borrows from the standard packages every gopher already knows. Tasks are registered with `goyek.Define` much like Cobra commands, with a name, usage and dependencies. Actions receive a `*goyek.A`, which behaves like `testing.T`: `cmd.Exec` runs a shell-style command and marks the task failed on error without stopping, and there are `Skip`, `Fatal` and `Helper` methods. Flags use the `flag` package. Extensions are middlewares in the style of `net/http`.

The result feels like `go test`. A quiet run prints only the failing task and its output. A verbose run prints everything, Make style. Log lines carry file name and line number, and a function marked as a helper drops out of those locations, just as in tests. Since goyek uses no build tags, IntelliSense works, and since the pipeline is just a Go program, he sets breakpoints in VS Code and steps through a failing `go test` call live.

His bonus example adds a spell task that installs misspell, finds every Markdown file with a `filepath.WalkDir` helper and fails on a typo. goyek also dogfoods itself: its own build pipeline is written in goyek.

## So should you drop Make?

He hasn't. He still uses Make, in Go and non-Go repos alike, for simple jobs like setting up local Kubernetes clusters or validating protobufs. Make is concise and language-agnostic, and you can always call a Go program from it instead of writing complex Bash. goyek earns its place once the build has real logic, with if statements, loops and reusable pipelines shared across repositories. His own slide lists its main downside as being unpopular.

## Who should watch?

Anyone maintaining a Makefile that has grown into a Bash program, and platform teams standardising builds across many Go repositories. Even if you never adopt goyek, the critique of Mage and the go test-style output model are worth borrowing.

## Related Conf42 talks

- Francisco Daines on [ArchGo, architecture tooling and test guidelines automation](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation) at Conf42 Golang 2021.
- Oliver Fuerst on [DevOps automation](https://www.conf42.com/Golang_2021_Oliver_Fuerst_devops_automation) with Go at Conf42 Golang 2021.
- Huseyin Babal on [a Swiss Army knife for SaaS products built with Go](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products), from GoReleaser to Terraform Cloud.

[Watch Robert Pajak's talk](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation)

[Watch the talk on YouTube](https://youtu.be/g6l7gbrmObo).

## Watch the talk

[goyek - using Go for automation](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
