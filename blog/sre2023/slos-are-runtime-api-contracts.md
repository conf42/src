# An SLO is an API contract for how a service behaves at runtime

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/slos-are-runtime-api-contracts

In short: Prathamesh Sonpatki (last9.io) at Conf42 Site Reliability Engineering 2023 on SLOs as runtime promises that keep business, engineering and ops in balance

Your API docs promise that POST /users returns 201 on success and 400 on bad input. They say nothing about whether it answers in one second or five during peak hours, or whether a tenth of requests may fail on weekends. At Conf42 Site Reliability Engineering 2023, Prathamesh Sonpatki, Developer Evangelist at last9.io, argued that service level objectives are exactly that missing half of the contract: a written agreement about how an endpoint behaves at runtime.

It is a short, non-technical talk, with no dashboards or PromQL, and it makes a tidy case for why SLOs are an organisational tool before they are a monitoring feature.

## Why does everyone's wish list collide?

Sonpatki opens with four wish lists. The developer wants bug-free code and the latest tools. The DevOps engineer wants infrastructure that scales without the cloud bill exploding. The team lead wants deadlines met, tech debt contained and a motivated team. The product leader wants velocity, adoption and external commitments kept. Each list ends with the same word: but.

To explain why, he brings in Jens Rasmussen's model of how accidents happen. A system operates inside three boundaries: economic failure (spend too much and the company shuts down), unacceptable workload (push people 24x7 and they leave), and acceptable performance or safety. Push hard on one axis and the operating point drifts towards another boundary, until something breaks. In software terms: business pushing features until tech debt causes failures, or engineering chasing perfection until delivery stalls.

## How do negotiations become contracts?

Teams handle boundaries by negotiating, and the examples will sound familiar: we can ship with a few bugs; we can deploy but the AWS bill goes up for two or three weeks; we can roll out to the new customer if the team works the weekend, again. A negotiation that both sides accept becomes a contract.

In code, the closest thing to a contract is an API interface. Sonpatki's point is that the status codes are only the static part. The runtime part looks like this, from his example for POST /users:

- Uptime 90%, so 10% of requests are allowed to fail.
- Every weekend, 20% of requests are allowed to fail.
- During peak hours, latency can vary between 1,000 and 5,000 ms.

Write those down and the consumer stops expecting the impossible. That runtime interface is what SRE calls an SLO: a target for a health indicator over a time window, such as availability above 99.99% over one day, or latency under 4,000 ms over seven days.

## Why does every extra nine need a budget line?

Once a promise is explicit, you can ask what it costs. "Because we have to remember that not every nine is free," Prathamesh Sonpatki said at Conf42 Site Reliability Engineering 2023. Going from three nines to four or five means more time, money, people and possibly hardware. An SLO tells you whether that spend is needed at all.

It also settles arguments that otherwise run on opinion. If a service sits at 80% availability, shipping new features on top of it is unlikely to pay off, because they will inherit the same failures; fix reliability first. The same numbers answer whether you can promise 99.9% to an enterprise customer, where engineering should focus next sprint, and whether to build or buy a component you lack the people to make reliable.

## From promises to policies

The next step is to codify promises as organisational policy. Tiered services are his example: a P0 service gets 99.99% availability, a P3 gets 90%, and everyone knows not every service is a priority. Tiers can follow the customer too: paid versus pilot, enterprise versus self-serve, alpha versus generally available.

He also warns against top-down targets. Start from a baseline of what you have now and climb what he calls the ladder of reliability one rung at a time: 90% to 95% to 99%, not 90% straight to five nines, which ends in tears.

The boundaries from Rasmussen's model never go away. What changes is that contracts and policies create a tension that keeps the operating point inside them, with every function working to the same objectives instead of against each other.

## Who should watch

Engineering managers and product leaders who need a vocabulary for reliability trade-offs, and SREs who have to sell SLOs inside the company. Engineers looking for implementation detail should pair it with a more hands-on SLO talk.

## Related Conf42 talks

- Muhammad Jihad on [starting an SLO implementation](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) at Conf42 SRE 2023.
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Marco Coulter on [avoiding Goodhart's Law with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels) at Conf42 SRE 2021.

[Watch Prathamesh Sonpatki's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems)

[Watch the talk on YouTube](https://youtu.be/uEJA0wRnXww).

## Watch the talk

[Policies and Contracts in Distributed Systems](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
