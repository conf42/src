# Can your organization act before the graph turns red?

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/can-your-org-act-before-red

In short: Ruby Agarwal (Avaya) at Conf42 Chaos Engineering 2026 on testing the decision gap between early degradation signals and an authorized response.

Many expensive incidents begin with a component telling you clearly that it is struggling and an organization that cannot decide what to do about it. At Conf42 Chaos Engineering 2026, Ruby Agarwal of Avaya argued that chaos engineering should test that organizational ability too, and gave a design pattern, the "degradation decision contract", to start with.

## The gray zone is where recovery is cheapest

Ruby cited the Uptime Institute's 2024 outage analysis: four in five operators said their most recent serious outage could have been prevented with better management, processes or configuration, and 54 percent said it cost more than $100,000. Her point is that availability charts are binary while reality is not. Latency rises, retries multiply, queues grow, and "dashboards may still show green". In that gray zone you can still shed load, disable a non-critical feature or slow a rollout. Once the service is down, the same actions get more disruptive. "The earlier we act, the less evidence we have that an evidence will occur."

Her hypothetical timeline: at 11:42 a journey starts slowing; at 11:46 retries are more than double normal, and their success hides the extra load they create; at 11:51 autoscaling will respond but capacity arrives after the peak; at 11:57 customers feel it and no incident has been declared. "There's no negligent person in this story."

## Observe, interpret, authorize, execute

She splits the failure path into four steps. Most organizations invest heavily in the first, observe. Certainty falls and headcount rises as the signal moves toward action: the engineer knows the safe step but lacks the opportunity, the incident commander lacks clear authority over a release, the product owner knows the customer trade-off but isn't in the escalation path. The failure isn't separation of duties, it's the decision boundary not being specified in advance. A runbook says how to mitigate, not when you're allowed to.

## The degradation decision contract

- **Trigger:** the customer-journey trend and supporting signals that warrant a decision, not necessarily the number that pages someone.
- **Owner and backup:** named in advance.
- **Allowed mitigation:** bounded by scope, duration, blast radius and a stop condition, without a new committee meeting.
- **Proof:** what shows the action helped, and what goes in the decision record.

Compare "we should escalate" with "I have the authority to pause this rollout for 15 minutes under these conditions, and I am notifying the incident commander". The second has "a bounded action, an owner, and a clock."

## What to run, and what to measure

Three exercises: a tabletop with mixed signals (the first discovery is often that two teams answer differently), a controlled degradation in a safe environment with abort criteria, and a cross-functional trade-off between continuing a release and a customer commitment. Measure the timeline in pieces: time to recognize a trend, to make an explicit choice, to start the authorized mitigation, and to prove the journey improved. Her example is the October 2021 Meta outage, which waited on access, not diagnosis.

"A brilliant monitoring system cannot compensate for a 25-minute authorization gap."

## Who should watch

Incident commanders, SRE leads and engineering managers, more than people hunting tooling tips. This is a talk about people and process with no vendor in sight. It sits well beside [Madhu Chenna's talk on gating autonomous agents](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations), which asks the same who-decides question for machines.

[Watch Ruby's talk](https://www.conf42.com/Chaos_Engineering_2026_Ruby_Agarwal_resilient_organization_system), or see the [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026) event page.

[Watch the talk on YouTube](https://youtu.be/vZEjCVR98Gc).

## Watch the talk

[Your System Is Resilient. Is Your Organization?](https://www.conf42.com/Chaos_Engineering_2026_Ruby_Agarwal_resilient_organization_system) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
