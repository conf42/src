# Four API habits that keep data-heavy systems from paying twice

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/four-api-habits-for-data-heavy-systems

In short: Santosh Nikhil Kumar (ByteDance) at Conf42 Python 2024 on REST vs Thrift, async callbacks over queues, gateway rate limits and idempotency keys.

Double-click the pay button and the only acceptable outcome is one charge. At Conf42 Python 2024, Santosh Nikhil Kumar, Senior Software Engineer at ByteDance, laid out four API design decisions that data-intensive systems (Netflix, Amazon, TikTok, Instagram, Google Maps) depend on: REST for HTTP and Thrift for RPC, asynchronous calls with callbacks, rate limiting, and idempotency.

It's a fundamentals talk built around one simple architecture diagram and a payment example that keeps coming back, so it suits engineers who are moving from building endpoints to designing systems. One note for this audience: the code samples are Java and Spring Boot, though the patterns are language-neutral.

His framing of an API is the client's view of an abstraction. Santosh Nikhil Kumar said at Conf42 Python 2024: "API is like a steering in a car where the driver doesn't need to know how the engine works."

## Why REST at the edge and Thrift inside?

In his reference diagram, users reach the system through a load balancer, a gateway fans out to microservices, and some calls leave for external partners such as Visa, Stripe or PayPal. The calls from the outside world are HTTP; the calls between services inside the backend are RPC.

REST earns the edge for three reasons. It is stateless, so every request carries everything the server needs and no strings tie request one to request two, which keeps scaling simple. It is resource-oriented, so a path like users, then a user id, then posts maps cleanly to what the backend retrieves. And it is where the non-core concerns live: authentication, authorisation, rate limiting, caching, logging, monitoring. Keeping those at the HTTP layer leaves the RPC calls to do pure business logic.

Inside, Apache Thrift (originally from Facebook) wins on three things. Code generation: describe the request, response and service once in a Thrift file, then generate client and server code for Java, Python or Go, which removes most of the hand-written compatibility glue between services in different languages. A binary protocol that is cheaper to serialise and send than JSON or XML. And generated servers that handle concurrent requests and support asynchronous communication.

## Don't make the user wait for Visa

A synchronous payment chain, from service one to service two to service three to the card network, is a poor experience and does not scale. His alternative: service one drops the pay request onto a distributed queue (Kafka or RocketMQ) and immediately tells the user it's processing. Consumers move the work along through a second queue to the external call, and the request carries a callback URL. When the partner finishes, it POSTs to that URL.

The resilient part is the third queue. The callback lands in a queue rather than straight in the handler. If saving state or the follow-up RPC fails, the consumer doesn't acknowledge the message, so it stays queued and gets retried until the handler completes.

## Callbacks and webhooks are cousins, not twins

A callback starts with a request: the caller hands the callee a URL to answer on. A webhook starts with an event on the sender's side. His example is GitHub notifying Slack about a pull request being opened, merged or commented on, by calling a URL Slack registered. Webhooks are always asynchronous; callbacks can sometimes be synchronous.

## Rate limits belong at the gateway, mostly

Rate limiting caps requests per client per time window, which prevents abuse, keeps access fair for everyone sharing the endpoint and protects stability. Over the limit, the client gets a 429. His Spring Boot example is a single annotation allowing five calls per 60 seconds. Where the logic lives is a trade-off, but he has a default: "I personally always designed where the systems do the rate limiting at the gateway layer."

## Idempotency keys make retries boring

Back to the double-tap. "Do you want your money to be deducted twice or what?" he asked. Each request carries an idempotency key, a UUID tied to the client, which can be assigned by the gateway or a dedicated service rather than the client. The backend looks the key up in a key-value store (a map, Redis, whatever fits). Found: return the stored response without doing the work again. Not found: process, then record the key.

He closes by listing what he left for another session: pagination, filtering, security and error contracts for systems where lots of requests also mean lots of errors.

## Related Conf42 talks

- Aditya Mattos on [gRPC in Python for fast, scalable APIs](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis).
- Navendu Pottekkat on [SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design).
- Marvin Collins Hosea on [building secure and scalable webhooks](https://www.conf42.com/Golang_2023_Marvin_Collins_Hosea_building_secure_scalable_webhooks).

[Watch Santosh Nikhil Kumar's talk](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems)

[Watch the talk on YouTube](https://youtu.be/fTZ13_rOhmU).

## Watch the talk

[Advanced API Design for Scalable and Fault-Tolerant Data-Intensive Distributed Systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
