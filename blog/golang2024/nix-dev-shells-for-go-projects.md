# Nix dev shells end the half-day yak shave on old Go projects

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/nix-dev-shells-for-go-projects

In short: Haseeb Majid (Curve) at Conf42 Golang 2024 on Nix flakes, dev shells and direnv for Go tooling that matches on every laptop and in CI

Reopen a Go project you last touched six months ago and the first afternoon goes on reinstalling the right golangci-lint. At [Conf42 Golang 2024](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible), Haseeb Majid, Backend Software Engineer at Curve, showed how a Nix flake plus a dev shell gives every developer and every CI job the same tool versions, loaded when you `cd` into the repo and gone when you leave. His GitLab pipeline went from about 22 minutes to eleven and a half along the way.

It's a practical intro: the first half builds a working dev environment, the second half opens the hood on derivations and flakes, and it ends on Docker.

## What's wrong with tools.go?

Go teams already have a trick for this, and Majid shows the one Curve uses on some projects: a `tools.go` file behind a `tools` build tag, importing golangci-lint, GoReleaser and Cobra with blank imports so `go mod tidy` keeps them, plus a make target that `go install`s the lot into `GOPATH/bin`.

It works until it doesn't. Two projects pinning different versions of the same linter overwrite each other's binary, so you have to remember to reinstall when you switch. And it only covers Go tools: GNU Make, GNU Parallel or the CLI tools your bash scripts expect are out of scope. Snap, Flatpak, asdf and virtualenv each fix part of the problem; he wants one tool that fixes all of it.

## What does a Go dev shell look like?

The entry point is `flake.nix` - he compares it to `main.go` for your Nix config. Inputs are git repositories: nixpkgs (with its 80,000 packages) and numtide's flake-utils, which saves the boilerplate of building for each architecture (x86_64 Linux, Apple Silicon and friends). The output is a `devShells.default` made with `pkgs.mkShell`, listing the packages: Go 1.22, golangci-lint, gotools.

`nix develop` drops you into the shell; golangci-lint (1.56.2 in the demo) now resolves to a path in the Nix store. Add direnv with a one-line `.envrc` containing `use flake`, approve it once with `direnv allow`, and the environment loads itself when you enter the folder and unloads when you leave. Onboarding becomes clone, allow, start coding.

The same flake can install pre-commit hooks through the shell hook, with the built-in Go hooks for linting and tests that only touch the files you're committing. As Majid said at Conf42 Golang 2024, it "saves us time waiting for CI and save some credits as well". He flags the trade-off: pre-commit is normally configured in YAML, and some people dislike hiding a tool's native config behind Nix.

## Why is it reproducible and not just repeatable?

The deep-dive section is the part worth the full watch if Nix has always felt like magic. Everything is an expression; nixpkgs' golangci-lint entry calls `buildGoModule`, which wraps the `derivation` built-in. Building is two steps: evaluation turns expressions into a `.drv` file (a recipe), then build time turns the recipe into a package in the Nix store.

The store path is a cryptographic hash of every input, so changing one environment variable gives a different package. That's what lets two versions live side by side, makes the dependency tree explicit (Go depends on bash, bash on glibc), and lets Nix fetch pre-built binaries from the official cache instead of compiling. Timestamps are pinned to epoch 1 - 1 January 1970 - because a build date baked into a binary would break determinism. Packaging something missing from nixpkgs yourself is usually a one-package job, he found, since its dependencies are already there.

Flakes add the lock: `flake.lock` pins nixpkgs to a specific revision, so a laptop and a CI runner resolve the same versions until someone bumps the lock (a scheduled CI job can do it, Dependabot-style). He uses flakes in all his projects, with one warning: they're still an experimental feature and can ship breaking changes.

## Does it pay off in CI?

On GitLab CI he includes a community Nix job template that copies the Nix store to and from the GitLab cache before and after each job, so dependencies installed in a `pre` stage are shared by later stages, which then run `nix develop -c golangci-lint run`. Total runtime: eleven and a half minutes, against roughly 22 before. He calls the number anecdotal himself, the right amount of humility for one pipeline. GitHub Actions users get similar caching from Determinate Systems' actions.

## Why not Docker?

He keeps Docker for building and shipping images. As a dev environment, he points to the old line that "it's repeatable, not reproducible": build the same Dockerfile six months apart and you likely get a different image. Dev containers also make personal tooling (fzf, zoxide, your shell) awkward - you either bloat the image or run a slower startup script. His verdict is mild: give both a go, though he found Nix easier.

## Who should watch

Go developers who have lost a morning to a CI-only linter failure, and anyone who has bounced off Nix's docs and wants a guided path that starts with something useful.

## Related Conf42 talks

- Leigh Capili on [cloud native development with Nix](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development) at Conf42 Kube Native 2024.
- Eugene Khabarov on [how much Bazel is enough](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel) at Conf42 Golang 2024.
- Anita Ihuman on [making the local machine mirror the dev environment](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) at Conf42 Kube Native 2024.

[Watch Haseeb Majid's talk](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible)

[Watch the talk on YouTube](https://youtu.be/HcNXlC1bjvI).

## Watch the talk

[Using Nix to create reproducible Golang development environments](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
