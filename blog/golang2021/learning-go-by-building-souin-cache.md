# No cache in Traefik, so he learned Go and wrote one

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/learning-go-by-building-souin-cache

In short: Sylvain Combraque (Les-Tilleuls.coop) at Conf42 Golang 2021 on learning Go by building Souin, an HTTP cache for Traefik, plus the basics that tripped him up

Some people learn a language from tutorials. Sylvain Combraque, a software developer at Les-Tilleuls.coop, learned Go because his reverse proxy had no cache. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Sylvain_Combraque_Souin_feedback) he tells how that gap in Traefik became Souin, his open source cache system written in Go, and then live-codes the Go basics he wishes someone had shown him first: GOPATH, goroutines, WaitGroups, channels and the built-in test runner.

## Why write a cache, and why in Go?

He had used Traefik since version 1.4 and contributes to it as a helper and ambassador. Traefik is container-first: it detects deployments, follows scaling and load balances on its own, which makes it the pivot point of the infrastructure. What it did not have was an internal cache, so every request had to resolve its backend service, costing milliseconds each time. After many nights searching, everything he found was either not efficient enough or a proof of concept.

His abstract lists the language shortlist. PHP got a no, Node.js got a laugh, C++ was too much to learn on the side. Traefik itself is written in Go and Go fits a Docker setup, so Go it was. At the time of the talk Souin was at version 1.5.2 with more than 100 GitHub stars, and its releases are named after beers, which he puts down to liking beer.

## The environment variables that confused him first

His first lesson for newcomers is that Go is organised by environment variables. GOPATH tells Go where binaries, sources and dependencies live, under three folders: src for readable sources with dependencies, pkg for compiled package objects, and bin for finished binaries. GOROOT points at the SDK. GOOS picks the target operating system and GOARCH the architecture, and together they give you cross-platform builds, Windows binaries from a Mac included. Build a full matrix and you get hundreds of binaries, one for every system you could want.

## Goroutines need someone to wait for them

The live demo builds up concurrency one mistake at a time. A function with a ten-step loop runs in sequence from main. Put go in front of it and it runs concurrently, but main finishes first: the detached loop gets through about four iterations before the process exits, because starting the goroutine takes a few microseconds and the main loop doesn't wait.

A time.Sleep of one second hides the problem. "So that's not a really clean way to do that," Sylvain Combraque said at Conf42 Golang 2021, and he replaces it with a sync.WaitGroup: Add before launching, pass the WaitGroup as a pointer so it is not copied, defer Done inside the goroutine, and Wait in main.

## Channels, deadlocks and the zero value

Channels come next, described as a pipe between main and your goroutines that you push data into and pull from. The first attempt deadlocks on purpose, since nothing is left to send. Once a goroutine sends a value, the receive returns one and true for an open channel. Close the channel and the same receive returns zero, the default for int, and false. It is a short, useful demonstration of the two-value receive that beginners tend to skip.

## Tests come in the box

He admits he came from an environment that did not test much, so the built-in test runner was a discovery. He writes a few toy functions, including a FizzBuzz variant, and tests them with the plain testing package in files ending in _test.go, then shows a test failing when he changes the expected value. For the next step he points to golint, go vet, goimports and gofmt, Avelino's awesome-go list, and coding katas on Codewars. The Souin repository has a fuller example with a web server sending JSON.

## Who should watch

Developers who learn best by building something real, and Traefik users curious where Souin came from. The Go section is introductory; skip ahead if goroutines and channels are already second nature.

## Related Conf42 talks

- Jayaganesh Kalyanasundaram on [concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners), from the same event.
- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives), also at Conf42 Golang 2021.
- Ivan Lemeshev on [staying resilient under traffic spikes](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) at Conf42 Golang 2024.

[Watch the talk on YouTube](https://youtu.be/r3VUCq0gwkM).

## Watch the talk

[Go learning by project: Souin (rex)](https://www.conf42.com/Golang_2021_Sylvain_Combraque_Souin_feedback) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
