# Java goes cloud native in one sitting, with no slides to hide behind

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/quarkus-live-coding-java-cloud-native

In short: Elder Moraes (Red Hat) at Conf42 Cloud Native 2021 on making Java cloud-native live with Quarkus, Kubernetes, health checks, metrics and Kafka

Java has a reputation for slow starts and heavy containers, and Elder Moraes, Developer Advocate at Red Hat, spent his Conf42 Cloud Native 2021 session arguing against it with his keyboard. He builds a Java service from an empty project with Quarkus, ships it to a Kubernetes cluster on AWS, then bolts on a REST client, health probes, metrics and a Kafka stream, with hot reloads that land in about a second. The takeaway: the cloud-native checklist is mostly a list of Quarkus extensions now.

The format is the point. After a short intro he announces that the slides are done until the last one, and from then on it is terminal and editor. Elder Moraes said at Conf42 Cloud Native 2021: "This is the beauty of the live coding session. We are able to debug the applications."

## What does cloud native look like before you write any code?

He opens with a demo rather than a definition. A blue and a green version of the same app sit behind a load balancer, the browser flipping between them on each request. He adds a canary version without downtime, then rewrites the routing YAML so Chrome users stick to green and Firefox users go to the canary. The same mechanism could route Android, iPhone or all mobile users to a version of their own.

That is the service mesh doing the work: a layer on top of the application that handles traffic, security and load balancing, so the code does not have to. It sets the bar for the rest of the session. Cloud native here means changing what runs in production while people keep using it.

## How fast is Java in dev mode, really?

Fast enough to make the demo work. With Quarkus dev mode running through Maven, every save is hot deployed. The base project started in about one second, a renamed REST endpoint went live in roughly 600 milliseconds, and most later changes took between 1.2 and 2.7 seconds to reload.

The first app manages fruits. He adds Hibernate with Panache over JDBC, a fruit entity and a REST resource, seeds data with an import SQL file, then writes a custom finder that lists fruits by season. All of it runs locally against the live-reloading process, so the feedback loop feels closer to a scripting language than to the Java most people remember.

## From laptop to Kubernetes with two extensions

Deployment is two more extensions: one builds the container image, the other generates and applies the Kubernetes resources. A Maven package with the Quarkus Kubernetes deploy flag set to true then builds the image, pushes it and deploys it. It did not work the first time. He had to log in to his registry and add a certificate trust setting, which is the most honest minute of the talk. Once it was through, the pod came up fast, because a Quarkus app starts fast, and the service answered on its first curl.

## Health checks, metrics, then reactive

The rest of the session walks the features an orchestrator expects:

- **REST client**: the fruits get carbohydrates and calories from the external Fruityvice API through a typed interface.
- **Health checks**: adding the extension alone exposes a health endpoint. He then writes a custom liveness probe and a readiness probe, explaining that Kubernetes restarts what is not live and waits for what is not ready.
- **Metrics**: Micrometer, now the Quarkus default, with MicroProfile Metrics still supported. A counted annotation on a method, a few calls, and the counter shows up on the metrics endpoint.
- **Reactive with Mutiny**: a beer service on Punk API, returning Mutiny types instead of plain objects.
- **Reactive streams with Kafka**: a wine price generator feeding Kafka, with Kafka and ZooKeeper started from a Docker Compose file, and an endpoint streaming priced wines back.

Fruit, then beer, then wine. Whatever else this talk is, it is a well-stocked menu.

## Who should watch

Java developers who still picture cloud native as something done to other languages, and teams weighing Quarkus who want to see the developer loop before reading the docs. He says up front that he skips the details to show the bigger picture, so treat it as a tour of what is possible, not a tutorial you can copy line by line.

## Related Conf42 talks

- Nicolas Frankel on [migrating an app to the cloud with Quarkus, Kotlin, Hazelcast and GraalVM](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm), from the same event.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.
- Jason Dudash on [service mesh in action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action) at Conf42 Cloud Native 2022.

[Watch Elder Moraes's talk](https://www.conf42.com/Cloud_Native_2021_Elder_Moraes_java_code_cloud_native_ready)

[Watch the talk on YouTube](https://youtu.be/uTX_rsBCNys).

## Watch the talk

[Your Java code Cloud Native ready: a live experience](https://www.conf42.com/Cloud_Native_2021_Elder_Moraes_java_code_cloud_native_ready) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
