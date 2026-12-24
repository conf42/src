# Your Dockerfile's line order decides how often you rebuild

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/docker-layer-order-decides-cache-hits

In short: Backend engineer Eti Ijeoma at Conf42 Cloud Native 2025 on Docker layer caching, instruction order, BuildKit cache mounts and registry caches.

A one-line code change shouldn't reinstall every dependency you own, yet plenty of Dockerfiles make sure it does. At Conf42 Cloud Native 2025, Eti Ijeoma, a backend engineer at Manufactured, explained how Docker's layer cache actually decides what to rebuild, which habits quietly break it, and the BuildKit features that make CI builds stop starting from zero.

It's a practical, beginner-friendly talk. If you already write multi-stage builds with cache mounts in your sleep, skim it; if your CI pipeline spends minutes on `pip install` for every commit, watch it.

## How a build actually runs

Eti walks through the mechanics first. Docker loads the build context (every file in the directory you build from), parses the Dockerfile, and runs each instruction in turn. Each instruction produces a new immutable layer. On the next build, Docker reuses any layer whose inputs haven't changed, and that reuse is the whole game.

The catch is that the cache is a chain. Once one layer is invalidated, every layer after it is rebuilt too. So the question for every line is: how often does its input change, and what sits below it?

## Copy the requirements before the code

Her example is a small Python image. Start from the base image, copy only `requirements.txt`, run `pip install`, and only then copy the rest of the application. Because the dependency file rarely changes, the install layer stays cached; editing your code invalidates only the final copy step.

Flip the order, copying everything first, and every code change busts the cache for the dependency install too. Same files, same commands, very different build times. Her rule of thumb: stable instructions first, frequently changing ones last.

## The quiet cache breakers

Eti lists the usual suspects. Instructions in the wrong order. Frequent dependency churn, which forces a full reinstall each time. A broad `COPY` early in the file, where any change in the directory breaks the cache. Copying more than you need instead of being explicit about which files go in. And big images, which take longer to build and to ship.

Her fixes are the standard toolkit, and worth hearing in one place: multi-stage builds so the final image keeps only what it needs, a `.dockerignore` to shrink the build context, prefer `COPY` over `ADD` unless you need archive extraction, and use build arguments (`ARG`) rather than environment variables for build-time values, since `ARG` only exists during the build and keeps the image cleaner.

## Cache that outlives the layer

The advanced section is the useful bit for CI. With BuildKit, a `RUN --mount=type=cache` lets package managers keep their download caches between builds without baking them into a layer, so even a busted layer reinstalls faster. And `docker buildx` can export the build cache to a registry, so a fresh CI runner pulls the cache instead of rebuilding everything from scratch. Ephemeral runners are exactly where layer caching usually goes to die, so this is the trick that pays off most.

## Measure before you celebrate

Finally, she shows how to check whether any of it worked: `--progress=plain` for detailed output that shows which layers were reused, `docker history` to inspect layers and their sizes, and plain `time docker build` to compare runs. If you don't measure, you're just reordering lines for luck.

## Who should watch

Developers who own their Dockerfiles, and platform engineers who want a short talk to send to teams with slow pipelines. It's a fundamentals talk with concrete Dockerfile patterns, not a BuildKit internals session.

## Related Conf42 talks

- [Adam Gordon Bell on compiling containers](https://www.conf42.com/Cloud_Native_2021_Adam_Gordon_Bell_compiling_containers), a look at how BuildKit turns a Dockerfile into an image.
- [Haseeb Majid on using Nix for reproducible builds](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible), a different answer to "why did that rebuild".
- [Eugene Khabarov on building enough with Bazel](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel), for when caching has to work across a whole monorepo.

[Watch Eti Ijeoma's talk](https://www.conf42.com/Cloud_Native_2025_Eti_Ijeoma_docker_cache_efficiency)

[Watch the talk on YouTube](https://youtu.be/cAHhYjCViE8).

## Watch the talk

[Optimizing Cache Usage in Docker Builds](https://www.conf42.com/Cloud_Native_2025_Eti_Ijeoma_docker_cache_efficiency) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
