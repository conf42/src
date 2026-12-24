# Stop bolting reliability onto every API endpoint

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/api-reliability-belongs-in-the-gateway

In short: Navendu Pottekkat (API7.ai) at Conf42 Site Reliability Engineering 2022 on moving API auth, rate limits, canaries and circuit breakers into an API gateway

If every microservice carries its own copy of auth, rate limiting and monitoring, written in whichever language that team picked, reliability work scales with the number of services. Navendu Pottekkat, Developer Advocate at API7.ai and a contributor to Apache APISIX, argued at Conf42 Site Reliability Engineering 2022 that this is the core reliability problem of traditional API architectures, and that the fix is to move those concerns into an API gateway and manage them in one place.

He keeps it vendor-neutral on purpose: APISIX gets a mention at the start and the end, but the practices apply to any open-source gateway or a cloud provider's.

## Isn't reliability just uptime?

His first move is to widen the definition. A 99.9% uptime SLA is a myopic view; for an API, reliability also means consistency (clients get reproducible results), availability, low latency, security and status (both the team and API consumers can see whether it is up and whether redirects are in place).

"A service with a high latency is almost equal to service that is not working," Pottekkat said at Conf42 Site Reliability Engineering 2022. For the client app waiting on your response, slow and down look the same.

## What goes wrong without a gateway?

Every improvement has to be added to each service separately. The endpoints may use different languages and libraries, so nothing is plug and play, and the reliability tooling has to scale with the API. Monitoring means instrumenting every service, security and authentication mean configuring each one, and releases become stressful because you are aiming for zero downtime with no request dropped mid-transition. The gateway turns that into one common entry point that routes to back-end services by configuration.

## The practices, one at a time

**Authentication.** The gateway authenticates every request, from basic schemes such as a JWT or a cookie in a header to external identity providers such as Active Directory, then passes what it learned to the services behind it. Authenticated requests also make monitoring finer-grained.

**Rate limiting.** He files it under security and reliability both: it stops intentional and accidental misuse, denial of service included, and protects the back end from sudden traffic spikes. Excess requests are either rejected with an error status or, if clients can tolerate the latency, delayed until the services can take them.

**Monitoring and observability.** Instrument the gateway and you see all traffic: metrics for reliability and scaling decisions, plus logs and traces that follow one request from the gateway through the services and back. The point he stresses is avoiding silent failures.

**Canary releases.** All traffic goes to the version 1 upstream; when version 2 is ready, the gateway sends it a small share, increasing it as results stay good, possibly automatically. If something breaks, version 1 is still on standby and rollback is a configuration change.

**Circuit breaking.** With several upstreams behind the gateway acting as a load balancer, one that is down or slow must be cut off. Otherwise requests pile up on it, retries exhaust resources, and the failure spreads to the healthy upstreams like dominoes. The gateway routes around the failed upstream, periodically checks it, and sends traffic back when it recovers.

**Changing paths.** Renaming an endpoint normally means chasing every client to update code. Instead, configure the gateway to redirect the old path to the new one, return a redirect status, and add a deprecation message. Old clients keep working while they migrate.

## Who should watch

Teams with a growing number of services that still handle auth and rate limiting in application code, and SREs making the case for a gateway. If you already run Kong, APISIX or a cloud gateway with these features on, the talk is a checklist rather than news.

## Related Conf42 talks

- Bobur Umurzokov on [API gateway plugins](https://www.conf42.com/Observability_2023_Bobur_Umurzokov_api_gateway_plugins) at Conf42 Observability 2023.
- Wei Jin on [the Apache APISIX ingress controller](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.
- Bryan Barkley and Vivek Deshpande on [Hodor, LinkedIn's overload protection](https://www.conf42.com/Site_Reliability_Engineering_2022_Bryan_Barkley_Vivek_Deshpande_hodor_overload_linkedin), also at Conf42 SRE 2022.

[Watch Navendu Pottekkat's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design)

[Watch the talk on YouTube](https://youtu.be/YwR7a7cCLAU).

## Watch the talk

[SRE Best Practices for API Design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
