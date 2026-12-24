# A developer roadmap starts with sticky notes and a severity vote

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/developer-roadmap-pain-points-to-backlog

In short: Ruby Kaur (Best Egg) at Conf42 Platform Engineering 2024 on building a developer roadmap from engineers' pain points, from journey map to backlog

Plenty of platform roadmaps are a list of tools someone wanted to try. Ruby Kaur, Senior Director Product Manager at Best Egg, walked through the opposite approach at Conf42 Platform Engineering 2024: start from a business problem, map the engineers' journey, collect their pain points, vote on severity, plot impact against effort, and only then write epics, a now-next-later roadmap and finally backlog stories. Her case study asks one question: how might we deliver an email communication in under an hour?

It is a product-management framework talk with a made-up case study, short and methodical, with no tooling beyond a Miro board.

## Why tie the roadmap to the company strategy?

A roadmap, in her framing, is a communication tool as much as a plan: it aligns stakeholders and developers on what is being built and why. Her example: if the company aims to grow revenue 20% in a year, the product strategy should favour work that drives cross-sell, upsell (showing customers premium plans) and renewals. That way every feature can be traced to a business goal, and the engineering work gets recognised as a contribution to it.

## The case study: emails that take too long

The fictional company is marketing-led, and email is a big revenue driver, but getting a campaign from a marketer's idea to customers' inboxes takes too long, so the content is stale on arrival. Faster email means faster revenue and more monthly active users.

The current-state assessment interviews the personas in the workflow (marketers, engineers, customer support) using the Jobs to be Done framework: what each is trying to achieve, what blocks them, what outcome they want. The team then picks engineers as the focus, because they build and deploy the systems that send the emails. The vision follows: the engineering team delivers email communications in under an hour. Candidate success criteria include cutting delivery time from days or weeks to under an hour, engineering productivity, system reliability and stakeholder satisfaction.

## Map the journey, then vote

Engineers list pain points on stickies across five stages of their journey:

- **Requirements:** unclear requirements, shifting priorities, misaligned stakeholders.
- **Development:** poor tooling, tech debt, integration issues.
- **UAT:** too few test environments, bad test data, slow feedback.
- **Deployment:** complex processes, manual steps, configuration errors.
- **Monitoring:** weak tools, no real-time alerts, missing metrics.

Each sticky gets a high, medium or low severity vote against the goal, always tied back to the one-hour target. Unclear requirements, for example, rate high because they hurt several stages.

## Quick wins, major wins and money pits

The team then estimates effort and plots pain points on an impact-effort grid: major wins (high impact, high effort), quick wins (high impact, low effort), fill-ins (low, low) and money pits (low impact, high effort). "You'd be surprised at how many organizations have money pit items in their backlog and end the year with very low value delivered," Ruby Kaur said at Conf42 Platform Engineering 2024.

## From discovery to backlog

Product discovery stays high level: brainstorm with engineering, product and business analysts; group ideas into epics (lack of a dev test environment becomes an epic to establish one, with fewer post-deployment bugs as its acceptance criterion); prioritise by impact and feasibility; lay them out as a roadmap. She recommends now, next and later as the first format, until estimates firm up. Then the PM and engineers scope an MVP, write product requirement documents, and turn them into backlog user stories.

## Who should watch

Platform product managers and engineering leads who need a repeatable way to turn developer complaints into a defensible plan. If you already run journey mapping and impact-effort sessions, you'll recognise the steps.

## Related Conf42 talks

- Roman Shmyhelskyi on [business acumen for engineers](https://www.conf42.com/Platform_Engineering_2024_Roman_Shmyhelskyi_business_mastery_guide), from the same event.
- Jayaganesh Kalyanasundaram on [product management in SRE](https://www.conf42.com/Site_Reliability_Engineering_2023_Jayaganesh_Kalyanasundaram_product_management).
- Laurent Parenteau on [pre-mortem analysis](https://www.conf42.com/Platform_Engineering_2024_Laurent_Parenteau_hack_premortem_success).

[Watch Ruby Kaur's talk](https://www.conf42.com/Platform_Engineering_2024_Ruby_Kaur_developer_journey_success)

[Watch the talk on YouTube](https://youtu.be/ranMsqzaD58).

## Watch the talk

[Navigating the Developer's Journey: Crafting an Effective Roadmap for Success](https://www.conf42.com/Platform_Engineering_2024_Ruby_Kaur_developer_journey_success) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
