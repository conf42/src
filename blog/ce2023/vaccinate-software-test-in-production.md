# The case for testing in production, made to a sceptical boss

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ce2023/vaccinate-software-test-in-production

In short: Vipin Jain (Metacube Software) at Conf42 Chaos Engineering 2023 on chaos testing in production as a vaccine for distributed systems

Ask most managers whether testers may run experiments on production and the answer arrives before the question ends. Vipin Jain, QA Head and Product Delivery Manager at Metacube Software, spends his Conf42 Chaos Engineering 2023 talk building the argument for yes: chaos testing as a vaccine, a small, deliberate dose of harm that leaves the system more resistant to the real thing. It is an introductory talk, aimed squarely at testers and the people who sign off on their test plans.

## Why the vaccine metaphor?

He wrote the original paper during the pandemic, when everyone was talking about immunity, and the metaphor holds up well. In his words at Conf42 Chaos Engineering 2023: "like a vaccine, we inject harm into the system to build the system's immunity." The harm is concrete: added latency, a CPU failure, a network black hole, injected to find weaknesses before they become unplanned downtime.

The history is the familiar one, told briskly. Netflix built Chaos Monkey in 2010 after moving to AWS, randomly terminating instances to make sure the service survived it. The Simian Army followed in 2011 with Janitor Monkey, Conformity Monkey, Chaos Kong (drop a whole AWS region), Latency Monkey and friends. By 2020, he notes, chaos engineering had made it into the AWS Well-Architected Framework.

## Five principles, with the traps called out

Jain walks through the principles of chaos engineering one at a time, and the useful part is where he says how teams get them wrong:

- **Build a hypothesis around steady-state behaviour.** His template is a fill-in-the-blank sentence: under these circumstances, the security team is notified. The team agrees on what goes in the blank before anyone injects anything.
- **Vary real-world events.** Two failure modes here: variables picked because they are easy to inject rather than because they teach the most, and engineers picking variables from their own experience instead of the user's.
- **Run experiments in production.** Staging and production differ in ways nobody predicts, so confidence built in staging is confidence in staging. He is honest that regulation or technical barriers sometimes rule this out, and adds a firm limit: "If we know that an experiment is going to generate an undesirable effect on the production system or the outcomes, then we should not run that experiment."
- **Automate and run continuously.** Dependencies change underneath you, noisy neighbours saturate the network, downstream responses grow extra fields, and the engineers who knew the system leave. Only continuous experiments notice.
- **Minimise the blast radius.** Control groups, shadow traffic, excluding high-value requests such as transactions over a hundred dollars, and the sampling and sticky sessions Netflix's chaos team used.

## The known-unknowns matrix, applied to a database

The section he calls his favourite maps a real scenario onto a two-by-two of things you are aware of and things you understand. Region A runs a primary database with two replicas on semi-synchronous replication; Region B holds a pseudo-primary and two pseudo-replicas.

- Known known: when one replica dies, it is removed, a new one is cloned from the primary and added back.
- Known unknown: the clone happens and the logs confirm it, but nobody knows the average time from failure to a replica back in the cluster. Minutes? A day?
- Unknown known: two replicas dying at once has never been tried, so the time to clone both is a guess, though the pseudo-region is known to be recording every transaction.
- Unknown unknown: lose the whole Region A cluster and nobody knows whether Region B fails over cleanly, because nobody has ever dared to try.

That last box is the argument for chaos testing in one line.

## Selling it to the business

He closes with the benefits split by audience (fewer outages for customers, less lost revenue and fewer ruined weekends for the business, fewer incidents and a lighter on-call load for engineers) and the eight fallacies of distributed computing as a source of experiment ideas: the network is reliable, latency is zero, bandwidth is infinite, and the rest. Packet loss and latency attacks test exactly the applications that wait forever for a packet or retry too aggressively once the network comes back.

## Who should watch

QA engineers and test leads who need the vocabulary to pitch chaos testing to management, and anyone new to the field. Practitioners who already run game days will find the principles familiar; the database matrix is the bit worth borrowing.

## Related Conf42 talks

- Sakshyam Shah on [steady states and developing hypotheses](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses).
- Henrik Rexed on [Kubernetes chaos engineering in production](https://www.conf42.com/Site_Reliability_Engineering_2022_Henrik_Rexed_kubernetes_chaos_engineering_production).
- Quintin Balsdon on [production support experiences](https://www.conf42.com/Chaos_Engineering_2021_Quintin_Balsdon_production_support_experiences).

[Watch Vipin Jain's talk](https://www.conf42.com/Chaos_Engineering_2023_Vipin_Jain_vaccinate_your_software_immunity)

[Watch the talk on YouTube](https://youtu.be/QtpeVicQy1Y).

## Watch the talk

[Vaccinate your Software, Build its Immunity](https://www.conf42.com/Chaos_Engineering_2023_Vipin_Jain_vaccinate_your_software_immunity) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
