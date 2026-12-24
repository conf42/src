# Four ways to ship safely, four ways to fail gracefully

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/eight-patterns-resilient-cloud-native

In short: Ricardo Castro (FanDuel / Blip) at Conf42 Cloud Native 2024 on the deployment and runtime patterns that keep cloud native apps up

Microservices, external APIs and managed infrastructure buy you speed and scale, and they also give you many more places to break. Ricardo Castro, Principal Engineer and SRE at FanDuel / Blip, used his Conf42 Cloud Native 2024 talk to lay out the two toolkits for that fragility: four deployment patterns for changing a live system safely, and four runtime patterns for surviving its dependencies. His premise: resilience has to be a foundational principle, not a feature added later.

It is a compact, well-organised reference talk: each pattern gets a definition, an analogy and a diagram. Good for onboarding, or for settling an argument about what a dark launch actually is.

## How do you deploy without taking the app offline?

**Blue-green.** Two identical production environments. Blue serves users; green gets the new version and is tested. Flip the load balancer to green; if anything goes wrong, flip back. The rollback is instant, which makes this the safety net for big updates.

**Rolling updates.** Replace instances gradually, one at a time or a percentage at a time, watching errors as you go, and pause or reverse if something looks off. "This is like changing the tires of a moving car one at a time," Ricardo Castro said at Conf42 Cloud Native 2024. Kubernetes does this for you, which is why it fits containerised environments so well.

**Canary deployments.** Named after the birds miners took underground. Shift a small slice of users to v2, watch the key metrics, widen the slice step by step until 100% are on it, and switch back if the numbers turn.

**Dark launches.** Ship the code fully hidden, test it live, collect real performance data and feedback from selected groups, then turn on the switch for everyone. Gate it with feature flags per user, or with a special header only certain users send.

The four differ mainly in what gets exposed: blue-green swaps everything at once with an instant escape route, rolling and canary limit the blast radius by instances or by users, and dark launches separate deploying from releasing.

## What keeps a live system standing when its dependencies wobble?

**Timeouts and retries.** Without a timeout, service A waits as long as service B takes, five seconds in his example. If five seconds is unacceptable, set three and treat anything slower as a failure. Retries give the call a second, third or fourth chance, with growing intervals so you don't flatten a service that's already struggling. Together they stop one slow dependency from stalling everything upstream.

**Rate limiting.** A traffic cop, or the queue outside a popular club. It caps incoming requests so a spike can't overwhelm a service, keeps one noisy client from hogging resources, and blunts deliberate floods. Over the limit, the client gets a too-many-requests response instead of everyone else's capacity.

**Bulkheads.** From ship design: compartments, so one flooded section doesn't sink the vessel. Limit concurrent connections to a backend, give components fixed memory, or split a service into instances so an overwhelmed replica only hurts its own clients. The same idea scales up to whole features: one broken feature shouldn't stop the others.

**Circuit breakers.** Like the ones in your fuse box. When calls to a service keep failing, the breaker opens and rejects calls immediately, so pointless retries stop clogging the network and the failing service gets room to recover. After a set period it lets a few requests through; if they succeed, it closes again.

His last diagram makes the point worth remembering: these combine. A circuit breaker wraps calls that also carry timeouts and retries, and each layer decides whether a request is OK or not.

## Who should watch?

Developers moving into their first distributed system, and teams picking a rollout strategy who want the options side by side. Experienced SREs won't find new patterns here; they will find a clean explainer to send to the next person who asks why retries need backoff.

## Related Conf42 talks

- Ricardo Castro on [baking in reliability](https://www.conf42.com/DevOps_2023_Ricardo_Castro_baking_in_reliability) at Conf42 DevOps 2023.
- Ricardo Castro on [CI/CD build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation).
- Ricardo Castro on [event-based SLOs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ricardo_Castro_slos_eventbased_navigating) at Conf42 SRE 2024.

[Watch Ricardo Castro's talk](https://www.conf42.com/Cloud_Native_2024_Ricardo_Castro_architecting_resilient_cloud)

[Watch the talk on YouTube](https://youtu.be/h4DDl0hmq3o).

## Watch the talk

[Architecting Resilient Cloud Native Applications: A Practical Guide to Deployment and Runtime Patterns](https://www.conf42.com/Cloud_Native_2024_Ricardo_Castro_architecting_resilient_cloud) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
