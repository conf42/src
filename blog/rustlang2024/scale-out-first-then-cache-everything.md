# Scale out first, then cache everything

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/scale-out-first-then-cache-everything

In short: Reetha Vadakkekkara (Tata Consultancy Services) at Conf42 Rustlang 2024 on why horizontal scaling, caching and async work beat bigger servers

If you can only do one thing to make a service faster for users on the other side of the planet, stop buying a bigger machine and start adding more of them. That is the spine of Reetha Vadakkekkara's talk at Conf42 Rustlang 2024. Reetha, an Azure Solutions Architect at Tata Consultancy Services, walks through the standard toolbox for performance and scale and says plainly which tools she would reach for first.

It is an overview, not a close study of one system, and she says so herself: "an overview with our limited time for the key strategies and techniques". The talk is language-agnostic. If you came for Rust internals, you will not find them here. If you came for a checklist you can hold your own architecture up against, you will.

## Why does scale cost so much?

Reetha starts from the products everyone uses daily: e-commerce, mobility, social media, streaming, messaging. Her point is that none of them get to be idle for a minute. Three pressures follow. Users expect fast, smooth interactions. Anyone should get the same speed "from South America or North America or from India to America". And the more you chase both, the more CPU, memory and bandwidth you burn, so cost climbs unless you use resources efficiently.

She lists six levers to pull: code optimization, resource management, architectural design, profiling and monitoring, algorithm choice and database tuning (queries, schema, indexing). Her profiling advice is the one most teams skip: you reach for it after you hit a performance problem, to find the root cause, and then keep monitoring so you see where the system fails at any moment.

## Horizontal beats vertical

The sharpest opinion in the talk is about scaling direction. Vertical scaling, adding CPU and memory to a single system, she calls the traditional approach and says she would not recommend for geography-driven scale. Horizontal scaling spreads load over many nodes, so if one fails the others carry on. Reetha said at Conf42 Rustlang 2024: "horizontal scaling is recommended over vertical scaling."

She also describes the elastic version of this: instances spin up as users arrive and spin down as load drops, so you stop paying for idle machines. The same logic runs through her cloud section. Pay for what you use rather than for a whole data centre, and consider multi-cloud, with one example she gives being a retailer that built its own cloud platform and tied it to two public providers.

## Caching comes in four layers

Her caching tour is a useful vocabulary list:

- In-memory caching in RAM, for user sessions and application configuration.
- Database caching, with query and object caches, to take load off the database.
- CDN caching for images, CSS and JavaScript on servers spread across the world.
- Browser caching, so repeat visitors do not re-download static files.

She adds edge servers on top of a CDN as an emerging pattern and points at the architectures of WhatsApp, Facebook and Netflix as examples.

## Break the monolith so a payment failure is only a payment failure

Reetha's microservices example is refreshingly concrete. In an e-commerce site, login, product search, checkout and payment are separate services. If the payment gateway fails, shoppers can still search and fill a cart while someone fixes it. She pairs this with asynchronous processing, which offloads slow work to background processes so no request waits for another.

On load balancing and clustering, she gives figures from her slides: throughput up by 90 percent, response time by 85 percent, availability by 95 percent and scalability by 92 percent. She does not say what workload they come from, so treat them as her illustration, not a benchmark.

## What the abstract promised and the talk did not

The abstract mentions troubleshooting a running application, disaster recovery and cost optimization. The talk covers cost as a thread (pay-per-use, spin-down) but does not walk through a troubleshooting session or a disaster recovery design. Watch it as a map of the territory.

Her closing section looks ahead: quantum computing, serverless, AI-driven performance analysis, edge computing for IoT, and hardware-software co-design.

## Who should watch

Good for engineers new to scaling who want the vocabulary in one sitting, and for team leads who need a shared checklist before an architecture review. Skip it if you want measured numbers or Rust-specific tuning. [Watch Reetha Vadakkekkara's talk](https://www.conf42.com/Rustlang_2024_Reetha_Vadakkekkara_software_optimization_scaling_performance) on the Conf42 page.

## Related Conf42 talks

- [Boosting System Resilience with Exponential Backoff in Distributed Computing](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) by Suraj Modi (Uber), on keeping retries from becoming their own outage.
- [Rust in Edge Computing: Enhancing Performance and Security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) by Venukumar Chirlawar (Amazon), on the edge direction Reetha points to at the end.

[Watch the talk on YouTube](https://youtu.be/_-oBwD1gxzQ).

## Watch the talk

[Software Performance Optimization and Scaling](https://www.conf42.com/Rustlang_2024_Reetha_Vadakkekkara_software_optimization_scaling_performance) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
