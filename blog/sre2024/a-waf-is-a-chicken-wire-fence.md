# A WAF is chicken wire around a wall with holes in it

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/a-waf-is-a-chicken-wire-fence

In short: Joshua Fox (DoiT International) at Conf42 SRE 2024 on why a web application firewall breeds complacency, and the few cases where you should still deploy one

The CISO is shouting, the app is full of holes, and someone says: get a WAF. Joshua Fox, Senior Cloud Architect at DoiT International, argues at Conf42 SRE 2024 that this is usually the wrong move: a web application firewall blocks your own users, misses the attacks that matter, and lets the team skip learning security. Then, to be fair, he lists the cases where you should get one anyway. The examples run on Google Cloud Armor, though the argument applies to any WAF.

His comparison sticks: a jewellery store with giant holes in its concrete walls puts up a chicken wire fence and says that at least it has a fence.

## Why do teams buy a WAF in the first place?

He names the drivers, roughly from least to most dangerous. A live attack fire drill. A penetration test, which is an attack you paid for. He tells the story of a pen tester who declined the offered password; Joshua Fox said at Conf42 SRE 2024: "Within ten minutes he was tap dancing through the database." Then outside requirements: an audit, a government regulation, a customer's RFP, a cloud partner programme. That is compliance, not security, but you can't argue with it.

The most dangerous driver is the security blanket, the thing that lets leadership feel warm and cosy. All of these come with urgency, and the problem with urgency is that quick and dirty fixes stay that way. The team never builds the expertise it needs.

## What does a WAF actually do?

He demos it on a deliberately broken Scrabble app, reachable through two load balancers on two subdomains, one with Cloud Armor and one without. Pick a player name of `<script>alert("HACKED YOU")</script>` and, on the unprotected route, the victim's browser runs it. Through Cloud Armor the request comes back forbidden. It works, but it's a crude weapon.

The mechanics: Cloud Armor attaches to the load balancer, which has to decrypt HTTPS to inspect it. Policies hold rules ordered by priority (lower number wins), and each rule has a match condition and an action of deny, allow or log. Matches can be IP allow and deny lists enforced at the edge, whole geographies, or content scans with regular expressions. His advice is to use the preconfigured rule sets for SQL injection, cross-site scripting and friends, built from OWASP signatures, and to tune their sensitivity rather than write your own rules. He shows one real signature regex to make the point that you won't write a better one.

## Why won't it protect you?

**False positives.** He once tried to file a cross-site scripting bug in a bug tracker, and the report vanished because it contained the attack string. Software forums, apps that pass JavaScript around on purpose, apps with hundreds of unvetted text fields: all get blocked. DDoS protection can block the Australian Open, the one traffic spike a tennis site exists for. Shared IPs behind NAT mean blocking a hacker can block your best B2B customer.

**Preview mode is no cure.** Dry-run mode logs what would have been denied, but he has seen teams sit in preview for months, paying, because they don't know their own app well enough to decide.

**False negatives.** Regexes have limits, they must be fast, and only the first few kilobytes of a request get scanned, so anything after that goes through. Attackers change IPs, countries and strings. And the worst class of bug, broken access control, is invisible to a WAF: it can't know which pages you meant to protect. Search pages are a classic, because who checks that every snippet in the results is authorised for the user searching?

**New risk.** The WAF reads every decrypted request, so its bugs are your bugs. Every rule costs latency. And pricing per rule, per policy and per request is negligible until you go big, at which point an enterprise commitment that your product manager makes you back out of is expensive.

His real answer is *job zero*: a secure application, someone on the team owning security, everyone trained. Escape strings, and treat React's `dangerouslySetInnerHTML` as the warning label it is.

## When should you use one anyway?

- External requirements: it's a compliance choice, so go ahead.
- Third-party or commercial apps whose code you can't fix.
- Central supervision in a large company, where a security team blocks a fresh CVE such as Log4j while it chases the product team, using the WAF as a monitoring and temporary control tool.
- When you know exactly what to block: a specific attacker IP, or an allowlist for a business partner.
- Advanced features you can't build: managed DDoS protection, machine-learning adaptive protection, threat intelligence lists such as Tor exit nodes, or a vendor's human response team.

Do it before the fire drill, and prefer your cloud provider's WAF (Cloud Armor, AWS Shield) because TLS is already terminated at its load balancer, and pay-as-you-go suits a ramp-up that will take longer than you expect.

## Who should watch

SREs and platform engineers who get handed a WAF as a security strategy, and the managers who hand it to them. It's opinionated, practical and short on vendor gloss.

## Related Conf42 talks

- Kim Carter on [OWASP PurpleTeam](https://www.conf42.com/Chaos_Engineering_2022_Kim_Carter_owasp_purpleteam) at Conf42 Chaos Engineering 2022.
- Andrey Slastenov on [the DDoS threat from IoT and 5G devices](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape) at Conf42 DevSecOps 2023.
- Joshua Fox on [Kubernetes autoscaling and reliability](https://www.conf42.com/Observability_2026_Joshua_Fox_kubernetes_autoscaling_reliability) at Conf42 Observability 2026.

[Watch Joshua Fox's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Joshua_Fox_wafs_web_application)

[Watch the talk on YouTube](https://youtu.be/XQywClfDEJw).

## Watch the talk

[No WAFs: Don’t use a Web Application Firewall, and when you should, anyway](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Joshua_Fox_wafs_web_application) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
