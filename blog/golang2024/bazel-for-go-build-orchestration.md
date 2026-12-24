# go build compiles your code; Bazel builds the rest of the pipeline

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/bazel-for-go-build-orchestration

In short: Eugene Khabarov (Arctic Wolf) at Conf42 Golang 2024 on Bazel for Go, with hermetic, cached builds of generators, binaries, images and manifests

`go build` turns Go files into a binary. A real build also runs code generators, pins a compiler, builds container images, renders Kubernetes manifests and publishes it all, and most teams glue that together with a Makefile and good intentions. At Conf42 Golang 2024, Eugene Khabarov, Lead Developer and DevX at Arctic Wolf, makes the case for Bazel as the orchestrator, then builds and deploys a small gRPC microservice stack to Kubernetes with a single `bazel run`.

## What counts as a dependency?

His answer: anything that can change the output. He sorts them into three groups.

- **Code and tools**: Go packages (pinned by `go.mod` and `go.sum`), the Go compiler itself (whatever happens to be installed, or a version baked into a CI image), and generators, because `//go:generate` can call any arbitrary binary or script before the compiler even sees a file.
- **Environment**: the host machine you build on, the target you build for (macOS or Linux, amd64 or arm64), the CI runner, and environment variables.
- **Publishing**: Docker for images, tar or zip archives for AWS Lambda, Kustomize, ytt or Helm for manifests, the AWS CLI, and usually Make to tie it together.

Go has a good answer for the first item and shrugs at the rest. Is the build reproducible? Hermetic, beyond wrapping it in a Docker image? Can it restart from the failed step instead of from scratch? His conclusion is that `go build` is one step, and what you need is build orchestration: one command that fetches every pinned dependency, builds artifacts, and publishes them to ECR or S3, without deploying them.

## What does Bazel bring?

Bazel is Google's open source build and test tool, aimed at very large codebases and multi-language, multi-platform builds. You describe builds declaratively in Starlark, a strict subset of Python meant for configuration rather than applications. It builds in parallel across every core it finds, locally or on remote runners, caches downloaded dependencies and intermediate results, and rebuilds only what changed.

The principles that make it trustworthy are hermeticity (same inputs, same output, regardless of what is installed on the host), source identity (checksums on every input), and sandboxing. Eugene Khabarov said at Conf42 Golang 2024 that "we need to define all the inputs explicitly, and if we don't define them, build will not see them."

## How does a go:generate pipeline look in Bazel?

His first demo is a toy generator that prints a hello world Go program. The plain Go flow takes four steps: build the generator, `go generate` with it, build the generated file, run it. With Bazel it is `bazel run //go:hello-world`.

The project has no Go files of its own, only a `WORKSPACE` and `BUILD.bazel` files. The `WORKSPACE` loads the rules_go ruleset by SHA-256, registers Go 1.20.3 as a toolchain for Bazel to download, and pulls the generator with `go_repository` pinned by version and sum. The `BUILD.bazel` declares a `genrule` that runs the generator to produce `hello.go`, a `go_library` over it, and a `go_binary` embedding the library. Run the binary target and Bazel works the chain backwards: generate, compile the library, link, run.

Labels are worth learning early. Eugene Khabarov said at Conf42 Golang 2024: "Label is a unique name for a build target." `//` is the workspace root, `//go` a package, `:hello-world` a target; `//...` builds everything, and `@hw_generator//...` builds an external dependency.

## Does it scale past hello world?

The second demo builds two gRPC services, Docker images for them and for an Envoy proxy that translates HTTP into gRPC, and deploys everything to a local minikube cluster driven by Tilt, from one command. A request with a valid token goes through the auth service; an invalid one is refused.

Nobody wants to hand-write a `BUILD` file per package, and you mostly don't have to: Gazelle generates them, keeps them current, formats them and manages Go dependencies. Image and publishing targets you still write yourself. `bazel query` answers questions such as which packages use package X, or where a transitive dependency came from, and can emit a graph for Graphviz. Rulesets such as rules_oci and rules_proto cover other jobs, catalogued on awesomebazel.com.

## Who should watch

Go teams whose Makefile has grown its own folklore, polyglot monorepos, and anyone who has been burnt by a build that only works on one laptop. It is an introduction: it shows what Bazel buys you, not the migration pain or the learning curve, which you should budget for separately.

## Related Conf42 talks

- Haseeb Majid on [reproducible Go development environments with Nix](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at the same event, a different route to the same goal.
- Gaspare Vitta on [reproducible builds with Bazel](https://www.conf42.com/Python_2021_Gaspare_Vitta_Reproducible_Builds_Bazel) at Conf42 Python 2021.
- Robert Pajak on [build automation in Go with goyek](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation).

[Watch Eugene Khabarov's talk](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel)

[Watch the talk on YouTube](https://youtu.be/XFFvwcKvByo).

## Watch the talk

[When "go build" is not enough: Introduction to Bazel](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
