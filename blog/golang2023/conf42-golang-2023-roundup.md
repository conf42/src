# Conf42 Golang 2023: measure the heap, test first, keep the CLI small

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/conf42-golang-2023-roundup

In short: Conf42 Golang 2023 roundup - 17 talks on CLIs, TDD, heap and memory tuning, transactions, Redis, Pulsar, gqlgen on Lambda, webhooks and Whisper

[Conf42 Golang 2023](https://www.conf42.com/golang2023) went out on April 20, 2023 with 17 talks, and the lineup read like a well-run Go codebase: small tools, plenty of tests, and a firm rule against guessing about performance. The advice that kept coming back, from Pinterest's ad servers to a single hot function, was to measure first. The other recurring idea was that Go's standard library takes you further than you expect before you need a framework.

Every talk is on the [event page](https://www.conf42.com/golang2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrBDOCy9ThDZ0kJX7skLE2ks).

## Where does Go's performance go?

[Nishant Roy](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations) of Pinterest gave the event's sharpest diagnostic: if the median is fine and p99 is ugly, suspect the garbage collector, and count heap objects rather than bytes. With gctrace lined up against latency spikes, and struct changes that left the logic alone, his team cut heap objects by around 20%.

[Jesus Espino](https://www.conf42.com/Golang_2023_Jesus_Espino_squeezing_function) of silver sponsor Mattermost worked at the other end of the scale, a single function. His first lesson was that guessing is not good, so measure everything, then do less work, cut allocations, pack structs and understand when the compiler inlines for you. [Liam Conroy Hampton](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) of Microsoft filled in the theory: stacks and heaps, and how a language with a garbage collector still leaks through globals and misplaced defer calls, with pprof to find out where.

## Tests first, even for handlers

Three talks took test-driven development seriously. [Mohammad Quanit](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development) of timegram started with a test that is supposed to fail, then built up with Go's testing package, httptest and table-driven tests. [Ivan Pesenti](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd) of Sorint Lab test-drove a real Gin and Gorm update handler through five failure modes before writing a line of it, with sqlmock standing in for PostgreSQL.

[Robert Pajak](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation) of Splunk brought the testing mindset to build scripts. goyek is a Go library for build automation whose tasks are plain Go and fail the way go test does. He ran the same build through Make, Mage and goyek to show why he ended up writing it.

## Small CLIs, built in the open

The CLI track had a nice internal thread. [Mauricio Antunes](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning) of Globo presented Golings, a rustlings-style tool that teaches Go by handing you broken programs and fast compiler feedback. His colleague [Lais Lima](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli) told how building its interactive watch mode became her first open-source contribution, including the fsnotify events that went missing on the way.

[Abhisek Pattnaik](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps) of Impelsys showed how far the standard flag package goes, from flag.StringVar to custom values, embed and goroutines, ending with a tool that generates ten fake people in XML, one commit per step.

## Databases, transactions and streams

[Ilia Sergunin](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern) of Avito tackled a problem every layered Go service hits: how to run several repository calls in one transaction without leaking the transaction everywhere. His answer was a transaction manager that carries it in the context, plus the unit of work pattern. [Abhishek Gupta](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) of AWS covered go-redis from data structures and pipelines to cluster gotchas, including why your read replicas are probably sitting idle.

[Trista Pan](https://www.conf42.com/Golang_2023_Trista_Pan_distributed_database_kubernetes_leveraging_monolithic_database) of SphereEx kept the existing PostgreSQL or MySQL and put a stateless Apache ShardingSphere proxy in front of it on Kubernetes. [David Kjerrumgaard](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) of StreamNative went from go mod init to Apache Pulsar producers and consumers running in a Kubernetes pod, packed with buildpacks rather than a Dockerfile.

## Shipping it: serverless, SaaS and webhooks

[Durgaprasad Budhwani](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda) of Tech9 ran one gqlgen GraphQL codebase both locally and on AWS Lambda, with one Gin router, two main.go files and SAM. [Huseyin Babal](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products) of Kubeshop assembled the toolbox that takes a Go SaaS from config and logging to GoReleaser, Terraform Cloud and metered Stripe billing.

[Marvin Collins Hosea](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks) of AppsLab KE reminded everyone that a webhook is a public URL: sign it with a timestamped HMAC, keep payloads thin, and put a broker in the middle when it has to scale. [Pratim Bhosale](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper) of silver sponsor SurrealDB looked at what speech-to-text costs, then called Whisper.cpp from Go through bindings in a live demo, a cheap way to keep transcription on your own machine.

## Sponsors and what came next

Thanks to silver sponsors [Mattermost](https://mattermost.com/) and [SurrealDB](https://surrealdb.com/), who both had a speaker on the lineup, and to media partners including [Manning](https://www.manning.com) and [Packt](https://www.packtpub.com/).

The series returned as [Conf42 Golang 2024](https://www.conf42.com/golang2024) on April 25, 2024. Bring a profiler, leave the guesses at home.
