# A service mesh moves five jobs out of your code, but not telemetry

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/service-mesh-for-developers-five-jobs

In short: Rosemary Wang (HashiCorp) at Conf42 Cloud Native 2022 on what a service mesh replaces in application code, shown with Consul and Envoy

Most service mesh material is written for the operator who installs it. At Conf42 Cloud Native 2022, Rosemary Wang, Developer Advocate at HashiCorp, flips that: she maps each thing developers already do in code (service discovery, load balancing, security, traffic management and telemetry) to what the mesh does instead, with a live Consul and Envoy setup running Java and .NET versions of the same service.

The takeaway: the mesh can take over most of that work, but tracing still needs your application's help.

## How did she end up with a mesh?

A security engineer told her "we must have a service mesh". What they actually wanted was mTLS between every service, and the application team's objection was fair: refactoring every app to load and validate certificates would take forever. Digging in, she found that encryption was one of five ways services depend on each other, and each was handled by a different tool or library.

The mesh answer is a proxy (Envoy in her demo) next to every application instance, through which all traffic flows, plus a control plane that pushes configuration to those proxies. On Kubernetes an annotation injects the proxy; on a virtual machine running an older app, Consul can run it as a process sidecar.

## What does each job look like on both sides?

- **Service discovery**: Spring has Eureka and an annotation; not everything is Spring, or even Java. In the mesh, proxies register the service, and Envoy's admin endpoint shows the service-to-IP mappings Consul pushed out.
- **Load balancing**: Spring gives you Feign clients. In Consul, a service splitter sends 50% to v1 and 50% to v2, which turns into Envoy weights of 5000 and 5000. Her curl loop alternates between the Java and the .NET backends behind one name.
- **Security**: in .NET, certificate validation is custom code. In the mesh, mTLS happens between proxies, with one caveat she spells out: traffic between a proxy and its own application instance is not encrypted. API authorization moves too: a Consul intention lets the report service call the expense service only on the trip endpoint with a GET, and Envoy enforces it as a filter.
- **Traffic management**: watch the vocabulary. An Envoy circuit breaker sets maximum pending and concurrent connections; outlier detection is what ejects an instance after, say, more than three HTTP 500s. Together they make the circuit breaker pattern. In Consul that is a passive health check.

## Why telemetry is the exception

"Just because you have a service mesh doesn't mean that you get telemetry out of the box," Rosemary Wang said at Conf42 Cloud Native 2022. Traces have to be propagated by the application, so you still instrument it: OpenTelemetry libraries in .NET, the OpenTelemetry agent for Java.

Two practical lessons from her setup. First, the instrumentation's trace format must match the tracer configured in Envoy. Older Envoy versions mostly spoke Zipkin, so she standardised on Zipkin spans as the lowest common denominator and sent them to Jaeger. Second, merge your application's Prometheus metrics into the proxy's metrics endpoint (Consul has an annotation for it), so Prometheus scrapes one place and the app itself stays off the network. With every hop instrumented, from the Kong gateway through the proxies to the database call, the full trace finally shows up.

## Who should watch

Developers who have been handed a mesh and told to use it, and platform engineers who need to explain to app teams what to delete and what to keep. She is explicit that this is not a verdict on whether you need a mesh: most apps end up with some logic in code and some in the mesh.

## Related Conf42 talks

- Jason Dudash's [introduction to service mesh in action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action), the Istio take from the same event.
- Rob Richardson on [service mesh](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh) at Conf42 Kube Native 2023.
- Rosemary Wang on [handling secrets](https://www.conf42.com/Cloud_Native_2025_Rosemary_Wang_secrets_handling_security) at Conf42 Cloud Native 2025.

[Watch Rosemary Wang's talk](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh)

[Watch the talk on YouTube](https://youtu.be/slyuCb4HgH4).

## Watch the talk

[A Developer’s Introduction to Service Mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
