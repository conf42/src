# Microservices are supposed to be Dory. Most real apps are Marlin

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/stateful-microservices-open-liberty-kubernetes

In short: Mary Grygleski (IBM) at Conf42 Cloud Native 2021 on keeping state in cloud native microservices with sagas, LRA, JCache and Open Liberty on Kubernetes

The twelve-factor app says processes should be stateless, and then your users want to stay logged in. At Conf42 Cloud Native 2021, [Mary Grygleski](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes), Developer Advocate at IBM, walked through where state lives once a system becomes a set of cloud native microservices: in the infrastructure (StatefulSets, persistent volumes, cookie affinity), in patterns (sagas and MicroProfile Long Running Actions), and in a distributed session cache, which she demoed with Open Liberty, JCache and Hazelcast.

She is upfront that this is exploratory: a new topic for her, and examples that are not production level yet. Treat it as a map of the options, with one worked example.

## Why does a stateless platform need stateful services?

Her framing device is Finding Nemo. Dory forgets everything, which makes her fast and fearless (she happily bounces on jellyfish); Marlin remembers, which makes him careful and slow. Stateless computing is Dory: easy to scale out, trivial to recover after a crash. Stateful computing is Marlin: every new node must sync with the others, and recovery means rebuilding the state the system had before it fell over.

"Realistically, we actually live in a stateful world and we really cannot survive if we are living statelessly," Mary Grygleski said at Conf42 Cloud Native 2021. A logged-in session that doesn't make you reauthenticate on every request is already state.

## How did we do this before the cloud?

In the client-server era the database carried most of the weight, with stateful Enterprise JavaBeans and servlet HTTP sessions on top, and cookies or tokens on the client. She contrasts the two auth styles: a cookie hands the server a session ID it has to look up, while a JWT can carry the session information itself, saving the lookup. The mechanisms haven't changed much; the topology has.

## Where does state go in a cloud native system?

She sorts the answers into layers:

- **Infrastructure**: Kubernetes StatefulSets, persistent volumes and cookie affinity, which take the burden off the application.
- **Caching**: still valid, now distributed.
- **Patterns**: sagas, so a transaction can span services without falling back to two-phase commit. Choreography sagas pass events (order placed, then payment checks the card); orchestration sagas put a coordinator in the middle. She points to Chris Richardson's microservices.io as the reference.
- **MicroProfile LRA** (Long Running Actions): a newer spec, supported in Open Liberty, built on a compensator model. There is no rollback in the database sense; a compensator works out what failed and reinstates the earlier state.

## What does the demo show?

The worked example is the Open Liberty guide on caching HTTP session data with JCache and Hazelcast. A small cart application with JAX-RS endpoints keeps its session in a Hazelcast-backed cache, so the data survives across instances. She runs it with Maven's Liberty dev mode (hot deploy on every change) on OpenJ9 with AdoptOpenJDK 15, then uses the OpenAPI UI to add bananas for $2 and read the cart back.

The demo also shows the usual live-coding weather: the IDE run fails, the fix is running from the right directory in a terminal. Her advice when tooling misbehaves is to drop to the command line. A second repo, a stateful Kubernetes demo with NGINX and Hazelcast by her colleague Graham Charters, is left as homework.

## Who should watch

Java developers moving session-heavy applications into Kubernetes, and anyone who has been told microservices must be stateless and suspects it isn't the whole story. If you already run sagas in production, the theory half will be familiar; the Open Liberty guide is the practical takeaway.

## Related Conf42 talks

- Dmitry Khorev on [the saga pattern for distributed transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) at Conf42 Cloud Native 2023.
- Rafal Leszko on [architectural caching patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes) at the same event.
- Natalie Pistunovich on [writing a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database).

[Watch the talk on YouTube](https://youtu.be/6uQ_TzC1Vbk).

## Watch the talk

[Exploring Stateful Microservices built with Open Liberty in Kubernetes](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
