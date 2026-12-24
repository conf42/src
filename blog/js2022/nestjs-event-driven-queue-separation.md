# When the queue backs up, split it before you buy more workers

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/nestjs-event-driven-queue-separation

In short: Dmitry Khorev (Mero) at Conf42 JavaScript 2022 on scaling event-driven NestJS apps by separating queues before throwing workers at the backlog

A traffic spike in an event-driven app rarely breaks anything loudly. It just makes your most important event wait behind everyone else's. At Conf42 JavaScript 2022, [Dmitry Khorev](https://www.conf42.com/JavaScript_2022_Dmitry_Khorev_scalable_eventdriven_applications_nestjs), Senior Software Engineer at Mero, used a small NestJS demo to show the fix that works first: give mission-critical events their own queue, then scale workers only where the backlog actually is.

It's a short, practical talk: a quick tour of what NestJS offers, a recap of architecture styles, then a Docker demo you can run yourself from his GitHub repo (dkhorev/conf42-event-driven-nestjs-demo).

## What does NestJS bring to event-driven work?

NestJS is a Node.js back-end framework inspired by Angular and built around TypeScript and decorators. Khorev's list of reasons to use it starts with dependency injection, which takes away the chore of wiring a class dependency tree by hand, and continues with abstracted database integration, caching, config, API versioning, queues, and a choice of Express or Fastify for the HTTP server.

For event-driven architecture specifically, the draw is integration. NestJS wraps the Bull package for Redis-backed queues and ships transports for Redis, Kafka, RabbitMQ, MQTT and NATS. Setting up a queue is three steps: install `@nestjs/bull` and `bull`, connect to Redis, register the queue. A service then type-hints the queue in its constructor and the container injects it; a decorated processor class consumes it.

The messaging side has one distinction worth remembering. A client proxy can `send`, which behaves like a synchronous request routed over the broker and waits for the listener's answer, or `emit`, which is fire and forget (or a durable queue event, depending on the transport). On the consumer side, `@MessagePattern` handles the request-response style and lives in a controller; `@EventPattern` can sit in any class and returns nothing.

## Monolith, microservices or events?

Khorev runs through the usual options: a modular monolith, microservices with their own stores talking over HTTP or messaging, event-driven services that emit and stop caring who listens, and the mix most long-lived projects end up with. His argument for NestJS here is that its module system makes it easy to start as a monolith and pull a unit of work out later.

## What happens when traffic triples?

The demo models a trade flow: an API gateway hits a trade service, which emits an event that four other services consume. A side application, his channel monitor, prints each queue's waiting and processed jobs plus the number of workers online. He calls that monitor a powerful pattern for observability and for autoscaling on queue metrics.

Under normal load the waiting count sits at zero. Then `make start-issue1` triples the event flow, jobs pile up, and the trade confirmations, the one event that matters to a user staring at a spinner, queue behind everything else, because a single worker processes events with no priority.

## Which fix comes first?

He lists five options: a bigger worker, more workers, application optimisation, separate queues, and event prioritisation. On the first one he's blunt. "In the node js world, this is rarely a good solution unless you are processing high cpu intensive tasks," Dmitry Khorev said at Conf42 JavaScript 2022. More workers is valid but not always cost effective, and profiling can eat a week for a small win.

So step one is queue separation: the producer emits trade confirmations to a new trades queue, a new Trades service listens to it, and the default listener doesn't change at all. After that, whatever the spike, trades keep flowing and the trades queue shows zero waiting. Step two is targeted scaling: three workers on the default queue only, and over time both queues drain to zero. Prioritisation is the next step he leaves to you, delaying logging and internal metrics in favour of integrations and notifications.

## Who should watch

Node.js developers new to NestJS who want to see queues and brokers wired up in minutes, and anyone whose event-driven system treats every event as equally urgent. It's an intro, not a production war story.

## Related Conf42 talks

- [Reacting to an Event-Driven World](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world) by Grace Jansen at Conf42 Enterprise Software 2021.
- [Demystifying Event-Driven Architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) by Bogdan Sucaciu at Conf42 Enterprise Software 2021.
- [The Node.js Eventloop Fairytale](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) by Lorenzo Pieri at Conf42 JavaScript 2023.

[Watch the talk on YouTube](https://youtu.be/TEZOZQUcplM).

## Watch the talk

[Scalable event-driven applications with NestJS](https://www.conf42.com/JavaScript_2022_Dmitry_Khorev_scalable_eventdriven_applications_nestjs) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
