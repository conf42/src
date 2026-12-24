# Your platform team is a product team whose customers can just leave

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/platform-teams-are-product-teams

In short: Marco Pierobon (Thoughtworks) at Conf42 SRE 2024 on the challenges platform teams face and how product thinking, MVPs and team topologies fix them

Developers rarely file a bug against an internal tool they dislike; they quietly stop using it. Marco Pierobon, Lead Developer at Thoughtworks, built his Conf42 SRE 2024 talk around that kind of problem: the specific challenges platform teams face across developer experience, business, technology and their own way of working, and the practices that address each, with the overall prescription of running the platform as a product.

It is a structured, consultant's-eye view rather than a single case study, and a useful checklist for platform leads.

## What makes platform work hard?

Pierobon groups the challenges into four buckets.

**Developer experience.** Developers must be at the centre, with a consistent experience across services, so they barely notice moving from one to another. Feedback is scarce: when a tool doesn't fit, developers drop it and look elsewhere. Simplicity and usability pull against each other, and "whenever there's a trade off between the two, we should always favor usability," Pierobon said at Conf42 SRE 2024, meaning easy to use with extra power for advanced users, not bare-bones.

**Business.** Platform teams often lack insight into organisational strategy and product roadmaps, so features arrive late or untested. Senior stakeholders may distrust platform technologies, which slows cloud moves and initiatives like carbon footprint measurement. And many organisations misread the operating model, treating the platform team as a support desk or a CI/CD squad.

**Technology.** Cognitive load is high, with CI/CD, monitoring, instrumentation and database tooling all needing experts. The roadmap gets eaten by firefighting, escalations, business requests and acting as the point of contact for third-party vendors. Sitting at least two levels away from the business, the team can feel disconnected from the outcome.

**Platform teams themselves.** They support many stacks (Java, Kotlin, .NET, Go, Python) and many vendors, must keep up with fast-moving tools for security and to catch new features, sometimes have to plug gaps where a chosen service isn't enterprise grade or doesn't meet the company's SLAs and SLOs, and live with vendor lock-in from choices made years ago.

## How do you overcome them?

The fixes mirror the buckets. For developer experience: research and segment your internal users, build Personas, ship the smallest feature that meets the need and iterate, offer an internal developer portal with documentation and fast service creation, write troubleshooting docs so teams need less help, and collect continuous feedback, including scoring how useful the platform team's help was.

For business alignment: attend business all-hands, align the platform roadmap with product roadmaps on timelines as well as features, and provide a strong foundation of governance, security by default, SRE practices, FinOps and carbon reduction.

For technology: treat the platform as one integrated ecosystem even when it's built from several vendors; adopt evaluation techniques the organisation approves, scoring enterprise readiness, SLAs, extensibility, industry adoption and the vendor's reputation; give each platform product a lifecycle with criteria for creation, maintenance and retirement; and prefer vendor-agnostic tools. His example is Terraform over CloudFormation or Bicep, since the same tool can also manage something like Okta configuration.

For the team: tie the roadmap to business strategy, showcase delivered value, and make product teams independent with self-service, onboarding and playgrounds. His aspirational North Star: a developer who joins a team can commit and deploy to production on their first day.

## What does product thinking look like inside a platform team?

The final section is the meatiest. Define who the client is (usually internal development teams) and how those teams differ. Work towards MVPs and balance competing priorities. Measure success both qualitatively and with numbers: faster paths to production, fewer production accidents, smoother onboarding.

Give the platform a real SDLC. "It shouldn't be an excuse that infrastructure is harder to test," he argued, pointing to Terraform's frameworks for unit, integration and end-to-end tests and a test pyramid like any codebase. Use feature toggles to ship to production early and expose features to specific users. Pick the right level of abstraction, since leaky ones force users to understand the layer below anyway. And define done: is a feature finished when merged, deployed, released as a library, or when every team has upgraded? Track who runs which version and give teams a reason to update.

From Team Topologies he takes the enabler role, used case by case and with an agreed end date so the development team becomes self-sufficient, plus core building blocks, DDD-style platform domains to cut context switching, and independent dev streams. From portfolio management: only build abstractions over third-party products when they add value, encode organisational rules as strong defaults, and track each platform product's cost, adoption, usage and ROI, ready to pivot if the return doesn't materialise.

## Who should watch

Platform engineering managers and leads who want a framework to explain their team's problems upward, and engineers moving from a support-style ops team to a product-style platform team.

## Related Conf42 talks

- Adam Gardner on [the reality of platform engineering](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Adam_Gardner_reality_platform_engineering), from the same event.
- Robert Kelly on [right-sizing small platforms](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms).
- Caio Medeiros Pinto on [practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad).

[Watch Marco Pierobon's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Marco_Pierobon_challenges_platform_tips)

[Watch the talk on YouTube](https://youtu.be/zKnW0FkP0EQ).

## Watch the talk

[The challenges of Platform teams (and a few tips & tricks to overcome them)](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Marco_Pierobon_challenges_platform_tips) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
