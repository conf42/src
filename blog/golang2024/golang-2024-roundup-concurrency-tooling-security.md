# Conf42 Golang 2024: goroutines, profilers and the tests you didn't write

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/golang-2024-roundup-concurrency-tooling-security

In short: The Conf42 Golang 2024 roundup - 21 talks on concurrency, profiling and PGO, resilient services, security tooling, reproducible builds and Go frameworks.

[Conf42 Golang 2024](https://www.conf42.com/golang2024) went out on April 25 with 21 talks, and most of them shared a quietly practical premise: Go makes the easy parts easy, so the interesting failures live in the parts that compile fine. Goroutines that make a pipeline four times faster and wrong, `time.After` timers that leak, a security scanner that reports nothing, a load spike that arrives before the autoscaler does. Speakers came from Google Cloud, Red Hat, VMware, Capital One, Harness, InfluxData, Fermyon, Unity, Delivery Hero, Avito, Arctic Wolf and a set of smaller teams and framework authors.

## How far can goroutines carry a real pipeline?

[Chinmay Naik](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) of One2N told the most honest concurrency story of the day: moving gigabytes from MongoDB to Postgres, by replaying the oplog. The sequential version took over nine hours; worker pools cut that roughly fourfold and then applied updates before the inserts they depended on. The version that held up fanned out per database and collection, kept ordering where it mattered and capped the Postgres connections.

[Raghav Roy](https://www.conf42.com/Golang_2024_Raghav_Roy_coroutines) of VMware went to the theory under it all: coroutines as generalised subroutines, why most languages ship only an asymmetric subset, and what runtime changes would let Go support them natively instead of emulating them with goroutines and channels. It pairs well with [Marco Marino](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization) of ION, who explained why goroutines are cheap in the first place, starting from the memory model and the runtime scheduler.

## Measure first, then let the compiler help

Marco Marino's talk then turned practical: write benchmarks the Go way, compare them with benchstat, and profile with pprof before guessing. [Yashvardhan Kukreja](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization) of Red Hat picked up where profiling ends, with profile-guided optimization. The compiler inlines blind; feed it a CPU profile from the real workload and it inlines the hot paths instead. His demo server got a little under 2% faster from a rebuild alone, with no source change.

[Dmitry Korolev](https://www.conf42.com/Golang_2024_Dmitry_Korolev_common_mistakes) of Avito catalogued the mistakes that compile without complaint: slices sharing a backing array, channels nobody knows who should close, timers created by `time.After` in a loop, and goroutines that never exit. It is the talk to send a new Go hire in their first week.

## What happens when the traffic shows up?

Two talks covered system behaviour under load. [Ivan Lemeshev](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) of Unity made the case for rate limiting and load shedding, because autoscaling helps with gradual growth and not with a burst: "deploying an appropriate number of additional instances requires time if we have a traffic burst and the load is exceptionally high," Ivan Lemeshev said at Conf42 Golang 2024.

[Kirill Parasotchenko](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes) of Delivery Hero listed the system design mistakes that look harmless in review: missing idempotency between services, an external call inside a database transaction that drains the connection pool, synchronised clients stampeding a service, no rate limiter, and retries without a policy. [Sandeep Bhat](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy) of Harness built the other side of that problem: a custom layer 7 load balancer from Envoy with a Go control plane, designed to stay cloud agnostic.

## Is your Go code actually secure?

[Munawar Hafiz](https://www.conf42.com/Golang_2024_Munawar_Hafiz_bridging_security_tool) of OpenRefactory ran gosec, SonarCloud and his own company's Intelligent Code Repair against a Go codebase with two known vulnerabilities. gosec found nothing, SonarCloud found plenty of maintainability issues, and the comparison is a vendor demo, but the method (go back to a commit with known CVEs and see who finds them) is worth stealing.

[Alessio Greggi](https://www.conf42.com/Golang_2024_Alessio_Greggi_secured_project_tests) had the cleverest idea of the event: your integration tests already exercise the syscalls your binary needs, so trace them with eBPF uprobes during the test run and generate a seccomp profile from the result. More tests, smaller attack surface. [Prabesh Thapa](https://www.conf42.com/Golang_2024_Prabesh_Thapa_optimizing_performance_security) of Capsule rounded the theme off with an SRE's checklist for Go APIs: token auth, CORS, input validation, rate limiting, caching and patch hygiene.

## Builds, environments and tests that stay reproducible

[Eugene Khabarov](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel) of Arctic Wolf showed where `go build` stops and Bazel starts: one invocation that builds binaries, container images and Kubernetes manifests and deploys them. [Haseeb Majid](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) of Curve used Nix flakes to give every Go project a reproducible, throwaway development shell, ending the half-day of tool installs on an old repo. [Julien Breux](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) of Google Cloud covered Testcontainers for Go, Microcks for contract testing, and how little code it takes to write your own module.

## Frameworks, data and the cloud-native toolbox

[Aryan Mehrotra](https://www.conf42.com/Golang_2024_Aryan_Mehrotra_revolutionize_gofr_observable) presented GoFr, an opinionated framework that wires up database connections, metrics and tracing before your first route. [Mohamed Abdelrhman](https://www.conf42.com/Golang_2024_Mohamed_Abdelrhman_kubernetes) of Kotal walked client-go from listing nodes to creating deployments and custom resources. [Thorsten Hans](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) of Fermyon compiled Go to WebAssembly with TinyGo and ran it on Spin, serverless with no container in sight.

On the data side, [Anais Dotis-Georgiou](https://www.conf42.com/Golang_2024_Anais_DotisGeorgiou_leveraging_apache_flight) of InfluxData wrote to and queried InfluxDB 3.0 from Go over Apache Arrow Flight, [Alexandre Evangelista de Souza](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) of Indev Web built a RAG pipeline with LangChainGo, and [Rangarajan Lakshminarayanachar](https://www.conf42.com/Golang_2024_Rangarajan_Lakshminarayanachar_strategic_playbooks_mapped_lacrosse) of Capital One modelled lacrosse playbooks as a graph with Go and Neo4j.

## Go outside the data centre

[Andrew Williams](https://www.conf42.com/Golang_2024_Andrew_Williams_love_building_apps) of Fyne Labs closed the loop on why people pick Go at all. Most GUI toolkits carry a heavy C heritage or tie you to one platform; Fyne lets one Go codebase target desktop and mobile without the usual pile of SDKs first. It was the most cheerful talk of the day, and the live build makes the point better than the slides.

## Thanks to the partners

[StarterAI](https://www.starterai.dev/) joined as newsletter partner, with media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv) and [Dev It Jobs](https://devitjobs.uk/).

Every talk is on the [Conf42 Golang 2024 page](https://www.conf42.com/golang2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrCPeN0GQy__eEHaihV8TVmY). The series returned a year later as [Conf42 Golang 2025](https://www.conf42.com/golang2025).
