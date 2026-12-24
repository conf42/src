# Empty queues, angry nurses, and the SLO that finally measured the right thing

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/slos-fast-as-necessary-not-possible

In short: Marco Coulter (Tech-Whisperer.com) at Conf42 Site Reliability Engineering 2021 on Goodhart's law and SLOs negotiated across code, infra and business

Your dashboard can be green while your users are running down the stairs. At Conf42 Site Reliability Engineering 2021, Marco Coulter, Technical Evangelist at Tech-Whisperer.com and a former bank CTO, uses a hospital lab system to show how a well-meant metric turns into a target nobody should be chasing, and how to build SLIs, SLOs and SLAs that stay honest: measure across code, infrastructure and the business, then negotiate the numbers instead of using them as a club.

## How do you hit your SLA and still fail the customer?

Coulter's story comes from a service provider that ran IT for every hospital in an Australian state. Lab results travelled from the lab's Unix systems through message queues into the mainframe holding patient records, all of it nominally speaking HL7. In practice, malformed messages from proprietary software got stuck in the queues, and the fallback was a nurse physically running from a high ward down to the lab in another building.

So the contract said: if the queues went above 100 messages, the provider refunded money. Coulter wrote a bash monitor, icons went green to yellow to red, and the team even built capacity plans to keep queue processing fed. The queues stayed empty. The nurses kept calling to say the system sucked. Transactions were timing out before they ever reached a queue.

That is Goodhart's law, which he only learned the name of years later. Marco Coulter said at Conf42 Site Reliability Engineering 2021: "Basically, Goodhart's law says that when a measure becomes a target, it ceases to be a good measure." Queue length was a fine measure of queue health. As a target for the whole application it was useless. His fix is the framing of the talk: let SLIs stay measures, and make the SLOs the goal.

## What does an SLI look like when it's written properly?

Before the three dimensions, a quick shared vocabulary: SLIs work better as percentiles than averages, they nest from the code and infrastructure up to the customer, SLOs are the limits that would keep a typical customer happy if barely met, and the SLA says what happens once the budget is spent. He also argues that full outages are rarer now, so slowdowns matter, and successful customer requests make a better goal than raw uptime.

His code-level example spells out three things: the transaction (well-formed HL7 updates for Labs), the reaction (an OK response) and the source (the APM tool, a single source of truth so SREs and developers don't argue from different data). The SLO is 99.9% of those, and the SLA is a looser 99.1% over the previous 28 days, leaving reaction room. He deliberately avoids a good-over-bad ratio here, because the malformed messages came from lab software his team could not patch.

## Why did five minutes beat thirty seconds?

The infrastructure dimension uses a performance curve rather than one threshold: 90% of lab updates within 30 seconds, 99% within a minute, 99.9% within five minutes. The SLA only commits to the five minutes, and that number came from watching the nurses, not from the hardware. Their benchmark was the roughly ten minutes it took to run to the lab when the system was down, so five minutes made them happy and saved infrastructure spend.

Marco Coulter said at Conf42 Site Reliability Engineering 2021: "It doesn't always have to be as fast as possible, just as fast as necessary." He contrasts it with his bank trading systems, where latency was the competitive edge and cost came second.

## Can you measure impatience?

The business dimension is the best bit. The team owned the patient record application, so they added a repeat-lookup counter: a nurse reopening a record because the result was not there yet was the earliest sign of an unhappy ward. The first version kept failing for records that were fine, because one or two nurses hammered Enter without waiting, so the measure gained a "beyond 10 seconds" condition. The SLA window of eight hours came from the nurses, who thought in shifts.

## Negotiation is an SRE skill

The last third is about getting those numbers agreed. Know your own team's maturity, risk tolerance and peak periods first, profile the people you will negotiate with, and find a facilitator, ideally someone from outside who can politely shut down long introductions. His meeting flow runs warm-up, test drive with one real SLI/SLO/SLA, assess (and capture assumptions, which is why SLA footnotes outgrow the SLA), propose, recur, agree on the record. One practical hint: predictability often beats speed, and a spread wider than six standard deviations signals a low-capability process.

## Who should watch

Anyone writing their first SLOs, and anyone whose SLAs have become a weapon between teams or vendors. The hospital story is the clearest Goodhart example you will hear in an SRE talk, and a whole section on negotiation is something few SRE talks bother with.

## Related Conf42 talks

- Alayshia Knighten on [SLI negotiation](https://www.conf42.com/Site_Reliability_Engineering_2021_Alayshia_Knighten_SLI_negociation) at the same event.
- Josh Armitage on [lean product development and SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs).
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.

[Watch Marco Coulter's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels)

[Watch the talk on YouTube](https://youtu.be/QviawstjmL8).

## Watch the talk

[Avoiding Goodhart's Law - Use SLO's as Tools Not Cudgels](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
