# Event-driven architecture is a trade, and eventual consistency is the price

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/event-driven-means-eventual-consistency

In short: Bogdan Sucaciu (Deloitte Digital) at Conf42 Enterprise Software 2021 on what event-driven architecture solves for microservices and what it costs

Event-driven architecture is usually sold as the way to build real-time systems. At Conf42 Enterprise Software 2021, Bogdan Sucaciu, tech lead at Deloitte Digital and a Pluralsight author, argues that's the wrong reason. Few use cases truly need events for speed (real-time analytics, fraud detection, sensor readings). The real win is fixing the data-access mess microservices create, and the price is strong consistency.

He uses Apache Kafka to illustrate, and is upfront that seasoned Kafka users won't learn much new about Kafka itself. The value is in the framing.

## What problem do events actually solve?

He starts, provocatively, by praising the monolith: simple, one process, one database. Its weakness is scaling, both of the process and of the team arguing over a button colour. Microservices fix that and introduce a new problem: every domain needs data owned by other domains. A payment needs card details, but also the user's name and address from another service, and one incoming REST call can fan out into 20 or 30 more. Distributed transactions, timeouts, coupling and data ownership follow.

Event streams cut that knot. Producers write to a stream; consumers subscribe. Control is inverted: the consumer fetches what it needs instead of the producer pushing to known clients. Subscribing to a stream or two beats making 30 API calls.

## The rules of the stream

A few design rules stand out:

- **One producer type per event stream.** Many instances of the same producer are fine; mixing producer types into one stream complicates consumption a lot.
- **Consumers are flexible.** Many consumers can read one stream, and one consumer can read many.
- **Producers don't know consumers, and vice versa.** Only the architecture diagram does.
- **Anything you can subscribe to asynchronously is a stream**: queues, topics, logs, websockets, reactive APIs. The difference that matters is that queues and websockets let you react once and the event is gone, while topics and logs persist events so you can replay them. Kafka uses topics backed by logs, which is a big part of why it suits this style.

## What does it cost?

"the key to building successful event driven architecture is understanding and accepting eventual consistency," Bogdan Sucaciu said at Conf42 Enterprise Software 2021.

You can't take a synchronous REST flow and transliterate it into events and expect it to work. Not every flow should be event-driven, and real systems end up a mix of synchronous APIs and events.

## Commands, queries and two kinds of events

He separates commands (directed, effect in the future, maybe a response), queries (directed, present state, always a response) and events (undirected, something that already happened, never a response). Events come in two flavours.

**Event notification**: tell the world something happened and don't care who listens. His example is a large e-commerce site that sends an event every time your cursor hovers over a product, then uses those hovers to build the suggestions at the bottom of the page. In the Kafka demo, one producer emits a record every second and three consumers each receive every event almost simultaneously, with the consumer side being a poll inside a `while (true)` loop.

**Event-carried state transfer**: send the changed state. The trap is sending too little. An address-change event with only the new address breaks the tax service that needs the old one, which then calls back to the source system, and you've rebuilt the coupling you were escaping. Design events so consumers never need to query back.

## Event sourcing, and why Git is one

The most demanding pattern is event sourcing: append every change to a log and replay it to get current state. His bank account opens at zero, takes deposits of 500 and 200, pays 300 for a new TV, and replaying the log gives 400. Git works the same way: your working tree is a replay of commits.

In Kafka terms, each consumer builds its own materialised view from the log. If one consumer's data store is wiped, the others don't notice; you bring up an empty store, rewind to the beginning of the log and rebuild.

## Who should watch

Engineers whose microservices talk mostly over REST and who keep adding calls to assemble one response. It's a concepts talk with a small Kafka demo, not a Kafka operations guide.

## Related Conf42 talks

- Grace Jansen on [reacting to an event-driven world](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world) at the same event, which picks up where this leaves off with Kafka configuration.
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system).
- Lorna Mitchell on [going big with Apache Kafka](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source).

[Watch Bogdan Sucaciu's talk](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka)

[Watch the talk on YouTube](https://youtu.be/xi6q2FLL2S8).

## Watch the talk

[Demystifying Event-Driven Architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
