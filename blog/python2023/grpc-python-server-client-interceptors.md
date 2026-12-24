# gRPC in Python, from one .proto file to interceptors and the browser

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/grpc-python-server-client-interceptors

In short: Aditya Mattos (Kandji) at Conf42 Python 2023 on when gRPC beats REST, and how to build a Python gRPC server and client with protoc and interceptors

If your services spend their day calling each other, gRPC is worth a look, and in Python it takes one `.proto` file and a `protoc` command to get going. At Conf42 Python 2023, Aditya Mattos, Staff Software Developer at Kandji, gave a no-prior-knowledge-required introduction: why gRPC exists, where it hurts, a working Python server and client, interceptors, and how browsers get in through gRPC-Web.

It's a 101 and a good one, with a live demo built on Poetry.

## How did we get from SOAP to gRPC?

Mattos opens with a short history of web APIs. SOAP, from the late nineties and early 2000s, used XML and WSDLs shared between server and client: clumsy and error-prone. REST arrived in the late 2000s, modelling APIs as resources with JSON on the wire, and became the default. GraphQL, from Facebook, lets a client walk a graph and fetch what it needs in a single round trip, which is why it's popular on mobile and wherever bandwidth matters. Apache Thrift (Facebook) and gRPC (Google) solve the same problem, strongly typed and high-performance APIs, and gRPC won on adoption, so that's the talk.

## What you get, and what you pay

The advantages, in his order:

- **HTTP/2 natively**: binary framing and compression make messages smaller, and many calls multiplex over one TCP connection.
- **Code generation**: share the protobuf file and the client generates a stub instead of re-implementing the API.
- **Strong typing**: the protobuf specifies message types, eliminating a big class of untyped errors seen with REST.
- **Streaming**: unary plus bidirectional duplex streaming.
- **Deadlines**: the client tells the server how long to hold the connection; set a one-second timeout and the server can give up after a second.

The costs are just as concrete. It's newer, with bugs (patched quickly, he says). Browsers can't call it natively. You can't just fire up a client and hit an endpoint: you need the proto file and a generated stub first. It's more complicated than REST, and fewer of your users will know how to call it. His use cases follow: service-to-service calls in a microservices architecture (shared protobufs make malformed requests rare), point-to-point real-time communication, and low-latency applications. "Anywhere that you need fast speed, gRPC is usually going to outperform an equivalent REST API," Aditya Mattos said at Conf42 Python 2023.

## The demo: one service, one method

The demo project defines a `Greeter` service in a protobuf file with a single `Greet` method that takes a `GreetingRequest` with a `name` string and returns a `GreetingResponse` with a `greeting` string. That's the entire API. Install `grpcio-tools` and `mypy-protobuf`, run `protoc`, and you get generated Python files "not really meant for human consumption" (his words) that your code imports.

The server side implements `Greet` in its own file under a services folder (a convention of his, one file per method), returning hello plus the name. A `server.py` starts a gRPC server on a thread pool and calls the generated `add_GreeterServicer_to_server`, which he compares to adding a URL path in Django. The client opens an insecure channel to localhost on port 50051, wraps it in the generated `GreeterStub`, builds a request and calls `Greet`. Poetry scripts run both, the name goes in, the greeting comes back, and the project is on GitHub.

## Middleware that lives on both ends

The advanced section is interceptors, gRPC's take on middleware, except that unlike the middleware on most REST services they can live on the client as well as the server. A client interceptor can attach credentials to every message, and a server interceptor can validate them. Typical uses: logging, monitoring, authentication, validation and tracing.

There are four kinds. A client unary interceptor might add device type and OS metadata to a call; a server unary interceptor checks for a valid token and either lets the call continue or ends it. On streams, a client stream interceptor can add a checksum to each video packet it sends, and a server stream interceptor verifies it and asks for a resend if it doesn't match.

## Getting browsers in with gRPC-Web

Because gRPC was designed machine to machine, browsers need gRPC-Web: a slightly different wire protocol that works over HTTP/1.1. The web app generates a client from the same `.proto` file, and a proxy such as Envoy translates on the server side. In exchange, the front end gets the small binary messages too.

## Who should watch

Python developers who've only built REST and want to know whether gRPC is worth it for their internal services, with enough code to start a prototype the same afternoon. If you already run gRPC in production, the interceptor section is the only new ground.

## Related Conf42 talks

- Joe Wingard on [auto-provisioned REST, GraphQL and gRPC](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC) at Conf42 JavaScript 2021.
- Mahendra Bagul on [a secured gRPC server behind the NGINX Ingress Controller on KinD](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server) at Conf42 Golang 2021.
- Akshay Bhat on [GraphQL efficiency and flexibility](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility) at Conf42 Kube Native 2023.

[Watch Aditya Mattos's talk](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis)

[Watch the talk on YouTube](https://youtu.be/kN1uhKzGsyY).

## Watch the talk

[gRPC in Python. Build fast scalable APIs for your services](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
