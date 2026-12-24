# Nix packages as container layers, and the 127-layer wall in between

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/kubenative2024/nix-packages-as-container-layers

In short: Leigh Capili (Flox) at Conf42 Kube Native 2024 on using Nix through Flox for reproducible dev environments, then as container layers

Containers turned a virtualization technology into our packaging format, and Leigh Capili thinks Nix can give it the packaging discipline it never had. At Conf42 Kube Native 2024, the Senior DevRel Engineer at Flox (and long-time Kubernetes and Flux contributor) walks from workflow to artifact to runtime: reproducible dev environments with Flox, Nix-built container images, and a containerd snapshotter that bind-mounts Nix store paths instead of stacking overlay layers.

It opens with a rap about a broken `npm build` on a Tuesday after lunch, which is the most honest description of dependency drift you will hear at a conference.

## Why does Nix fix what package managers break?

Most package managers spread a package across the standard Unix hierarchy, so environments are hard to namespace: two versions of MySQL means two binaries fighting over `/usr/bin`. Nix hashes every package and stores it in its own folder in the Nix store, much like a container layer, then does the clever part of assembling those folders into a working environment by managing paths and the loader. The cost is a functional language that is notoriously hard to use. Capili is candid about it: Nix is "fully declarative", but "hard to get into and honestly, pretty academic", and the stack traces are "super gnarly".

Flox is the open-source answer (GPLv2, written in Rust, `github.com/flox/flox`): a package manager on top of Nix with friendlier verbs, installable from Brew, apt, RPM or a plain Nix install. Windows users get it through WSL, since Nix itself does not run on Windows.

## Imperative commands, declarative manifest

The first demo looks ordinary: `flox list`, `flox remove go`, `flox install go`. The point is underneath. Every imperative command edits a manifest, which immediately produces a lock file with everything needed for a bit-for-bit reproducible package, an idea he says Flox "pretty much stole" from language package managers. Commit the `.flox/` folder and a teammate, a CI runner or a systemd unit gets the same environment.

He shows it with a Terraform repo whose commit adds OpenTofu, plus a hook that runs `tofu init` on `flox activate`. On his Apple Silicon Mac it activates OpenTofu 1.8.2 on Darwin ARM64; then he SSHes into an ROG Ally running WSL and gets the same version, natively built for Linux AMD64. No containers, just subshells, environment variables and read-only folders. The demo also hits a `PATH` ordering surprise live, which makes it more convincing, not less.

His favourite metaphor: a globally installed Google Cloud SDK is a table saw left plugged in next to your soldering bench. Put it in an environment, and when you `exit`, you can no longer spend money.

## Docker Compose without the containers

The best demo is a RAG app from `flox/floxenvs`: Python, a Weaviate vector database, Ollama and the Verba UI, declared as services in the TOML manifest. Capili said at Conf42 Kube Native 2024 that it feels "a lot like Docker Compose, but with no containers". The trick Compose does not have: open several shells into the environment, and when the last one closes, the services stop. No idle databases eating your battery, and the processes run natively on the Mac's own chip instead of a pretend Linux box.

## Where do containers come back in?

`flox containerize` (Linux only for now) turns an environment into an OCI image with each Nix dependency as its own layer. Both container layers and Nix store paths are content-addressed, so in theory every Nix package could live in an OCI registry once, fully deduplicated, with no thirty copies of bash across thirty images.

Then the kernel says no. OverlayFS tops out around 127 layers, so Flox caps at 99 to leave room for your own layers, and past that it has to heuristically merge packages, which wrecks the cache-hit ratio.

The fix he demos comes from PDT Partners: nix-snapshotter, a containerd plugin. On a NixOS box, `nerdctl info` lists Nix next to native and overlayfs storage. containerd then asks the Nix daemon for store paths and bind-mounts them into the container. Bind-mounts are cheap, and by his rough research recent kernels allow around a hundred thousand of them.

## The bigger bet

The closing argument is speculative and clearly labelled as such: Nix packages stored natively in OCI registries, builds that push a tagged manifest of a few kilobytes, a hundred Kubernetes nodes with deduplicated access and no pull delay, maybe a non-conflicting layer snapshotter that does not need a Nix daemon everywhere. He talks about deduplicating your Elastic Container Registry account or shrinking your Harbor disks. `flox build` with pure builds and private catalogs were still under construction at the time.

## Who should watch

Platform and Kubernetes engineers tired of "works on my machine", and anyone curious about Nix who bounced off the language. It is a Flox talk from a Flox engineer, heavy on live demos, and honest about what was not finished yet.

## Related Conf42 talks

- Haseeb Majid on [using Nix for reproducible Go environments](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024.
- Anita Ihuman on [making your local machine mirror the dev environment](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) at the same event.
- Sven Ruppert on [supply chain security in open-source projects](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects) at Conf42 Cloud Native 2023.

[Watch Leigh Capili's talk](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development)

[Watch the talk on YouTube](https://youtu.be/_RShsYefKGg).

## Watch the talk

[Cloud Native Nix!](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
