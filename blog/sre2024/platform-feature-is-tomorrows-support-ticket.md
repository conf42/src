# Every platform feature you ship is a support ticket you'll answer

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/platform-feature-is-tomorrows-support-ticket

In short: Adam Gardner (CNCF) at Conf42 SRE 2024 on platform engineering for 1,000 developers at Dynatrace, treated as a product and kept small on purpose

Platform teams rarely fail for lack of features; they drown in them. At Conf42 SRE 2024, Adam Gardner, CNCF Ambassador, told the story of a nine-month platform engineering effort at Dynatrace that started as a hands-on training demo and grew into a testing ground for 1,000 developers, and his main lesson is to build less.

## How does a conference workshop become a company platform?

It began when Andreas Grabner asked Gardner for an observable platform engineering hands-on session at Perform, Dynatrace's yearly conference in Las Vegas. The instructors played the platform team; each attendee played an application team. They ran six of these sessions, and the whole thing is public: it spins up in a GitHub Codespace.

The stack reads like a CNCF project list. GitLab on the cluster as the source of truth, so attendees needed no outside accounts. Argo CD, Argo Workflows and Argo Rollouts for the GitOps side. Backstage as the platform UI. Keptn watching what Argo deploys and generating DORA metrics. OpenTelemetry and the collector, cert-manager, OpenFeature for feature flags, CloudEvents, NGINX ingress, and security scanners such as kube-hunter and kube-bench. Observability starts at boot: the platform emits an OpenTelemetry trace of its own startup to show it came up healthy.

The platform offered exactly two things: onboard a new application (name, version, DORA metrics, security scans, dashboards, next, next, deploy), and a feedback form that packaged answers as a CloudEvent, so the platform team saw feedback in real time.

The surprise came on day two. Sales engineering, post-sales, R&D and support all came to ask about it. Sales engineers wanted disposable demo environments. New hires wanted templates, a Spring Boot app or a Dynatrace app. Everyone wanted infrastructure on demand. And support wanted a reproducible environment per ticket, thrown away once the ticket closes.

## Platforms are products, and time is money

Gardner's first lesson: even with no money changing hands, someone has to fund a team, so treat the platform like a product. That means a roadmap, a product manager and an outreach programme, because other teams have finite attention. Platforms are abstractions that turn the complex into a commodity, and they are a place to nudge. His onboarding form shows a yes or no box for security scans, pre-selected to yes. You do not need to understand the scanner to accept a sensible default.

## Bloat is a security problem, not just a taste problem

Bloat leads to security, performance, compliance and maintenance issues. As Adam Gardner said at Conf42 SRE 2024, "A feature today that you implement is a support ticket tomorrow."

He admits he fell for it himself. After the first version shipped, he filed issues for feature flagging, Kyverno, chaos tools and compliance tooling. The response: "And actually, there were no comments. Nobody wanted this stuff." He closed every issue. No demand is a signal.

## MVP or MVSP?

He recommends the Minimum Viable Secure Product checklist, backed by Salesforce, Google, CISA and Okta among others. His exception: something temporary, throwaway and kept away from customer or production data can stay a plain MVP, because you can assume a breach and lose nothing real. For reading, he points to the CNCF App Delivery TAG's platforms white paper and its platform engineering maturity model.

## Where Dynatrace went next

The work produced a supported OpenTelemetry Collector distribution from Dynatrace, a new Backstage plugin, work on cloud native standards for pipeline observability (pipeline started, finished, errored), a look at Crossplane or operators to replace the Monaco tooling for configuration as code, and dev containers as the standard for disposable environments.

## Who should watch

Anyone about to start a platform team, or running one that keeps growing features nobody asked for. The demo repo alone is worth the visit if you want a working Backstage plus Argo plus OpenTelemetry setup to poke at.

## Related Conf42 talks

- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at Conf42 DevOps 2023.
- Caio Medeiros Pinto on [smooth platform engineering adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption) at Conf42 DevOps 2024.
- Serg Hospodarets on [platform engineering](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering) at Conf42 DevOps 2023.

[Watch Adam Gardner's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Adam_Gardner_reality_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/poy6W3ULKPA).

## Watch the talk

[The reality of Platform Engineering at Enterprise Scale](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Adam_Gardner_reality_platform_engineering) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
