# How HMRC's paved road lets a small AppSec team cover 1,000 microservices

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/hmrc-paved-road-appsec-at-scale

In short: Ben Conrad (HMRC) at Conf42 DevSecOps 2022 on how an opinionated tax platform makes central AppSec possible across 1,000+ microservices

A central AppSec team can't review 1,000 microservices one by one, unless they are all built the same way. At Conf42 DevSecOps 2022, Ben Conrad, Head of Product for HMRC's Multi-channel Digital Tax Platform (MDTP), and Gerald Benischke, the AppSec lead who calls himself the platform's "appsec snooper", explain how the UK tax authority's opinionated platform turns application security from an impossible audit into a set of searchable, platform-wide tools.

The talk's conclusion fits on one line from their final slide: the paved road helps, tooling helps, experienced engineers help.

## What is MDTP?

MDTP is HMRC's platform as a service, running for eight to ten years and hosting nearly all of its customer-facing digital services. Infrastructure, logging, metrics, alerting, CI/CD, testing and prototyping templates come out of the box, and nearly all of it is self-service. The catch: services must be written in Scala with the Play framework.

It runs on AWS, but developers never get AWS credentials. "They are writing services to run on MDTP," Conrad said at Conf42 DevSecOps 2022, which is why HMRC could in principle move the whole platform to another cloud without services changing, and has done a move like that before.

The stakes are real. The services process data for around 45 million UK taxpayers and about 5 million companies, and handle payments of hundreds of billions of pounds a year. The threat list on their slide runs from rogue engineers (whose credentials can be stolen) and script kiddies (a constant stream of requests that seem convinced HMRC is a WordPress site) through fraudsters and hackers to nation states.

## How big is the problem?

Over 1,000 microservices, around 200 created in the year of the talk, roughly 340 of them frontends, which, they joke, speaks to how inventive the country is at coming up with new taxes. The abstract puts it at about 100 teams and around 1,500 deployments a month. Their slides add 36 million lines changed in 12 months, by 640 authors, across 1,187 repositories.

They're clear that change volume is not the security problem. A change freeze would make the platform more vulnerable, not less, since many deployments are upgrades away from known-vulnerable versions. The approach is trust, but verify.

## What does the tooling look like?

Because everything is Scala and Play, the team can search for problems across hundreds of services at once. The tools they show:

- **Bobby rules** fail any build that uses a dependency the platform has banned. It's a blunt instrument, so they announce deprecations ahead of time. It doubles as a way to enforce platform upgrades.
- **Leak detection** watches GitHub commits (HMRC codes in the open, per the GDS standards) and alerts both the service team and the security team on Slack when something looks like a secret.
- **The catalogue**, an in-house, mostly auto-generated inventory of every service, with a **dependency explorer** that searches the dependencies of all services. When Log4Shell landed over Christmas 2021, they knew in about ten minutes that no service used the vulnerable log4j-core library.
- **A risk ledger**, which started as plain spreadsheets listing where risky code could live: which services parse XML, generate files, store data, call third parties. Remembering that for 20 microservices is possible; for 1,000 you need a list.

## Why don't they trust CVSS scores?

This is the part every vulnerability-management team should hear. JFrog Xray had the data but the reports were unreadable at that volume. So AppSec went through each flagged CVE by hand, in spreadsheets, and found that CVSS was not a predictor of risk: some of the worst issues didn't have the worst scores, and some of the scariest-looking ones weren't an issue on the platform at all. Their plea is not to write policies that wave through anything scored below eight. From those spreadsheets came an MVP in under a month that lets service teams see their own vulnerabilities, with the AppSec team's assessment attached.

## Where should security specialists sit?

They borrow from Team Topologies: service teams are stream-aligned, AppSec is an enabling team. One expert per team is unaffordable across 100 teams and wastes time on the same issues; a central team becomes a bottleneck and lacks context. The paved road is what makes the middle ground work, since one team can turn over stones across a uniform stack, then find the owning team's Slack channel in the catalogue and talk to them without blame. The same platform built some Covid services in about four weeks.

Their advice for starting an AppSec team: collect threat intelligence first. Find out which services write files or talk to a sensitive backend, make a list, use a spreadsheet, then automate it.

## Who should watch

Platform teams and security leads in large organisations, especially public sector, wondering how to scale AppSec without hiring a security engineer per team. It's light on code and heavy on organisational design that actually shipped.

## Related Conf42 talks

- GeertHinke Addink and Hylke Stapersma on [building an engineering platform from the trenches](https://www.conf42.com/DevSecOps_2022_GeertHinke_Addink_Hylke_Stapersma_building_engineering_platform_trenches), from the same event.
- Henrik Plate on [open source vulnerability management](https://www.conf42.com/DevSecOps_2022_Henrik_Plate_opensource_vulnerability_management_source).
- Dwayne McDaniel on [stopping secrets in commits with git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks).

[Watch Ben Conrad and Gerald Benischke's talk](https://www.conf42.com/DevSecOps_2022_Ben_Conrad_Gerald_Benischke_securing_digital_services_hmrc_digital)

[Watch the talk on YouTube](https://youtu.be/ocPx2pAaqbg).

## Watch the talk

[How HMRC Digital secures services at scale](https://www.conf42.com/DevSecOps_2022_Ben_Conrad_Gerald_Benischke_securing_digital_services_hmrc_digital) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
