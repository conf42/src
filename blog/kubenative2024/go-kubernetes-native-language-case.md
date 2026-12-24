# Why Kubernetes tooling keeps getting written in Go

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/go-kubernetes-native-language-case

In short: Abhinav Chunchu (Lowes) at Conf42 Kube Native 2024 on why Go's small binaries and 2 KB goroutines make it the default language for Kubernetes tooling.

Kubernetes is written in Go, and so is most of what plugs into it. At Conf42 Kube Native 2024, Abhinav Chunchu, Senior Software Engineer at Lowes, made the case that this is no accident: Go's small static binaries, fast startup and cheap goroutines line up with what a container orchestrator rewards, which is why he expects Go to stay the default language for controllers, operators and the next wave of Kubernetes projects.

It is a short, high-level talk, closer to a well-argued briefing than a tutorial. If you already write operators in Go, you will nod along; if you are choosing a language for your first Kubernetes-native service, it is a tidy summary of the arguments.

## What does Go give you inside a container?

The argument starts with startup time. Containers get killed, rescheduled and scaled out constantly, so a service that takes a long time to boot pays that cost on every pod. Abhinav contrasted Go with heavier stacks: "The currently services like in Java or Spring Boot or other, PySpark, other features from the other frameworks are very heavy loaded and heavy duty, applications where they have the more startup time and scaling those high microservices is much harder compared to the Go."

A compiled Go service ships as one small binary, starts almost immediately and keeps a modest memory footprint. He listed networking, file I/O and memory-intensive work as areas where Go does well with little overhead, and argued that its native concurrency lets it outperform many other languages in multi-container setups where tasks run in parallel.

## Why goroutines matter to an orchestrator

The most concrete number in the talk is about memory. Goroutines start at roughly 2 KB each, against the 512 KB to 1 MB a thread typically costs in other languages. That difference is what lets a controller watch thousands of objects, or a service hold thousands of concurrent connections, without the resource bill that would make Kubernetes' own autoscaling pointless.

Channels are the other half of the story. They give goroutines a safe way to pass data, which in a distributed Kubernetes setup means fewer data races and fewer bugs that only appear under load. Kubernetes itself leans on the same model to manage large numbers of microservices without excessive resource consumption.

## How much of the ecosystem is Go?

Abhinav cited CNCF survey data from 2023 claiming that 70% of Kubernetes controllers and operators are written in Go, and said organisations pick it because it shortens development time without giving up performance. He also showed two anonymised case studies: one company that moved to Go-based controllers and saw 30% faster scaling, another that reached 99.99% uptime with Go-based operators. Neither came with methodology, so treat them as illustrations rather than benchmarks.

## Where it goes next

The closing section looks at where Kubernetes is heading: edge computing and multi-cluster management, with projects such as KubeEdge and Cluster API named as the places Go will keep doing the heavy lifting. His summary of the pairing was short: "Go's performance, scalability, lightweight nature make it ideal for the modern cloud native systems."

## Who should watch

Developers and team leads deciding what to write their first operator or Kubernetes-native microservice in, and anyone who has to explain to management why the platform team keeps asking for Go. Experienced Go and operator authors will not find new material here; there is no code and no live demo.

## Related Conf42 talks

- Chinmay Naik on [Go concurrency at gigabyte scale](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) at Conf42 Golang 2024 - the goroutine argument with real workloads.
- Rohit Mishra on [how Kubernetes operators work](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) at Conf42 Golang 2021.

[Watch Abhinav Chunchu's talk](https://www.conf42.com/Kube_Native_2024_Abhinav_Chunchu_golang_k8s_development)

[Watch the talk on YouTube](https://youtu.be/SnPhwkv7jKo).

## Watch the talk

[Golang and Native Kubernetes: A Symbiotic Relationship in Cloud-Native Application Development](https://www.conf42.com/Kube_Native_2024_Abhinav_Chunchu_golang_k8s_development) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
