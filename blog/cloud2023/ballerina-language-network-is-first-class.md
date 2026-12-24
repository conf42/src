# Ballerina makes the network and JSON part of the language

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/ballerina-language-network-is-first-class

In short: Anupama Pathirage (WSO2) at Conf42 Cloud Native 2023 on Ballerina, a language where services, clients, JSON and code-to-cloud artifacts are built in

Most backend code is plumbing: call an endpoint, bind its JSON to a struct, reshape it, call another endpoint. At Conf42 Cloud Native 2023, Anupama Pathirage, Director of Engineering at WSO2, presented Ballerina, an open source language designed around that plumbing, where services, clients, JSON and XML, transactions and even the deployment artifacts are language features rather than libraries.

It is an overview of the language by the team that builds it, so expect breadth over depth, and a short mention of WSO2's Choreo platform at the end.

## What problem is a new language solving?

Her framing: we went from mainframes to client-server to the cloud, and the unit we think in moved from libraries to APIs. Every backend now talks to many systems over many protocols and data formats. On one side sit integration products such as ESBs and BPM tools, powerful but not very cloud native. On the other sit general-purpose languages and frameworks, flexible but without the right abstractions for this domain. Ballerina aims for the middle.

WSO2 had watched integration developers hit the same walls since around 2010, started the language in 2016, shipped the first version in 2019 and the Swan Lake major version in 2022. The syntax is C-family and should feel familiar.

## Data oriented, not object oriented

Pathirage calls Ballerina data oriented. The argument: we used to ship code over the network in RPC style and stopped for security reasons, so now we move data, and the language should make that data easy to model, access and transform. JSON and XML are built-in types alongside string and int, and there is a language-integrated query syntax that looks like SQL for filtering and reshaping data that arrives from the wire.

The type system doubles as a schema language. When an HTTP client call returns JSON, you bind it directly to a record type you defined, with no explicit casting or mapping code; the slides compare it most closely to TypeScript, where data binding is just a type cast.

## Services and clients are keywords

A service is a first-class construct, and what kind of service it is depends on the listener you attach. Attach an HTTP listener and you write resource functions named after HTTP methods (`get`, `post`) plus a path; the listener handles the network details and converts your return values. RPC-style services such as gRPC use remote methods instead. Clients are a language concept too, for gRPC, WebSocket, GraphQL and more, so calling an endpoint and binding the response is a line or two.

Concurrency comes through asynchronous calls, workers and strands (logical threads multitasked cooperatively), with compile-time checks on mutability to catch concurrency bugs before runtime. Transactions get their own syntax that delimits the atomic block.

## The diagram is the code

The feature that gets the most airtime is graphical parity. Every program has an automatically generated sequence diagram in the VS Code plugin, with vertical lines for workers and endpoints and horizontal lines for the calls between them. Her example program pulls from GitHub and writes to Google Sheets. The diagram is editable, and edits generate code, so the two stay in sync. There are also architecture views for multi-component apps and a drag-and-drop data mapper for converting large payloads between types.

## Observability and code-to-cloud

"Every ballerina program is automatically observable by any open telemetry tool," Anupama Pathirage said at Conf42 Cloud Native 2023, covering metrics (Prometheus, Grafana), tracing (Jaeger) and logging, switched on or off rather than wired up.

For deployment, `bal build` with the cloud option generates Docker and Kubernetes artifacts from the code itself (Dockerfiles, deployment and service YAML), with `Cloud.toml` to tune values such as memory. That removes a hand-off between developers and deployment engineers.

## Is it a JVM language?

Today the compiler is written in Java and emits JVM bytecode, which gives you Java interop. But the semantics were designed to be independent of Java and the JVM: nBallerina, a native implementation, was in progress, and a native flag already produced GraalVM native executables. The platform around it includes OpenAPI, GraphQL and gRPC tooling, a test framework with service mocking, standard and extended libraries of connectors, and Ballerina Central for sharing modules.

## Who should watch

Integration developers tired of writing mapping code by hand, and language nerds curious what a type system designed around network data looks like. If you want the concurrency model in detail, she says herself it is too much for a short session.

## Related Conf42 talks

- Anupama Pathirage on [Kubernetes deployments with Ballerina](https://www.conf42.com/Kube_Native_2024_Anupama_Pathirage_kubernetes_ballerina_deployments) at Conf42 Kube Native 2024.
- Anuruddha Liyanarachchi on [real-world network services with Ballerina](https://www.conf42.com/Kube_Native_2023_Anuruddha_Liyanarachchi_network_services_realworld_ballerina).
- Anupama Pathirage on [open source integration with Ballerina](https://www.conf42.com/Kube_Native_2025_Anupama_Pathirage_ballerina_integration_opensource) at Conf42 Kube Native 2025.

[Watch Anupama Pathirage's talk](https://www.conf42.com/Cloud_Native_2023_Anupama_Pathirage_ballerina_programming_language)

[Watch the talk on YouTube](https://youtu.be/3ZjD6yiBVpA).

## Watch the talk

[Ballerina - A Cloud Native Programming Language](https://www.conf42.com/Cloud_Native_2023_Anupama_Pathirage_ballerina_programming_language) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
