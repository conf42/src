# Building your own web server in C# teaches you what Nginx hides

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/build-your-own-web-server-in-csharp

In short: Lucas Girardin at Conf42 Cloud Native 2025 builds a .NET web server from a TCP listener up: connection limits, middleware, an admin API and per-module logs.

A web server is basically an infinite loop, until you have to run one. At Conf42 Cloud Native 2025, Lucas Girardin, a cloud specialist who moved from software engineering into SRE work, showed how he built his own web server in C# on .NET, and why each feature he added (connection limits, a middleware pipeline, an admin API, module-aware logging) is a small lesson in how production servers behave.

The motivation is honest. Software engineers mostly build applications and features, not systems. Once his job shifted to monitoring and automating services, the systems underneath became the interesting part, and a web server is the right size: far simpler than a database, but with enough real problems to stay educational.

## Start with a socket and plain text

Step one is a TCP listener on an address and a port. Step two is answering in HTTP, which is easy to read and easy to parse: a status line, headers and a body, separated by blank lines. A hard-coded "hello world" response is enough to see curl accept it. Then you parse the request line and start routing.

Lucas also picked .NET for a practical reason: he wanted the server to run on Windows as well as Linux, the way Apache in a WAMP stack once did, and .NET lets the same C# run on both. Paths, metrics and scripting still differ per platform, handled behind abstractions.

## Connections are a budget

Connections consume resources, so the server has two thresholds. Below the first, it serves requests normally. Above it, it still accepts the connection but answers immediately with a 500, the cheapest path that still tells the client what happened. Past the second threshold, it closes new connections without a response. Brutal for clients, necessary for survival. That three-tier shape is a nice mental model for load shedding in any service.

## Everything interesting is middleware

Each accepted request goes through a pipeline: a chain of middleware that each take an HTTP context, do one job and call the next. His chain runs logger, authentication, directory, routing and a terminal middleware, built back to front. The router finds `index.html` under the web root, sets the MIME type, content length and status, and attaches the response to the context instead of sending it, because later middleware may still want to change it. Because every request has to pass through the chain, authentication or rate limiting slot in at one place.

## Operate it over HTTP, not SSH

Lucas wanted to manage the server remotely through endpoints, not by logging in to the host. So the server runs two independent modules: the web module on 8080 and an admin module on 4040, each with its own pipeline. The admin middleware exposes status, reload, restart and logs, protected with basic authentication (which he flags as fine for a demo, not for production without HTTPS). A script endpoint lists scripts in a folder and runs one by name, so admins aren't limited to the endpoints he anticipated.

## AsyncLocal keeps logs honest

Both modules are instances of the same class and share the logger middleware, so how does a log line know which module wrote it? The answer is a static execution-context class holding an `AsyncLocal` logger. Each module sets its own logger in its start method, child tasks inherit it, and any code running under that module logs with the right name. It is the cleanest .NET-specific idea in the talk.

## Who should watch

Backend engineers who use Kestrel, Nginx or Apache daily and want to know what they do, SREs who want a weekend project, and .NET developers curious about `AsyncLocal`. He closes with the challenges left on the table: caching, multiplexing, HTTPS, better auth and metrics.

## Related Conf42 talks

- Kazuki Higashiguchi's [HTTP Server on random available port in Go](https://www.conf42.com/Golang_2022_Kazuki_Higashiguchi_http_server_on_random_available_port) is a short look at one listener detail.
- Sandeep Bhat's [Developing custom Load Balancer using Envoy](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy) is the next layer out.
- Hamida Rebai's [Architecting .NET Microservices in a Docker Ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem) puts .NET services into containers.

[Watch Lucas Girardin's talk](https://www.conf42.com/Cloud_Native_2025_Lucas_Girardin_c_web_servers)

[Watch the talk on YouTube](https://youtu.be/ezE-e0_DZBk).

## Watch the talk

[Why and how build your own web server in C#](https://www.conf42.com/Cloud_Native_2025_Lucas_Girardin_c_web_servers) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
