# Service Weaver - write a modular monolith, deploy microservices

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/service-weaver-modular-monolith-deploy-as-microservices

In short: Robert Grandl (Google) at Conf42 Cloud Native 2023 on Service Weaver, a Go framework that writes like one binary and runs like microservices

Google looked at why its own teams split applications into microservices and found that many of the reasons don't survive contact with the data. At Conf42 Cloud Native 2023, Robert Grandl, Software Engineer at Google, presented Service Weaver, a Go framework built on that finding: you write your application as a modular binary, and the runtime decides how to deploy it as a set of connected microservices.

It is a framework introduction by one of its authors, with code, deployment commands and a benchmark against the classic Online Boutique demo.

## Are your microservice boundaries real?

Grandl's opening is the most quotable part. Teams give three reasons for splitting beyond scalability and fault tolerance, and Google's analysis undercuts each one. Different languages per service? The vast majority of teams use only one language. Different rollout schedules? A significant fraction of teams release all their microservices together. Very frequent releases of some services? Only a tiny fraction of microservices are released that often.

Meanwhile the split has a price: versioned upgrades and backward compatibility between instances at different versions, multiplied configuration, IDL and protocol plumbing, and API hardening, where "once a developer splits into microservices and deploys them, it is incredibly difficult to change the APIs because of versioning concerns", Robert Grandl said at Conf42 Cloud Native 2023. End-to-end and local testing get hard too.

A monolith fixes most of that and brings back the problems microservices were invented to solve. Service Weaver tries to sit in between.

## What does a Service Weaver app look like?

An application is a set of components that call each other, a bit like actors. A component is a plain Go interface, say a `Cache` with a `Put` method. The implementation is a Go struct that embeds `weaver.Implements[Cache]`, which is how the framework recognises it. In `main`, `weaver.Init` starts the app, `weaver.Get[Cache]` returns a handle, and from then on you make ordinary method calls. A code generator does the rest: encoding, stubs, registration.

Deployment is one binary and a small `weaver.toml`: the binary name, optional colocation groups (put two chatty components in one process) and an optional rollout duration. Then:

- `go run .` runs everything in a single process.
- `weaver multi deploy` runs it as multiple processes on one machine.
- `weaver ssh deploy` runs the same binary across machines listed in a file.
- `weaver gke deploy` runs it on Google Cloud, where the deployer builds containers, places components into pods, replicates them and load-balances traffic.

Every component runs at the same code version, and rollouts are blue/green. At the time the deployers covered a local machine, an SSH cluster and Google Cloud, with AWS and Azure pitched as relatively easy to add.

## What do you get for free?

Each component has a logger; metrics include counters, gauges and histograms, plus default metrics for throughput and latency between components. Tracing uses OpenTelemetry once you install a handler in `main`, and then covers HTTP requests and component method calls. `weaver gke profile` profiles every process and merges the result into one profile. The dashboard draws the call graph between components with metrics on each edge.

Testing uses the `weavertest` package, which runs unit tests in single- or multi-process mode by swapping `weaver.Init` for `weavertest.Init`. To check for version-skew bugs, `weaver gke-local` simulates multiple application versions running at once.

One caveat he is careful to state: the framework doesn't hide the network, and developers should treat method calls as remote by default, even though calls within one process are optimised to local calls.

## How do the numbers look?

The benchmark used Online Boutique, eleven microservices, rewritten in Go for a fair comparison, on the Google Cloud deployer. Per the slides, against the non-Weaver version:

- 99th percentile latency: 520 ms, down to 130 ms (Weaver split) and 14 ms (Weaver merged), up to 37x.
- Median latency: 40 ms to 12 ms and 6 ms, up to 7x.
- Autoscaled to 21 VMs versus 10 and 5, up to 4x fewer.
- Go code: 2,647 lines versus 2,117, up to 1.25x less, since there are no protos, service discovery or encoding boilerplate.

The gains come from an encoding with no versioning overhead, a custom TCP-based transport with built-in load balancing, colocation, and routing that improves cache hit ratios.

## Who should watch

Go developers maintaining a fleet of services that always ship together, and anyone who has lost a sprint to protobuf version skew. If your services genuinely use different languages and release cycles, his own data says you are in the minority this framework isn't for.

## Related Conf42 talks

- Bervianto Leo Pratama on [moving a side project to a .NET monolith](https://www.conf42.com/Cloud_Native_2023_Bervianto_Leo_Pratama_lerna_net_projects), also at Conf42 Cloud Native 2023.
- Herve Ah-Leung on [successful microservices architecture](https://www.conf42.com/Golang_2022_Herve_AhLeung_successful_microservices_architecture) at Conf42 Golang 2022.
- Hareesh Iyer on [modernising monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices).

[Watch Robert Grandl's talk](https://www.conf42.com/Cloud_Native_2023_Robert_Grandl_modern_development_distributed_service_weaver)

[Watch the talk on YouTube](https://youtu.be/IucrT-g1OxI).

## Watch the talk

[Modern Development of Distributed Applications With Service Weaver](https://www.conf42.com/Cloud_Native_2023_Robert_Grandl_modern_development_distributed_service_weaver) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
