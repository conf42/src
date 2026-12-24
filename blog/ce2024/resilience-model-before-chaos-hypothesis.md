# Your chaos hypothesis should come out of a resilience model

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/resilience-model-before-chaos-hypothesis

In short: Gunnar Grosch (AWS) at Conf42 Chaos Engineering 2024 on building a resilience model first, so every chaos experiment tests a hypothesis worth testing

Most chaos engineering talks are about the fun part: picking a tool, injecting a fault, watching the graphs. Gunnar Grosch, Principal Developer Advocate at AWS, spent his [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) on the step before that: building a resilience model, so the hypothesis you test is one that actually matters. His takeaway is simple. Time spent anticipating failure before the experiment makes the experiment worth far more.

## Why bother modelling before you break things?

Gunnar starts with an AWS story. In 2012, an operator ran a routine maintenance procedure on the Elastic Load Balancing control plane exactly as instructed, and it deleted configuration data. Calls to modify existing load balancers started failing, and the team found it had no recovery procedure for that data. They had to invent one on the spot. A resilience model would have shown the missing recovery control long before the incident, and that gap would have turned into a hypothesis to test.

AWS has run the practice with customers in North America, Latin America, Europe and Asia. "These customers, they've shared that they have probably avoided over 65 incidents if they had created a resilience model prior to go live," Gunnar Grosch said at Conf42 Chaos Engineering 2024. He adds a softer benefit: the model gives a team a shared picture of how its system works.

## The system is bigger than the architecture diagram

The first step is to define the system honestly. The usual diagram of a container-based e-commerce app shows the tech stack and leaves out half of what keeps it running: the version control for the infrastructure as code, the monitoring platform, the automated controls (autoscaling groups, circuit breakers, RDS failover logic) and the human operators with their dashboards and restart buttons. Both the automation and the people can change the stack, so both can cause or prevent downtime, and both belong in the model.

To keep the scope sane, you then cut the system into user journeys or system functions (authentication, ordering, delivery) and pick one critical path. Modelling everything at once, he warns, turns into an infinite engagement.

## Five ways a function can fail

For each function, Gunnar uses a five-part template: no function, over function, under function, intermittent function and unintentional function. For a user login, that reads: login fails, users get admin rights, users get read-only access, only some users can log in, the wrong user gets logged in. Each failure mode then gets a business cost (lost sales, customer trust, even fines), so the team can weigh the cost of a control against what it protects.

The phrasing matters. "Failure modes, they should be written from the perspective of the business or the business process the system supports, and it shouldn't call out the cause of the actual failure mode," he said. Causes come next, as failure scenarios, and one failure mode usually has several.

## Four kinds of controls, and the hypothesis writes itself

Every scenario is mapped to four control types: detective (alarms on error responses, a drop in orders per second), preventive (circuit breakers, redundancy), corrective or recovery (the procedure that clears the impairment) and testing (anything that checks whether you are exposed). Gaps are findings in their own right.

From there the hypothesis is an if-then sentence built from a scenario and its controls. His worked example is an online storefront on Amazon EKS with DynamoDB, Aurora MySQL, ElastiCache for Redis and RabbitMQ, and the failure mode is order submission failing. Three scenarios come out of it:

- The TLS certificate on the Application Load Balancer expires. Alarms exist and certificates rotate annually, but nothing tests it. Hypothesis: operators are notified and troubleshooting starts.
- The storefront cannot find user sessions in the cache. No detection and no prevention, but users are redirected to log in with the basket kept, and an automated test covers it.
- Under high load the cache evicts recent sessions. An alarm fires on non-zero evictions and the cache was sized through load testing, but there is no test. Hypothesis: operators are notified and the cache is right-sized.

Each one is specific, testable and tied to a real business loss, which is a long way from killing a random pod to see what happens.

## Who should watch

Teams that already run chaos experiments and suspect they are testing whatever was easiest to break. It is a method talk, not a tool demo: no fault injection on screen, just a repeatable way to decide what to inject. Bring a whiteboard.

## Related Conf42 talks

- Sakshyam Shah on [steady states and developing hypotheses](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses) at Conf42 Chaos Engineering 2022.
- Kiranpreet Chawla on [well-architected apps and AWS FIS](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps), from the same event.
- Chirag Gajiwala on [resilience models and security](https://www.conf42.com/Chaos_Engineering_2025_Chirag_Gajiwala_resilience_models_security) at Conf42 Chaos Engineering 2025.

[Watch the talk on YouTube](https://youtu.be/Ed6g6yFUE5E).

## Watch the talk

[Enhancing Hypothesis Development Through Resilience Modeling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
