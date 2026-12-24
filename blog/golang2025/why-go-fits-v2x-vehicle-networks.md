# Why Go fits V2X networks for connected vehicles

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/why-go-fits-v2x-vehicle-networks

In short: Utham Kumar at Conf42 Golang 2025 on building vehicle-to-everything systems in Go, from goroutines and channels to Kubernetes and pprof.

A connected intersection is a concurrency problem with brakes attached: thousands of vehicles, roadside units and pedestrians' phones all sending small, time-sensitive messages at once. At Conf42 Golang 2025, Utham Kumar, a program and product leader whose career runs through Visa, T-Mobile, Verizon, Lenovo and IBM, made the case that Go's goroutines, channels and standard library are a natural fit for vehicle-to-everything (V2X) communication.

This is an overview of why Go suits the domain, pitched at architects and product people, rather than a walkthrough of a specific codebase.

## V2X is a message bus with lives on it

Utham starts with the definition: V2X covers vehicle-to-vehicle, vehicle-to-infrastructure and vehicle-to-pedestrian, one network where cars, traffic signals and people can talk. The industry figures he quotes are big: up to 40% fewer collisions, around 30% better traffic flow and faster emergency response. He also expects over half of new vehicles to ship with V2X capability by 2030.

## Goroutines and channels match the shape of the traffic

The Go argument is straightforward and well made. Goroutines are lightweight enough to hold thousands or even millions of simultaneous connections. Channels pass data between them safely, which prevents race conditions when several vehicles share time-sensitive state. The result is highly parallel event processing, which is what reading sensor data from many vehicles at once requires.

He adds the operational side: fast start-up, small memory per goroutine for edge devices, and pprof and tracing to find bottlenecks. His benchmark targets are concrete: under 100 milliseconds end to end for collision avoidance, 500,000-plus messages per second sustained, 99.99% uptime via circuit breakers, and a 25% performance gain from iterative profiling.

## The standard library is half the stack

A good chunk of the talk is a reminder of what Go gives you for free: networking and cryptography packages for authenticated, encrypted traffic between vehicles, and HTTP and JSON support for over-the-air updates, telemetry APIs and cloud calls. In safety work, fewer third-party dependencies is a feature, not a limitation.

## The reference architecture

The architecture slide is the most reusable part: API gateways for secure telemetry ingestion, real-time messaging over NATS, Kafka or MQTT, and specialised services for collision detection and route optimisation. The Go microservices run on Kubernetes, roll out through CI/CD with canary releases, and process data first on edge nodes before the cloud aggregates and sends instructions back. He cites horizontal scaling to around 600,000 messages per second.

## Security and the community

On security he lists TLS for transport, ephemeral key rotation against replay attacks, elliptic-curve cryptography and post-quantum work in the Go community. He also points out that built-in concurrency primitives make it less likely you introduce threading bugs that turn into security holes.

## Who should watch

Architects and technical product managers evaluating a language for connected-vehicle or IoT messaging. Experienced Go developers already know the concurrency pitch; the value for them is the domain framing and the reference architecture. There is no live code, and the crash-reduction figures come from pilot deployments the talk does not detail.

## Related Conf42 talks

- [Spandana Sagam and Govardhan Reddy Kothinti on securing the future of mobility](https://www.conf42.com/DevSecOps_2024_Spandana_Sagam_Govardhan_Reddy_Kothinti_mobility_vehicles_transportation).
- [Rajesh Reddy's introduction to ADAS and autonomous driving](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles).
- [Lorna Mitchell on going big with Apache Kafka from Go](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source).

[Watch Utham Kumar's talk](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles)

[Watch the talk on YouTube](https://youtu.be/hs2pBwUnEIc).

## Watch the talk

[Building Robust V2X Communication Networks in Go: Scaling Connected Vehicle Systems for Urban Mobility](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
