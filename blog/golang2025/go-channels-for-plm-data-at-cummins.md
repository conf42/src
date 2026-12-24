# How Cummins rebuilt a PLM data platform around Go concurrency

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/go-channels-for-plm-data-at-cummins

In short: Krishna Baride of Cummins at Conf42 Golang 2025 on goroutines, channels, zero-allocation parsing and gRPC behind a faster product lifecycle platform.

Product lifecycle management systems are where CAD files, specs, test results and regulatory paperwork go to wait in line. At Conf42 Golang 2025, [Krishna Baride](https://www.conf42.com/Golang_2025_Krishna_Baride_plm_ai_scaling), Senior IT Leader for PLM and product owner at Cummins, described how his team replaced that queue with Go microservices built on goroutines, channels and some carefully avoided allocations, and fed the result into AI pipelines.

## The problem is a monolith with a sequential pipeline

Krishna names three pain points. Product data volume keeps growing with product complexity. Legacy PLM architectures sit on monolithic databases and process data sequentially, so they cannot scale. And engineering, manufacturing and quality each keep data in their own systems and formats, so cross-team handoffs stall.

The talk is the story of attacking all three with Go. It is a tour of the architecture rather than a code walkthrough, so expect boxes and patterns, not listings.

## Parse once, in parallel, without feeding the GC

The foundation is an ingestion and transformation engine. Specialised parsers convert proprietary CAD formats into standardised data for analysis and visualisation tools. Goroutines then process different sections of complex product hierarchies at the same time, with synchronisation primitives keeping the result consistent.

The detail Go engineers will appreciate is the zero-allocation strategy: custom memory management so transformations do not allocate new objects each time. Krishna credits it with cutting garbage collection pressure and improving throughput by 85%. Anyone who has watched pprof turn into a flame graph of `runtime.mallocgc` knows why that matters.

## Channels as the company notice board

To fix the cross-team silos, the team built an event-driven notification system on Go channels. Significant data changes publish events into a non-blocking, channel-based system, so producers never wait on consumers. A central dispatcher routes events by payload with acknowledgements, and aggregated streams feed real-time dashboards that show process status to every team at once.

Around that sit the usual scale-out companions: a multi-tier cache with local caches backed by Redis clusters, a machine learning model that predicts likely access patterns and prefetches data before the request arrives, and publish-subscribe invalidation to keep caches coherent across nodes.

## The concurrency kit for AI pipelines

Plugging AI into PLM pushed the team further into Go's lower levels. Krishna describes custom synchronisation primitives coordinating AI pipeline execution across services, memory pools of pre-allocated buffers for large batches, and lock-free data structures built on atomic operations for concurrent access that scales with cores.

Services talk over gRPC, with strongly typed protocol definitions, code generated from interfaces, bidirectional streaming over multiplexed connections and client-side load balancing. On the operations side he lists GC tuning, back-pressure to stop overload, continuous profiling with Go's built-in tools to steer resource allocation, mutual TLS between services, and rate limiting.

The headline outcome, per the talk title, is product launches about 40% faster, which Krishna ties to the combination of Go microservices, AI integration and the event-driven design rather than to any single trick.

## Who should watch

Engineers modernising heavy enterprise systems, especially in manufacturing, and Go developers looking for a real-world catalogue of which concurrency patterns earn their complexity. The recording's audio is rough in places, so keep the slides open.

## Related Conf42 talks

- [Plugging Quantum Power into PLM, Teamcenter](https://www.conf42.com/Quantum_Computing_2025_Pradeep_Karanam_plm_teamcenter) by Pradeep Karanam, another angle on PLM performance.
- [Go Concurrency powering a Gigabyte scale real-world data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) by Chinmay Naik, for goroutine pipelines with code.
- [Bringing Clarity to gRPC through GoFr: The Role of Observability](https://www.conf42.com/Observability_2025_Divya_Darshana_clarity_gofr_grpc) by Divya Darshana, on seeing inside gRPC services.

[Watch Krishna Baride's talk](https://www.conf42.com/Golang_2025_Krishna_Baride_plm_ai_scaling).

[Watch the talk on YouTube](https://youtu.be/OYMxKxU0bHU).

## Watch the talk

[Scaling PLM Systems with Go: Building High-Performance AI Pipelines for 40% Faster Product Launches](https://www.conf42.com/Golang_2025_Krishna_Baride_plm_ai_scaling) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
