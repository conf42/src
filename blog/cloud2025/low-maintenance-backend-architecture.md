# The best backend is the one nobody has to think about

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/low-maintenance-backend-architecture

In short: Rinku Mohan of bettercoach at Conf42 Cloud Native 2025 on low-maintenance backends built from events, stateless services, autoscaling and restraint.

The most resilient systems are the ones that run without anyone noticing. At Conf42 Cloud Native 2025, Rinku Mohan, senior software engineer at bettercoach, laid out how to build backends that scale without constant firefighting: modular where it pays, event-driven between services, stateless at the edges, autoscaled and observable, and no more complex than the business needs.

It is a principles talk, not a demo. The value is in the restraint it recommends as much as in the patterns.

## Modularity, but only where it pays

Rinku traces the path from simple monoliths that were easy to understand and hard to scale, to distributed cloud-native systems that scale and then demand constant care. Microservices let teams build, deploy and scale independently, but the goal is not microservices for their own sake. Design around the business domains. His line on it is worth pinning above a whiteboard: "If your application doesn't need microservices, don't force it."

The same restraint applies to serverless. Managed services take over scaling, patching and backups, and serverless removes servers from view, but cold starts and time limits are real constraints. A hybrid approach often works best.

## Events let services move at their own pace

The longest section is on event-driven architecture. Instead of calling each other and waiting, services publish events that consumers process independently, through brokers such as Apache Kafka, AWS EventBridge and RabbitMQ. Producers and consumers don't need to know each other exist.

His e-commerce example: one order-placed event triggers payment, inventory, shipping and customer notification, each listening and acting on its own. Under load, the model supports backpressure, with consumer lag monitoring and rate limiting keeping consumers from being overwhelmed. During a flash sale, you add consumers to spread the load.

## Stateless services scale by copying

Horizontal scaling is easy only when instances hold no session state. Rinku's pattern is stateless services for authentication, orders and inventory, with session data in an external cache or database, or carried in a JWT. Then any instance can serve any request.

Load balancers distribute traffic with round robin, least connections or weighted strategies (AWS Elastic Load Balancer, Nginx, Cloudflare), and drop failed instances from the pool. Autoscaling groups watch CPU, memory, network and request rates and add or remove instances, so a streaming service with evening peaks scales back down overnight.

## You can't fix what you can't see

Observability gets its own section: logs, metrics and traces through the ELK stack and AWS CloudWatch, distributed tracing with OpenTelemetry to find bottlenecks across services, and alerting through PagerDuty before anomalies become outages.

## The pitfalls that create maintenance

Rinku names three: overengineering, ignoring legacy systems (migrate gradually or wrap them with APIs), and missing documentation. He adds database choice: MongoDB and Cassandra for large distributed write-heavy data, PostgreSQL with JSON support as a structured-plus-flexible middle ground, and a warning against picking a database because it's trendy. Feature flags, API versioning and continuous refactoring keep the system adaptable.

His closing idea is invisible infrastructure: modular parts, automation that heals and deploys without hands, and simplicity as a deliberate choice. Every on-call engineer's dream, in other words.

## Who should watch

Engineers designing a new backend or untangling an old one, and tech leads who need a checklist that argues against complexity. Seasoned distributed systems people will recognise every pattern; the talk is a good one to share with a team.

## Related Conf42 talks

- James Eastham's [So You Want To Build An Event Driven System?](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) goes further on events and their trade-offs.
- Bogdan Sucaciu's [Demystifying Event-Driven Architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) covers the broker side.
- Rob Richardson's [Horizontal Autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) shows the scaling half in practice.

[Watch Rinku Mohan's talk](https://www.conf42.com/Cloud_Native_2025_Rinku_Mohan_backend_architecture_scalability)

[Watch the talk on YouTube](https://youtu.be/hrpmyOlzSHI).

## Watch the talk

[Low-Maintenance Backend Architectures for Scalable Applications](https://www.conf42.com/Cloud_Native_2025_Rinku_Mohan_backend_architecture_scalability) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
