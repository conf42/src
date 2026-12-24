# An e-commerce backend split by business capability, not by tech stack

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/microservices-ecommerce-backend-primer-nodejs

In short: Jubin Thomas (Signet Jewelers) at Conf42 JavaScript 2024 on sizing e-commerce microservices by business domain and building them with Node.js, Express and MongoDB

How big should a microservice be? Jubin Thomas, Technical Architect at Signet Jewelers, answers that at Conf42 JavaScript 2024 by refusing the question: size follows the business function, not a line count. His talk is a first tour of an e-commerce backend built as microservices, from domain boundaries through testing, Docker and Kubernetes, to a small order service in Node.js, Express and MongoDB.

Set expectations accordingly. This is a primer that covers a lot of ground quickly, aimed at developers who are about to break up their first monolith rather than teams already running a hundred services. The AMQP part of the title gets a mention as a prerequisite (RabbitMQ, if you use a message broker) rather than a section of its own.

## What is the right size for a microservice?

He defines a microservice as "an approach to engineering focused on building single function modules with well defined interfaces and operations," Jubin Thomas said at Conf42 JavaScript 2024. His sizing rule follows from that: the business function a service performs matters more than its scale. One service might hold a dozen entities, another a couple of dozen; what matters is that each maps to a bounded context from domain-driven design. User stories are the tool he recommends for finding where one business domain ends and the next begins.

That also changes how teams are drawn. In a monolith shop, teams tend to split by technology or skill set. In a capability-centric design, each product team owns a business capability end to end.

## The four services every shop needs

His minimal e-commerce split is shopping cart, order, customer and inventory. In the monolith they share one database behind one business-logic layer. In the microservice version each owns its own store, and he deliberately shows them mismatched: customer in Redis, order in MongoDB, shopping cart in Microsoft SQL Server, inventory in Oracle 12c. Polyglot persistence is the point, not an accident.

Inside the order service he uses an aggregate root: the order ties together customer, shipping address and a payment strategy, which in turn can be a credit card, cash or a bank transfer. Adapters wrap database access and APIs, and converters handle chores like mapping enums to integers in the database. He also flags the classic CRUD trap for shared models: read and write representations drift apart, records get locked under contention, and permissions get messy because every entity is both read and written.

## Testing, containers, orchestration

The testing section walks the usual pyramid for distributed systems: unit, component, integration, contract and end-to-end tests, the contract layer being the one that catches two services disagreeing about an interface. Docker gets the build, ship and run summary, and Kubernetes the pods, services, scheduling, scaling and self-healing tour. If you already run containers, this is the part to skim.

## A tiny order service in Express and MongoDB

The code half is a five-file Node.js app for ordering a product: `db.js` opens the MongoDB connection through Mongoose; a product model (description, name, ID, brand) with an Express server on port 3000 exposing POST, GET-by-ID and DELETE routes; and an order model (product ID, initial date, delivery date) with its own server that saves new orders and fetches them, all or by ID. It is small on purpose: two services, two schemas, two servers, each changeable without touching the other, which is the conclusion he lands on.

He picks Express for the demo and names NestJS as the other popular option for Node.js microservices.

## Who should watch

Developers and students who want the whole microservices vocabulary in one pass, with a concrete e-commerce split to hang it on. If you're after messaging patterns, sagas or scaling numbers, look at the related talks below.

## Related Conf42 talks

- Dmitry Khorev on [scalable event-driven applications with NestJS](https://www.conf42.com/JavaScript_2022_Dmitry_Khorev_scalable_eventdriven_applications_nestjs) at Conf42 JavaScript 2022.
- Chad Green with [a defence of microservices architecture](https://www.conf42.com/Cloud_Native_2025_Chad_Green_microservices_architecture_defense) at Conf42 Cloud Native 2025.
- Mohammed Zubair Ahmed on [a real-time chat for 100k users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) at Conf42 JavaScript 2024.

[Watch Jubin Thomas's talk](https://www.conf42.com/JavaScript_2024_Jubin_Thomas_30_scalablebackend_microservices_ecommerce)

[Watch the talk on YouTube](https://youtu.be/NCsNwmeNDs4).

## Watch the talk

[Building Scalable E-Commerce Backend with Microservices (Node.js, Express, MongoDB, AMQP)](https://www.conf42.com/JavaScript_2024_Jubin_Thomas_30_scalablebackend_microservices_ecommerce) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
