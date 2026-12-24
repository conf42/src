# GoFr makes inter-service HTTP calls fail politely

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/gofr-interservice-http-circuit-breakers

In short: Divya Darshana of GoFr at Conf42 Golang 2025 demos registered HTTP services with auth, retries, health checks and a circuit breaker in the open-source GoFr framework.

Your order service calls the payment service, and the payment service doesn't answer. At Conf42 Golang 2025, Divya Darshana, an open-source contributor to GoFr, showed how the GoFr framework handles that moment and the boilerplate around it: register a downstream HTTP service once, then get authentication, default headers, health checks, retries and a circuit breaker by configuration rather than by hand-rolled middleware.

Honest scope: this is a framework talk from someone who works on it, with a live demo. If you already have your own HTTP client stack, it's still a tidy checklist of what that stack should do.

## Four ways an HTTP call goes wrong

Divya frames inter-service HTTP around four problems. Latency compounds, so one slow service drags every caller. Failures cascade, whether from hardware, traffic spikes or a misconfiguration. Each call is a security surface on a network you may not fully trust. And without observability, debugging turns into guessing. Her point is that these are business problems as much as technical ones; one outage or breach costs more than the plumbing to prevent it.

## Register once, call from anywhere

The demo is pleasantly small. In `main`, `app.AddHTTPService` registers a downstream service by name and address, and GoFr's container manages it. Inside any handler, the service comes back from the context with `GetHTTPService`, and you call `Get` on an endpoint.

She runs two projects locally on ports 8080 and 8081: a hello handler in one calls a name handler in the other and returns the combined greeting. The payoff is in the logs: GoFr logs the outbound call with the same correlation ID as the parent request, and the traces show the downstream call nested under the handler that made it. Logs, traces and metrics come by default, which she calls one of the framework's distinguishing points.

## Options for the failure you'll eventually have

Configuration is where GoFr does the work:

- **Authentication:** basic auth, API keys or OAuth with client ID, secret and token URL, set globally or per service.
- **Default headers:** declare `Content-Type: application/json` and friends once instead of on every request.
- **Health checks:** ping a service's health endpoint on an interval with a timeout; if it fails, GoFr marks the service unavailable and stops sending to it.
- **Retries:** for example up to five attempts before returning the error, for blips like timeouts.

## Retries alone are a self-inflicted DDoS

The sharpest part of the talk is the warning about retrying blindly. If a service is properly down, every client retrying in a loop wastes resources and piles load onto the thing that's already struggling; enough clients and you have an accidental denial-of-service attack on your own system. GoFr's answer is a circuit breaker: after failures cross a threshold the circuit opens, GoFr polls the health endpoint (by default `/.well-known/alive`) at the configured interval, and closes the circuit when the service recovers.

It's the electrical metaphor taken literally, and it's the right default: retries for transient faults, a breaker for real outages.

## Who should watch

Go developers building their first set of microservices who would rather not reinvent HTTP client resilience, and teams evaluating GoFr specifically. Seasoned distributed-systems folk can skip to the circuit-breaker section; the rest is a clear demo. The GoFr docs and Discord are where she points people for more.

## Related Conf42 talks

- [Aryan Mehrotra on building observable Go microservices with GoFr](https://www.conf42.com/Golang_2024_Aryan_Mehrotra_revolutionize_gofr_observable), the framework's broader tour from the year before.
- [Divya Darshana on bringing clarity to gRPC through GoFr observability](https://www.conf42.com/Observability_2025_Divya_Darshana_clarity_gofr_grpc), the gRPC counterpart to this talk.
- [Herve AhLeung on successful Go for microservices architecture](https://www.conf42.com/Golang_2022_Herve_AhLeung_successful_microservices_architecture).

[Watch Divya Darshana's talk](https://www.conf42.com/Golang_2025_Divya_Darshana_http_communication_apis)

[Watch the talk on YouTube](https://youtu.be/YAg7Wt56VxY).

## Watch the talk

[Interservice HTTP Communication in Golang : The GoFr Approach](https://www.conf42.com/Golang_2025_Divya_Darshana_http_communication_apis) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
