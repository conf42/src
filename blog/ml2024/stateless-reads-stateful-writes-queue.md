# Scale the stateless half, queue the writes, guard the race

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/stateless-reads-stateful-writes-queue

In short: Mike Malyi (Youhodler) at Conf42 Machine Learning 2024 on splitting services into stateless and stateful parts, CQRS, idempotency and queues

Not every service can be stateless, but most of a service can be. At Conf42 Machine Learning 2024, Mike Malyi, Senior Software Engineer at Youhodler, made the case for hybrid microservices: split each service into stateless components you can run in any number of instances and a few stateful ones that own the data, route reads and writes with CQRS, and move the conversation between them onto a message queue.

It's a backend architecture talk at an ML conference, and the ML link is light: pre-trained model services that take an image and return a classification are one of his examples of things that are naturally stateless. The rest applies to any system that has to survive more requests tomorrow than today.

## What do you get from stateless services?

Nothing is kept between requests, so every request carries what it needs. That buys horizontal scaling (add or remove instances with the load, which Kubernetes makes easy), failover without losing state, simpler deploys, load balancers that can send any request anywhere, and authentication that verifies each request on its own. His examples: API gateways, auth servers that mint tokens from the credentials in each request, load balancers, notification services sending SMS and email, and pre-trained model services.

## What do you do with the stateful part?

Split it out. Stateless components take incoming requests and do computation, data processing and validation; stateful components store and change state with whatever specialised storage they need. Both can live in one repository and be started from different entry points, and you run many more stateless instances than stateful ones, because the stateful side needs synchronisation and doesn't scale horizontally as easily.

CQRS (command query responsibility segregation) is the routing rule. Commands, which change state, go to stateful components; queries, which read, go to stateless ones. Reads and writes then scale independently and can use different data models.

## Why are synchronous calls a trap under load?

The stateless component calls the stateful one over HTTP or RPC and waits. It's easy to build, the client gets an immediate answer and the data flow is easy to trace. The price: if the stateful component is down, the request fails; under high load it becomes the bottleneck; and complex stateful work adds latency to every call. His mitigations are load balancers in front of stateful instances where you can run more than one, RPC over a broker like RabbitMQ, and timeouts with retries, with the catch that you can't blindly retry a request whose first attempt has an unknown outcome.

## How do you stop the race condition?

Race conditions are, in his words, the "source of my daily headache": several stateless instances updating the same state in one stateful component at once. Three defences:

- **Locks and transactions**: a database that supports transactions, operations grouped so they run all or nothing.
- **Idempotency**: operations that can be repeated safely, through unique request identifiers, conditional requests and the right response codes. He notes that fintech companies love it because it stops them spending money twice.
- **Data versioning**: a version field checked before every update; if it changed since the read, reject and retry.

## Why go async?

The bigger fix is to stop waiting. The stateless component validates the request, builds a command (say, create order) and puts it on RabbitMQ or Kafka; the stateful component picks it up and writes to the database. Because most requests succeed, the stateless side can send an optimistic response without waiting for the stateful side. Event-driven architecture goes one step further: the stateless side publishes events, and the stateful component, the notification system and analytics all subscribe, so adding a new consumer doesn't touch the producer.

Then watch the queues. "Pay particular attention to the number of unprocessed messages in the queue. If this number grows, something may be wrong," Mike Malyi said at Conf42 Machine Learning 2024. He also asks for clear contracts and documented events and commands, so new components can plug in without archaeology.

## Who should watch

Backend engineers whose service has outgrown one instance, and ML engineers putting model inference behind an API who want the surrounding system to scale with it. If you already run CQRS with an outbox and idempotency keys, this is a recap; if those words are new, it's a compact map.

## Related Conf42 talks

- Julien Jakubowski on [choosing the right messaging platform](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq) at Conf42 DevOps 2024.
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) at Conf42 Cloud Native 2024.
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.

[Watch Mike Malyi's talk](https://www.conf42.com/Machine_Learning_2024_Mike_Malyi_efficiency_microservices_request)

[Watch the talk on YouTube](https://youtu.be/phD-V0uUsW8).

## Watch the talk

[Efficiency through Stateless Microservices: Streamlining Request Handling](https://www.conf42.com/Machine_Learning_2024_Mike_Malyi_efficiency_microservices_request) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
