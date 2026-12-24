# Your biggest cloud threat depends on how new you are to cloud

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/cloud-threats-depend-on-maturity

In short: Stuart Green (Check Point Software Technologies) at Conf42 Cloud Native 2021 on how cloud maturity decides which threats bite, and why visibility comes first

Ask a cloud security architect what the biggest cloud threat is and the honest answer is unsatisfying. At Conf42 Cloud Native 2021, [Stuart Green](https://www.conf42.com/Cloud_Native_2021_Stuart_Green_loud_thread_landscape_2021), Cloud Security Architect at Check Point Software Technologies working with customers across the UK and Ireland, opened with exactly that. Stuart Green said at Conf42 Cloud Native 2021: "I'll start with a vague answer, which is, it depends."

What it depends on, he argues, is the customer's maturity. Everyone faces the same risks, but in a different order, and the talk is a tour of the three kinds of customer he meets every week and what goes wrong for each.

One note on scope: the abstract promises Check Point Research findings and COVID-19 threat statistics. The talk itself is a field report from customer conversations, and he promises up front not to pitch any product. He keeps the promise.

## Three customers, three different problems

**The reluctant mover.** A traditional organisation, often public sector, with servers in a data center and a mandate from someone somewhere to go to the cloud. No education, no budget, no enthusiasm. They browse the console, find compute and databases, and recreate what they had. Expect misconfiguration.

**The square peg.** A business with a real driver, usually cost, that treats cloud as the fix for everything and lifts and shifts what it ran on premises. He is careful here: cloud can be more cost effective, but cheaper is a misconception. The typical failures are architectures that do not behave the way they did in the data center, and security controls that were left behind with a plan to add them later.

**The cloud native.** Teams that have never racked a server and never want to. For them it is all about native tools, APIs and the speed of the next change to production. A ticket for a firewall rule change is a blocker, and security that slows them down gets routed around.

His request to the experts in the audience: don't look down on the first group. You made the same mistakes when you were new.

## Who owns security when there is no perimeter?

The middle of the talk walks the maturity curve from data center to serverless and names what changes. Change rates go from one or two requests a week to dozens or hundreds a day. Control shifts from the network, firewall and security teams to the developer, who now writes the code, deploys it and hopefully thought about open ports and dependency scanning on the way. And the perimeter fragments: ask where the firewall goes in a serverless architecture and the answer is that it doesn't.

## Misconfiguration, IAM, visibility

His top three:

- **Misconfiguration**, mostly storage (S3, Azure storage accounts), networks and databases. He quotes Gartner moving its estimate from about 95% to up to 99% of cloud security failures being the customer's fault through 2025. Automation is his answer, with a warning from the field: one team automated storage permissions, got them wrong, and produced hundreds if not thousands of badly configured services at once. They caught it early and fixed it with the same templating.
- **IAM**, which he calls the area with no magic product. Attackers who got in through a vulnerable workload have used over-broad permissions to move laterally until they could get data out. Use groups rather than per-user grants, use AWS permissions boundaries, and use the MITRE ATT&CK framework to decide where to focus.
- **Visibility**, the one executives care about. Logging is often off by default because storage costs money, and multi-cloud multiplies the number of consoles to dig through. His line on it: "If you don't know what you've deployed in public cloud, you have pretty much no hope of securing it."

The agility that makes cloud attractive becomes a threat when security is parked for later, because later tends to arrive as someone else finding the deployment first. Stuart Green said at Conf42 Cloud Native 2021: "Security needs to be a primary consideration when you're moving to cloud. It shouldn't be an afterthought."

## Who should watch

Security people who sell, advise or audit, and anyone who has to explain cloud risk to a mixed audience. It is a non-technical, people-first talk: no demos, plenty of pattern recognition.

## Related Conf42 talks

- Ashish Rajan on [running cloud security assessments](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021), at the same event.
- Josh Stella on [cloud security and IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam), also at Conf42 Cloud Native 2021.
- Vishnuvardhana Reddy Veeraballi on [cloud security posture management](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) at Conf42 Golang 2025.

[Watch Stuart Green's talk](https://www.conf42.com/Cloud_Native_2021_Stuart_Green_loud_thread_landscape_2021)

[Watch the talk on YouTube](https://youtu.be/tDq2viQr5ZU).

## Watch the talk

[Cloud Threat Landscape - 2021](https://www.conf42.com/Cloud_Native_2021_Stuart_Green_loud_thread_landscape_2021) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
