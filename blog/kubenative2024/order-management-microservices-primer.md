# Carving an order management system into microservices, one capability at a time

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/order-management-microservices-primer

In short: Jubin Thomas (Signet Jewelers) at Conf42 Kube Native 2024 on splitting order management into capability-sized microservices on Docker and Kubernetes

A shopping cart, an order, a customer and an inventory record do not have to share a database, a deploy or a release date. At Conf42 Kube Native 2024, Jubin Thomas, Technical Architect at Signet Jewelers with 14+ years in supply chain and retail, walks through how to split an order management system into microservices sized by business capability, and how Docker and Kubernetes carry them to production.

Honest scope first: this is a primer. It covers the vocabulary and the reference diagrams of microservice design for a retail order system in about twenty minutes. The abstract also promises resilience and integration techniques; the talk itself spends its time on decomposition, testing layers and the Docker and Kubernetes basics. If you are new to the topic it is a tidy map. If you already run microservices, skim it for the order-domain example.

## How big should a microservice be?

Thomas's answer is that the business function or domain decides, not the scale. In an order management system, payments and checkout are separate modules because they are separate capabilities. One service might hold a dozen entities and another just one; what matters is which business domain it owns. "Emphasizing user stories will enable us to precisely outline the limits of the business domain," Jubin Thomas said at Conf42 Kube Native 2024.

The comparison with the monolith is the familiar one, made concrete. The monolith bundles the RDBMS, a Java backend and a JSP or ASP front end into one unit: every feature redeploys the lot, and scaling means running more copies of the entire application. His microservice version breaks out shopping cart, order, customer and inventory, each with its own store: Redis for customers, MongoDB for orders, SQL Server for the cart and Oracle for inventory. He describes the result as loosely coupled services with bounded contexts, a natural consequence of applying the single responsibility principle at the architecture level.

## Capability-centric design and the aggregate root

In his capability-centric design each capability gets its own front end, back end and database, plus a product team that runs it. The domain-driven design part centres on the aggregate root: any reference from outside an aggregate goes only to its root, so the root can guard the integrity of the whole. Order is the root in his example, linked to a customer, to line items, to a shipping address and to a payment strategy that can be credit card, cash or bank transfer.

The shopping cart example then lays the order service out as ports and adapters: domain entities (order, item, shipping address, payment), ports such as an order repository, order service and order query web service, adapters holding the real database and API implementations, and converters. The detail that makes it real is the status converter: an order status of complete is stored as the integer 100 in the database.

## Where plain CRUD starts to hurt

He also lists the problems with a single CRUD model in a busy order domain: the read and write representations of the data drift apart, records can clash when multiple actors work on the same data in parallel, the risk grows with complexity and throughput, and security gets harder because every entity is exposed to both reads and writes. That list is the usual argument for separating reads from writes, although the talk stops at the diagnosis.

## Testing the pieces and the whole

The testing section is the classic pyramid applied to services: unit tests, component tests, integration tests for the communication paths between components, contract tests at the boundary of an external system to check it meets what the consuming service expects, and end-to-end tests of the entire system. Tools named: Cucumber, JUnit and Mockito for mocking the responses of neighbouring services.

## Docker and Kubernetes, in brief

The deployment part is an introduction: Docker's build, ship and run, with images built on a laptop or in CI, pushed to a registry and run on cloud or on-prem; then Kubernetes as the orchestrator focused on scheduling, scaling and self-healing, with pods (one or more containers and volumes, a shared namespace, one IP per pod) and services (a stable network endpoint with a label selector and load balancing).

## Who should watch

Developers and architects in retail or e-commerce who are about to break up an order monolith and want a shared vocabulary for the first design meeting, and students looking for one example carried from domain model to Kubernetes. Teams already deep into service meshes and event sourcing will find little new here.

## Related Conf42 talks

- Jubin Thomas again on [scalable e-commerce backends with microservices](https://www.conf42.com/JavaScript_2024_Jubin_Thomas_30_scalablebackend_microservices_ecommerce) at Conf42 JavaScript 2024.
- Hareesh Iyer on [modernising monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices) at Conf42 Cloud Native 2024.
- Ilya Kaznacheev on [DDD and finite state machines](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) at Conf42 Golang 2021.

[Watch Jubin Thomas's talk](https://www.conf42.com/Kube_Native_2024_Jubin_Thomas_order_management_scalable_microservices)

[Watch the talk on YouTube](https://youtu.be/95QJjT1EEfE).

## Watch the talk

[Architecting Scalable Order Management Systems with Microservices](https://www.conf42.com/Kube_Native_2024_Jubin_Thomas_order_management_scalable_microservices) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
