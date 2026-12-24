# Build your own L7 load balancer from Envoy, a Go control plane and cloud-init

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/envoy-load-balancer-go-control-plane

In short: Sandeep Bhat (Harness) at Conf42 Golang 2024 on a cloud-agnostic L7 load balancer from Envoy, a Go xDS control plane and cloud-init

A managed cloud load balancer is convenient right up until you need the same thing on three clouds, or notice what it costs at idle. At Conf42 Golang 2024, Sandeep Bhat, Staff Software Engineer at Harness, shows how to assemble a layer 7 load balancer from parts: Envoy as the data plane, a small Go control plane that feeds it configuration over gRPC, and a cloud-init script that boots both on any VM. The demo ends with a backend killed mid-traffic and the balancer quietly routing around it.

## What does the load balancer need to do?

He starts from first principles. Load balancing spreads incoming traffic across application servers so none is overwhelmed, gives you high availability when one dies, and lets you scale horizontally. Round robin, weighted round robin and least connections are the usual algorithms. The cloud versions (AWS ALB, Azure Application Gateway, GCP's offering) all boil down to incoming traffic, rules, and target groups. The talk deals with layer 7 only.

His requirements list: spread traffic over multiple backends, serve multiple domains from one balancer, health-check targets out of rotation, run on any cloud, and scale by picking a bigger or smaller VM.

## Why Envoy, and which parts of it?

Envoy is a CNCF graduated project that came out of Lyft, written in C++, with about 19k commits and 22k GitHub stars on his slides. It is a layer 7 reverse proxy whose behaviour is built from chained filters, much like middleware in an API server, and it already does service discovery, load balancing, health checks, rate limiting and observability.

The pieces he uses: listeners (ports 80 and 443), filter chains (domain matching and anything else that should act on the request), clusters (logical groups of upstreams for a domain or path), upstreams (individual VMs) and secrets (certificates). A static config with a round-robin cluster and an HTTP health check every 5 seconds with a 2-second timeout is enough for one service. It does not scale to adding domains without restarts.

## The Go control plane is the interesting bit

Instead of a static file, Envoy boots with dynamic resources: Listener Discovery Service and Cluster Discovery Service, both pointed over gRPC at an `xds_cluster` on 127.0.0.1:18000. That cluster is the Go control plane, running on the same VM as a systemd service next to Envoy.

The control plane is small. One goroutine runs the xDS gRPC server backed by a snapshot cache; another runs a sync loop, a `time.Ticker` in a `for`/`select`, that polls an API server for the latest configuration and pushes a new snapshot into the cache. He notes websockets would beat polling. The API server sits outside the VM and reads from a database (a Postgres JSONB column works) where each row describes a host, its target IPs, incoming and outgoing ports, and health-check settings.

Add a domain to the database, and on the next sync Envoy picks it up without a restart or downtime.

## Cloud-init makes it cloud-agnostic

Packaging is a cloud-init user-data script that installs Envoy as a service, downloads the control plane binary and starts both. Setting `scripts-user` to `always` in `cloud_final_modules` makes the script run on every boot, not just the first, which doubles as an upgrade path for new control plane versions. The same script works on AWS, GCP and Azure.

## Is it actually cheaper?

His comparison uses Ohio (US East) prices: an ALB at $0.0225 per hour comes to about $16.20 a month before any Load Balancer Capacity Unit charges for connections, bytes and rules, while a t2.micro at $0.0116 per hour is about $8.30 a month plus traffic. He counts only the base components on both sides, so treat it as a floor rather than a full TCO; your own LB is also yours to patch, monitor and keep highly available, which the talk doesn't cost out.

## The demo

Three terminals (Envoy, the API server, the control plane), an `/etc/hosts` entry pointing his test domain at localhost, and two Nginx VMs on AWS that print their own IP. Sandeep Bhat said at Conf42 Golang 2024 as requests alternated between the two: "So as you can see here, it's routing traffic evenly across both of them." He stops one VM, the health check fails it out, and every request lands on the survivor.

## Who should watch

Platform engineers who need the same edge on several clouds or on-prem, and Go developers who have heard of xDS and want to see how small a working control plane can be. It is an architecture walkthrough with code snippets rather than a production-hardened design: TLS, HA for the balancer itself and the control plane's failure modes are left as exercises.

## Related Conf42 talks

- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh), where Envoy usually lives.
- Rohit Ghumare on [sidecarless service mesh](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).
- Ivan Lemeshev on [keeping Go services up during traffic spikes](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) at the same event.

[Watch Sandeep Bhat's talk](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy)

[Watch the talk on YouTube](https://youtu.be/TCGsSSHPYUw).

## Watch the talk

[Developing custom Load Balancer using Envoy](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
