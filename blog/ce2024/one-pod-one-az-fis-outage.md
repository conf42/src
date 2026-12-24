# One pod in one Availability Zone fails exactly how you would fear

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/one-pod-one-az-fis-outage

In short: Bent Krause and Oliver Steenbuck (AWS) at Conf42 Chaos Engineering 2024 on chaos at the cloud layer, with an FIS Availability Zone disruption on EKS

Does Kubernetes move your only pod to another Availability Zone when the zone goes dark? No, and Bent Krause, Associate Solutions Architect at AWS, shows it live. In their [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Bent_Krause_Oliver_Steenbuck_chaos_cloud), Bent and fellow AWS Solutions Architect Oliver Steenbuck argue that chaos engineering belongs at the cloud infrastructure layer too, explain how AWS Fault Injection Simulator (FIS) works, and run an AZ disruption against a single-pod app on Amazon EKS, before and after a fix.

## Why move chaos from the JVM to the cloud?

Oliver opens with Werner Vogels, Amazon's CTO: failures are a given, and everything will eventually fail over time. He does not knock application-level chaos. In Java, fault injection runs inside the JVM, as an agent next to it, or in the service mesh, and it is a fine way to test your code.

The cloud layer adds things the JVM cannot see: a more holistic monitoring view, cloud-specific limits and scaling failure points, cross-account interactions, and disaster recovery validation, such as checking that a switch to another region happens inside the time you promised.

The unit of resilience is the Availability Zone. Zones in a region have independent network providers and power, and are placed with geography in mind, so a river through the city does not flood every zone at once. Spread a web tier and a primary/standby database across zones, and losing one zone means the load balancer routes around it and the standby takes over.

## How does FIS keep the blast radius in check?

FIS is AWS's managed chaos service. Start in the console, then move to the CLI and JSON or YAML templates you can version and code-review. Experiments can run in sequence (gradual degradation, such as rising latency) or in parallel (several issues at once, which is how most real outages happen). Oliver is blunt about what that means: "It's not faking something with metric manipulation, but it's actually impacting how things work at the control plane level," Oliver Steenbuck said at Conf42 Chaos Engineering 2024. Instances really terminate and APIs really throttle.

So the safeguards matter: stop conditions tied to CloudWatch alarms, rollback, and IAM controls over which fault types and resources an experiment may touch, including tag-based rules such as only EC2 instances tagged for the test environment. Results flow into CloudWatch or your own monitoring, and EventBridge can stop an experiment or start the next one.

Bent adds two scenarios that had just launched at re:Invent: cross-region connectivity disruption, for active-active or active-passive setups where replication (a DynamoDB table, say) suddenly stops, and AZ power interruption, where instances and containers just stop.

## The demo: ping, pong, nothing

The app is a tiny API that answers every request with pong, one pod on one node pinned to us-east-1a with a node selector, exposed through the AWS Load Balancer Controller. "I personally am not the most Kubernetes experienced guy," Bent said, so he wants to know whether Kubernetes will rescue a single pod.

Locust drives about 240 requests per second at a steady 120 ms response time. The FIS template has one action, disrupt connectivity, which blocks packets in and out of the targeted subnets for two minutes, with a filter limiting the target to subnets in us-east-1a. Start it and successful requests drop to zero. They do not even fail cleanly: connections just hang with no error code until the experiment ends.

The fix is two replicas and an affinity rule that spreads them across nodes in different zones. Same load, same experiment: this time there is only a very short gap, because the load balancer health check runs every 5 seconds and needs one more check to drop the dead target.

## Best practices to take home

Start with small templates, one action each, so you learn what each does. Test in an environment shaped like production (Docker Compose in staging tells you little about an EKS cluster in production). Shrink the blast radius with least-privilege IAM and use stop conditions as the emergency brake, especially in production.

## Who should watch

Engineers running workloads on AWS who have done chaos at the application layer and want a clear picture of what infrastructure-level faults look like. The demo is short, honest and reproducible.

## Related Conf42 talks

- Kiranpreet Chawla on [a first FIS experiment and Well-Architected](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps), from the same event.
- Narender Gakka on [building confidence on AWS](https://www.conf42.com/Chaos_Engineering_2023_Narender_Gakka_building_confidence_aws) at Conf42 Chaos Engineering 2023.
- Ryan Guest on [cloud architecture and embracing failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover) at Conf42 Chaos Engineering 2021.

[Watch the talk on YouTube](https://youtu.be/cGftcKbG6lc).

## Watch the talk

[Chaos in the cloud](https://www.conf42.com/Chaos_Engineering_2024_Bent_Krause_Oliver_Steenbuck_chaos_cloud) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
