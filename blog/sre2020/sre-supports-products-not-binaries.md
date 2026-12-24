# When SRE stopped owning binaries and started owning Google Ads

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/sre-supports-products-not-binaries

In short: Nikolaus Rath (Google) at Conf42 Site Reliability Engineering 2020 on moving an SRE team from supporting services to supporting whole products

Your SRE team can keep every supported service inside its SLO while the product is down. At Conf42 Site Reliability Engineering 2020, [Nikolaus Rath](https://www.conf42.com/Site_Reliability_Engineering_2020_Nikolaus_Rath_application_product_ownership), Tech Lead of an SRE team at Google in London, explained how his team stopped supporting individual binaries and started supporting products, with SLOs rewritten around what users actually do.

It's a story about an engagement model, not a tool. Rath says so himself: this was first a cultural and philosophical change, and only then a technical one.

## Who is this team?

Forty people split between London and the US west coast, with two on-call rotations so at least two people hold the pager at any time. The team is more than a decade old. It started with AdWords and now covers most of Google's advertiser and publisher front ends: the interfaces where publishers sell ad inventory and advertisers buy it. By the end of 2019 that meant roughly 200 executables and microservices.

Their time splits about 30% interrupt work, 20% routine service maintenance and 50% project work. Rath is upfront that this was "complaining at a high level": the products were reliable, and the change was an efficiency play. He also argues they could only afford it because nothing was on fire.

## Why does per-service support stop working?

Automation got very good. Moving a service to another data center used to take days; it became a small commit and a state machine that works out how to reach the desired state. Every binary exports metrics out of the box, and alerting infers basic alerts from each service's SLO. But the cost per service never reaches zero, so SRE support went only to the most important services, and importance needs a human judgment call that keeps going stale.

Onboarding a service meant a long production readiness review. Offboarding was technically easier and socially worse: it means telling a developer team their service no longer matters much.

Worse, nobody knew what a failing service meant for users. Rath's example page says a service's error ratio is above 0.5 for 15 minutes, and he admits he can mitigate it and root-cause it without ever learning what users saw. The real reliability bottleneck ends up in the services SRE doesn't support, and the team is badly placed to even find them.

"Typically when we have an incident, we spend at least as much time to figure out the user impact than we spend time fixing the issue," Nikolaus Rath said at Conf42 Site Reliability Engineering 2020.

## What did they change?

Three steps. First, critical user interactions (CUIs): a user action that succeeds or fails, measured as close to the user as possible, usually in browser JavaScript, then logged on the server. SLOs were rewritten against CUIs, so SRE answers for product features rather than services.

Second, developers own and run all services. SRE becomes the second line of defence, gets involved when CUIs are at risk, and takes on time-limited engagements to fix a specific reliability issue or teach a skill. Rath's analogy is a production doctor: SRE can diagnose and treat, but the patient has to follow the advice.

Third, tooling. Hand-drawn architecture diagrams were useless because everything talks to everything, so the team generates them from RPC traces per CUI. Select two failing CUIs and the diagram shows only the services in their intersection. They also built a CI for production that continuously checks what runs against their best practices, plus a written production curriculum of the skills developers need.

"SRE support means that the product is operated efficiently and works well for its users," Nikolaus Rath said at Conf42 Site Reliability Engineering 2020, replacing the old feeling that SRE support meant developers never had to worry about ops.

## Did it work?

The pages read differently now: some publishers can't preview video ads, error budget exhausted in 78 minutes. Per-service metrics still matter, but only once SRE is engaged. The change was welcomed, with some worry further down the dev org about extra work. Still open at the time of the talk: CUI coverage for every product, retiring the legacy supported-service status, and alerting granular enough to tell a fully broken feature from a few affected users.

## Who should watch

SRE leads whose team has scaled by automation and now supports more services than anyone understands. Product-facing SLO people will find the CUI section the most useful. Expect no code: it's a well-told organisational case study.

## Related Conf42 talks

- Daniel Spoonhower on [service ownership and distributed tracing](https://www.conf42.com/Site_Reliability_Engineering_2020_Daniel_Spoons_Spoonhower_service_ownership_distributed_tracing) at the same event.
- Josh Armitage on [lean product development and SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs).
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).

[Watch Nikolaus Rath's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Nikolaus_Rath_application_product_ownership)

[Watch the talk on YouTube](https://youtu.be/mZfIHxkonxg).

## Watch the talk

[From application to product ownership: an SRE team's journey](https://www.conf42.com/Site_Reliability_Engineering_2020_Nikolaus_Rath_application_product_ownership) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
