# Spend 10% more up front and skip 90% of the incidents

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/move-fast-without-breaking-things-shopify

In short: Sinan Kucukkoseler (Shopify) at Conf42 DevOps 2023 on shipping fast without breaking things via priorities, walking skeletons and safe integrations

Sinan Kucukkoseler once watched an experiment tell his team that users did not want a feature. They later found out the users would have liked the idea fine; the feature was just slow, so they dropped off. At Conf42 DevOps 2023, the Senior Software Engineer at Shopify uses lessons like that to argue for moving fast without breaking things, built on one rule of thumb: more often than not, spending 10% extra time and effort prevents 90% of the issues you would face later.

He has the background for it: ten years in tech, ThoughtWorks across Turkey, Germany, India and Spain, then New Relic, whose telemetry pipeline he describes as running perhaps the biggest Kafka cluster in the world, and now the Shop app team at Shopify, which processes more than 20 million order-tracking status updates.

## Why not just move fast and break things?

Facebook's old motto made sense for a company inventing new user habits, and Facebook itself later moved to "move fast with stable infra". Kucukkoseler gives three reasons stability matters even when speed is the goal. Users now expect a quality threshold. Experiments are only valid if the experimental feature meets your current quality bar, as his slow-feature story shows. And morale: a team that ships things that break often spends its time fixing them, and that wears people down over months.

## Plan around priorities, not heroics

His team motto is that a team "should be doing the most important thing at any given time." On a Wednesday morning, someone will have to pick between a security fix and a performance optimisation. Rather than relying on each engineer to guess right, set the priorities between time, performance, scope, quality and security up front and broadcast them. A 20-minute conversation is enough; trade-off slider workshops are optional.

For design he borrows evolutionary architecture from ThoughtWorks: accept that architecture is a living thing, and change it consciously with a fitness function that encodes those priorities (high throughput over low latency, say, or data security over usability). Start with low complexity, because a system that hides its behaviour, like a chessboard mid-game to a novice, is hard to grow.

## Tough parts first, on a walking skeleton

When splitting work, prioritise the parts with high value and high complexity: the ones that connect the pipes, the risky ones, the ones holding unknowns. Do not build the car's parts separately and bolt them together in the final week. "I think you should really consider having a walking skeleton from week one," Kucukkoseler said at Conf42 DevOps 2023.

## Treat integrations as where incidents live

Integrations are where most incidents happen, so he splits their protection by direction:

- **Downstream**: timeouts, retries, back-off policies, circuit breaking. Do not wait 30 seconds on a failing service; time out and use the resource for something else.
- **Upstream**: bulkheads, load shedding, rate limiting, so a flood in one place cannot eat every resource.

The key point is timing. Build these while you build the integration, not in the week before release, so you can test and tune them.

## Decide at 2pm what you would do at 2am

Map the failure scenarios before they happen: a sudden spike in ingress load, the database as a bottleneck, a throttled downstream API, an unavailable cache cluster, a cloud provider incident. Decide the response as a team and write a runbook, instead of leaving it to whoever gets woken at 2am on a Saturday. His supporting patterns: auto-scaling with warm-up before known peaks, immutability so parts of the flow can be retried when (not if) something fails, compartmentalising work so you can deprioritise or scale it separately (50 million notifications without scaling the whole app), and runtime configuration for kill switches and thresholds without a deploy.

## Observability on day one

Add metrics while you build, not when productising. Start with the question of how you would know the thing works: an API success rate, a p95 response time, requests per second. Emit data generously, alert from day one so you can tune the alerts, make performance tests a gate if performance matters, and run game days.

## Who should watch

Tech leads planning a new service inside an existing large system. Much of it is familiar material, but the ordering and the emphasis on building safeguards early make a good checklist.

## Related Conf42 talks

- Shirisha Vivekanand on [building resilience through chaos engineering](https://www.conf42.com/Chaos_Engineering_2023_Shirisha_Vivekanand_building_resilience) at Conf42 Chaos Engineering 2023.
- Uma Mukkara on [continuous resilience](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) at Conf42 Chaos Engineering 2023.
- Lian Li on why [Kubernetes won't save you](https://www.conf42.com/Cloud_Native_2021_Lian_Li_kubernetes_wont_save_you) at Conf42 Cloud Native 2021.

[Watch Sinan Kucukkoseler's talk](https://www.conf42.com/DevOps_2023_Sinan_Kucukkoseler_move_fast_without_breaking_things)

[Watch the talk on YouTube](https://youtu.be/7vR1PkEUtfg).

## Watch the talk

[How to move fast without breaking things!](https://www.conf42.com/DevOps_2023_Sinan_Kucukkoseler_move_fast_without_breaking_things) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
