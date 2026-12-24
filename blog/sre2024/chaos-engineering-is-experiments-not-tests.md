# Chaos engineering is for the outputs your tests can't predict

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/chaos-engineering-is-experiments-not-tests

In short: Hareesh Iyer (AWS) at Conf42 SRE 2024 on why tests miss the outages that matter, and a four-step loop for running chaos experiments safely

Your tests know the input and the expected output. The outages that make the news don't. That is the core argument of Hareesh Iyer, Senior Solutions Architect at AWS, at Conf42 SRE 2024: a short, clear introduction that explains why chaos engineering exists, how it differs from testing, and the observe, hypothesise, experiment, verify loop for doing it without taking production down yourself.

He says up front that it's a high-level introduction for people new to the topic, and it is. If you're sending a colleague one talk before their first game day, this is a good candidate.

## Why do big companies still have big outages?

He opens with three incidents:

- **Southwest Airlines, December 2022.** A windstorm forced cancellations, but the crew scheduling system couldn't handle the volume of changes and went down. Between December 21 and 30 the airline cancelled around 15,000 flights, on some days around 60% of its schedule, during peak holiday travel. He puts the reported cost at around 1.2 billion dollars, plus a PR disaster.
- **Meta, October 2021.** Facebook, Instagram and WhatsApp were down for more than five hours after an engineer doing routine maintenance accidentally disconnected Meta's data centers from the internet. Hareesh Iyer said at Conf42 SRE 2024: "I personally think this was a good thing for humanity." Meta's ad revenue felt differently.
- **Amazon S3, February 2017.** Again human error: an engineer running commands typed something incorrect, and because so many customers build on S3, many big ones were hit directly.

The figures on why this matters come from IDC and the Ponemon Institute: $1.25B to $2.5B in annual application downtime costs for the Fortune 1,000, $500K to $1M per hour for a critical application failure, $474K as the average cost per hour of downtime and $100K per hour for an infrastructure failure.

## Tests live in one quadrant

None of these companies skips testing, so why did testing miss it? His answer is the known/unknown grid. Unit, integration and regression tests sit in the quadrant where you know both the input and the expected output. Southwest knew the input (weather) but not the output. Meta and AWS couldn't predict the exact human error or its blast radius. Those are the known unknowns and unknown unknowns, and you need a different tool for them.

That tool is the experiment. A test checks actual output against expected output. An experiment starts with a hypothesis because the output is unknown. He borrows the vaccine analogy: inject a small, controlled dose of harm to build immunity. The important correction: chaos engineering isn't about creating chaos; it's about uncovering the chaos already inherent in the system.

He also covers the origin: Netflix moving to AWS in 2008, Chaos Monkey randomly terminating EC2 instances in production (unpopular at first, which was the point), then the Simian Army simulating availability zone and region failures, and finally the Principles of Chaos Engineering manifesto.

## The loop: observe, hypothesise, experiment, verify

1. **Observe steady state.** You need logs, metrics and traces, and you need them correlated, before you can say what normal looks like.
2. **Hypothesise.** Fill in the blank: under these circumstances, customers still have a good time. Or, for security: under these circumstances, the security team gets paged.
3. **Run experiments.** Pick common failure modes first: single points of failure, excessive load, artificial latency between components, misconfiguration and bugs, and shared fate where fault isolation doesn't hold.
4. **Verify and act.** Rank findings by business impact. Security and resilience findings should outrank new features, and his slides suggest finding an executive sponsor to make that stick.

## Start small and keep it running

The blast-radius advice is the practical core. Production is the end goal, but don't start there. Begin in a lower environment with a limited scope you understand, add guardrails that stop the experiment and roll back if something unexpected happens, then move to production as confidence grows and widen the scope. And automate: systems change, so a hypothesis that held last quarter needs checking again.

## Which tools does he point to?

AWS Fault Injection Service, with native integration into many AWS services; Azure Chaos Studio; Gremlin as a commercial option; and Litmus if you want open source.

## Who should watch

Engineers and managers new to chaos engineering, and anyone who has to explain to a sceptical director why passing tests didn't prevent the last incident. Practitioners who already run game days won't find new techniques here.

## Related Conf42 talks

- Peter De Tender on [stress-testing Azure resources with Chaos Studio](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Peter_De_Tender_stresstesting_azure_chaos), also at Conf42 SRE 2024.
- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.
- Akram Riahi on [chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.

[Watch Hareesh Iyer's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Hareesh_Iyer_chaos_engineering_practical)

[Watch the talk on YouTube](https://youtu.be/Pps07QsyvzU).

## Watch the talk

[Chaos Engineering in Action: Practical Techniques for Building Fault-Tolerant Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Hareesh_Iyer_chaos_engineering_practical) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
