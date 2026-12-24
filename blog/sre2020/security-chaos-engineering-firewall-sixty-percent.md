# The paid firewall caught 60% of bad port changes. Config management caught all

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/security-chaos-engineering-firewall-sixty-percent

In short: Aaron Rinehart (Verica) and Jamie Dicken (Cardinal Health) at Conf42 Site Reliability Engineering 2020 on security chaos engineering in practice

Inject a misconfigured port change on purpose, and you learn how good your security tooling really is. At Conf42 Site Reliability Engineering 2020, [Aaron Rinehart](https://www.conf42.com/Site_Reliability_Engineering_2020_Aaron_Rinehart_Jamie_Dicken_applied_security_resilient_distributed), CTO and founder of Verica, and Jamie Dicken, Manager of Security Engineering at Cardinal Health, presented security chaos engineering: the same experiments SREs run for availability, aimed at security controls, before an attacker runs them for you.

Rinehart brings the origin story (he pioneered the practice at UnitedHealth Group). Dicken brings what a new team did with it inside a Fortune 20 healthcare company.

## Why can't you just threat model the diagram?

Because the diagram is wrong. Dicken walks through how documentation is written before the system exists, or afterwards from someone's memory, and is rarely updated. Integration points, downstream effects and people quietly scripting against your APIs never make it in. Threat modelling a stale picture means missing the problems you didn't anticipate.

Rinehart frames the alternative as continuous learning rather than continuous fixing. Legacy systems become stable through a series of painful surprises; chaos experiments let you learn the same lessons on purpose, when nobody is panicking. That matters, he says, because people think badly during an active incident, worried about blame and their jobs.

"I've always said, in general, that engineers don't believe in two things. They don't believe in hope or luck," Aaron Rinehart said at Conf42 Site Reliability Engineering 2020.

## What did the port experiment find?

ChaoSlingr, the open-source tool Rinehart's team wrote at UnitedHealth Group about four years before the talk (now deprecated on GitHub, its experiment framework still there), shipped an example called PortSlingr. The hypothesis: an unauthorised, misconfigured port change on AWS gets detected and blocked by the firewall immediately, and the security operations centre gets a useful event.

Three things came back. The firewall caught it only about 60% of the time. The cloud-native configuration management tool, which they weren't paying extra for, caught and blocked it every time. And the SOC got the event but couldn't tell which AWS account it came from, commercial or non-commercial. Mapping an IP back to an account might take 30 minutes or 3 hours, which is a long time mid-incident. The fix was adding metadata to the event, and they found a drift problem between environments along the way, all without an outage.

The use cases they list: incident response, security control validation, observability (are the logs any good?) and compliance, since every experiment leaves evidence.

## How did Cardinal Health start?

Dicken's team, named Applied Security, formed in the summer of 2019 with five people covering software development, architecture, privacy, risk and networking. Their mission was to find unknown technical security gaps and drive them to remediation first. They chose security control validation as the first use case and built a five-step process called continuous verification and validation (CVV):

1. Pick the security control to validate.
2. Set benchmarks the company already agreed to, from the security architecture team's standards approved by the CISO.
3. Implement continuous checks, usually custom scripts against tool APIs and configurations, after looking for open-source or commercial options.
4. Build a dashboard of real-time compliance with those benchmarks.
5. When adherence drops, log it in the risk register so the risk team drives remediation.

Dicken calls CVV the systems-level equivalent of a scheduled automated test suite, and wants to go further: write the security chaos tests while the standards are being defined, test-driven style.

"Like Aaron said, the problem with incident response is that it's always a response," Jamie Dicken said at Conf42 Site Reliability Engineering 2020.

## Where do you begin?

Small. Break PortSlingr into separate tests: config management access, whether the alert fires, or simply turning off a log source to see if the detection notices. Her advice is to be the right kind of lazy and automate the checks you already do by hand on weekends.

## Who should watch

Security engineers who want something more empirical than threat models, and SREs who already run chaos experiments and wonder what their security team could borrow. Expect stories and process, no live demo.

## Related Conf42 talks

- Yury Niño on [security chaos engineering, game days and experiments](https://www.conf42.com/Site_Reliability_Engineering_2020_Yury_Nino_security_chaos_engineering_gamedays__experiments__cybera) at the same event.
- Yury Niño and Jhonnatan Gil Chaves on [cloud security chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Yury_Nino_Jhonnatan_Gil_Chaves_cloud_security_chaos_engineering).
- Joyce Lin on [who is responsible for chaos](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos).

[Watch Aaron Rinehart and Jamie Dicken's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Aaron_Rinehart_Jamie_Dicken_applied_security_resilient_distributed)

[Watch the talk on YouTube](https://youtu.be/Sb7T997maRw).

## Watch the talk

[Applied Security: Crafting Secure and Resilient Distributed Systems using Chaos Engineering](https://www.conf42.com/Site_Reliability_Engineering_2020_Aaron_Rinehart_Jamie_Dicken_applied_security_resilient_distributed) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
