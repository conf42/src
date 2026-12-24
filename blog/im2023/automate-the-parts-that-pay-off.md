# Automate the parts of incident response that pay off, not all of it

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/automate-the-parts-that-pay-off

In short: Joshua Arvin Lat (NuWorks Interactive Labs) and Sophie Soliven (edamama) at Conf42 Incident Management 2023 on pragmatic, AI-assisted incident automation

Picture an e-commerce site that has run quietly for a year until customers can't get through checkout, and the fix lands five days later: five days of sales gone. That is the opening scenario of the Conf42 Incident Management 2023 talk by Joshua Arvin Lat, CTO of NuWorks Interactive Labs, and Sophie Soliven, Director of Operations at edamama. Their answer is pragmatic automation: automate the specific steps that clearly pay for themselves, use the tools you already have, and keep a human in the loop wherever automation can do real damage.

Lat is an AWS Machine Learning Hero and the author of Machine Learning with Amazon SageMaker Cookbook, Machine Learning Engineering on AWS and Building and Automating Penetration Testing Labs in the Cloud. Soliven brings nine years in e-commerce, fintech and retail in the Philippines, with a focus on process and risk management.

## What does pragmatic automation mean in practice?

The core principle is selectivity. While automation has real advantages, "not every aspect of a process needs to be or should be automated," as Joshua Arvin Lat and Sophie Soliven said at Conf42 Incident Management 2023. Their example is a cloud setup that alerts on traffic spikes, unauthorised access attempts and system failures. Auto-scaling during a traffic surge and blocking suspicious IP addresses after unauthorised access attempts are good candidates for automation. The rest of the alerts still go to the IT team for manual review.

The second principle is to build on established incident management tools rather than writing your own. Mature platforms come with community support and documentation, take less development time, and leave the team free to spend its effort on configuration that fits its own environment.

## Where AI fits, and where a human still signs off

The talk walks through a set of AI-assisted techniques, each with its limits stated:

- **Chatbots** handle common incidents and queries first: they gather the initial facts, guide users through basic troubleshooting and escalate to the right people.
- **Simulation and training**: AI-powered penetration testing tools can stage security incidents in a controlled environment, giving IT and security teams practice before the real thing.
- **AI-powered root cause analysis** sifts large volumes of data for patterns faster than a person can, but the speakers insist human experts review the output before anyone acts on it.
- **Automated remediation** ranges from basic notification and logging all the way to fixing issues without human intervention. The risk is that an automated fix causes the next outage, so they recommend a phased rollout from the basic levels up.
- **Automated tagging of corrupted records** flags inconsistent rows in databases so data administrators don't hunt for them by hand.
- **AI-powered monitoring and alerting** for network security, performance and anomaly detection, aiming to spot problems before they happen.
- **Incident report drafting**: generating the first version of the incident report document in a few minutes instead of hours, with more consistent results.

The thread through all of it is balance: speed from automation, judgment from people. Automation that nobody supervises is just a faster way to make the wrong change.

## Who should watch

Teams early in incident automation who want a map of where AI and automation can help and where they need guard rails. It is a conceptual overview with no product demos, benchmarks or architecture walkthroughs, so engineers who already run auto-remediation in production will find little new.

## Related Conf42 talks

- Anurag Gupta on [using generative AI to fix out-dated runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at the same event, for a concrete take on generated diagnostics and repairs.
- Birol Yildiz on [AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- Andre Carvalho on [what incident management reports reveal](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports), also at Conf42 Incident Management 2023.

[Watch Joshua Arvin Lat and Sophie Soliven's talk](https://www.conf42.com/Incident_Management_2023_Joshua_Arvin_Lat_Sophie_Soliven_automation_strategies)

[Watch the talk on YouTube](https://youtu.be/tNvJcGacdIE).

## Watch the talk

[Pragmatic Automation Strategies for Incident Management](https://www.conf42.com/Incident_Management_2023_Joshua_Arvin_Lat_Sophie_Soliven_automation_strategies) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
