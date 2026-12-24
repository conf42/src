# Chaos engineering for microservices: what to break first

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/chaos-engineering-for-microservices-primer

In short: Muhammad Ahmad Saeed at Conf42 Chaos Engineering 2025 on the failure types microservices face, the experiment loop, and tools from Chaos Monkey to Toxiproxy.

Every microservice has dependencies, and every dependency is a failure you haven't met yet. At Conf42 Chaos Engineering 2025, software engineer [Muhammad Ahmad Saeed](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Ahmad_Saeed_chaos_microservices_engineering) gave a well-organised introduction to chaos engineering for microservices: which failures to simulate, the five-step experiment loop, the main tools, and how to start without taking down something important.

If you are new to chaos engineering, or need a talk to send to the team before your first game day, this is a good first one.

## Map the dependencies first

Saeed opens with a plain diagram: one service talks to its database and to a second service through a queue; that second service calls a third over direct HTTP. Every arrow is a dependency, and every dependency can fail. His three goals follow from that picture: uncover weaknesses such as single points of failure, keep performance within a defined range as conditions change, and handle the unexpected gracefully so one failure doesn't take the whole service down.

Microservices make this harder in four ways he spells out: many moving parts (APIs, databases, queues, third parties), network dependencies prone to latency, packet loss and outages, dynamic scaling in Kubernetes that makes failure modes harder to predict, and frequent deployments by different teams on different schedules.

## Seven failures worth simulating

His catalogue is a practical starting checklist:

1. **Service failure.** He singles out the authentication service, which tends to take everything else down with it when it goes.
2. **Network issues.** Latency, packet loss, partitions.
3. **Dependency failures.** Databases, message brokers, third-party APIs.
4. **Load and scalability.** Does the hot service autoscale, and what happens to its callers meanwhile?
5. **Data consistency.** Corruption or replication delay during a failure.
6. **Configuration changes.** Does a bad config propagate and topple things?
7. **Cascading failures.** One fault triggering a chain reaction.

## The loop

The method is the classic one, clearly put. Define a steady state with metrics (errors won't be zero; know your baseline). Form a hypothesis about what should happen. Introduce controlled chaos. Observe, measure and make sure the system recovers. Then automate the experiments into CI/CD, so resilience is tested continuously and not once a year.

## The toolbox

He covers four tools in a sentence or two each: Netflix's **Chaos Monkey**, which randomly terminates production instances; **Chaos Mesh**, open source and built for Kubernetes, with a web UI and diverse fault injection; **Gremlin**, a commercial platform with a wide range of attacks across Kubernetes, cloud providers and more; and **Toxiproxy**, an open-source TCP proxy focused on network conditions. For case studies he mentions Slack's regular chaos experiments and incident drills, and Microsoft's managed Azure Chaos Studio.

## Start small, keep an exit

The best-practices section is where beginners should pay attention. Start with non-critical services. Run experiments in a controlled way, with feature flags and a tested rollback to a stable state, because your hypothesis about one harmless dependency might be wrong. Monitor everything (Prometheus, Grafana, the ELK stack). Automate so it's routine. And make sure self-healing exists before you lean on it. Breaking things is the easy half; putting them back is the part that needs a plan.

## Who should watch

Developers and SREs at the start of their chaos engineering journey, and team leads drafting a first experiment backlog. Practitioners who already run game days will know the material; the failure checklist is still a handy review.

## Related Conf42 talks

- [Chaos Engineering for Developers: Breaking Systems for Resilience](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems) by Dhiraj Kumar Jain at Conf42 Chaos Engineering 2024.
- [Graceful Degradation: Keeping The Lights On When Everything Goes Wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong) by Tanveer Gill at Conf42 Chaos Engineering 2023, on what the system should do once you've found the weak spot.
- [Architecting Resilient Cloud Native Applications: A Practical Guide to Deployment and Runtime Patterns](https://www.conf42.com/Cloud_Native_2024_Ricardo_Castro_architecting_resilient_cloud) by Ricardo Castro at Conf42 Cloud Native 2024.

[Watch Muhammad Ahmad Saeed's talk](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Ahmad_Saeed_chaos_microservices_engineering) or the [YouTube recording](https://youtu.be/1ZX9LYptI_0).

## Watch the talk

[Chaos Engineering for Resilient Microservices](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Ahmad_Saeed_chaos_microservices_engineering) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
