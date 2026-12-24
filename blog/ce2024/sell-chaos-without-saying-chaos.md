# To get chaos engineering funded, stop calling it chaos

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/sell-chaos-without-saying-chaos

In short: Andrew Benoit at Conf42 Chaos Engineering 2024 on winning budget for fault injection - court the skeptics, drop the chaos buzz, tie it to business value

A team of brilliant engineers ran a proof of concept that found tons of bugs before they reached production. They loved the word chaos so much they had T-shirts. Their executives did not, and the funding was delayed by six months. At Conf42 Chaos Engineering 2024, Andrew Benoit, a sales leader and go-to-market advisor with three years of selling chaos engineering behind him, uses stories like that to teach the people who lead chaos initiatives how to get them bought.

It is a talk from the other side of the table, and that is what makes it valuable. Engineers rarely get told how an enterprise purchase is really decided.

## How do you get value out of your sales rep?

Benoit's sales rep owner's manual starts with a reassurance: enterprise reps are not trained to never take no for an answer. They have limited time, dozens of demo requests a month, and weekly forecast calls where they must explain the technical fit, the competition, who is involved and the timeline. A rep who drags out deals that cannot close gets no help from leadership. A rep with a real project, a timeline and budget gets carte blanche, and so do you: roadmap sessions, technical one-on-ones, access to their executives.

His practical asks: never take your own meeting notes; have the rep send a recap after every meeting with attendees and mutually agreed next steps, and object right away if it is wrong. And meet in person when you can, which brings us to the politics.

## Why are purchases more like elections?

Decisions are seldom top-down any more. Executives lean on the opinions of the people below them, so an enterprise purchase becomes an election with dozens of constituents and several personas. Benoit's framework marks three as mobilizers, the people who can actually push an initiative through:

- **Go-getters**, enthusiastic about change and persuasive with colleagues. (The climber looks similar but cares more about their own advancement, so takes fewer risks.)
- **Teachers**, experienced, respected, and keen to share what they are looking into.
- **Skeptics**, the surprise entry. Unlike blockers, who are dogmatic and may work against you, skeptics are cautious but open to persuasion, and once won over they bring almost everyone else with them.

Friends are nice but lack the influence, so time spent with them is a distraction. The most common mistake he sees is avoiding the skeptic and hoping they go away; he has watched months of proven value go down the drain when a sidelined skeptic delayed the deal at the last minute. "Do not avoid the skeptic," Andrew Benoit said at Conf42 Chaos Engineering 2024.

## What should the goal be, if not chaos engineering?

Not to build a chaos engineering practice. You can have one and still do things badly. The goal is measurable outcomes such as availability, downtime or mean time to resolution, using fault injection as the means. He recommends dropping the word chaos entirely: "In fact, even Netflix doesn't use the term chaos engineering anymore for this reason."

Better still, attach fault injection to initiatives that already have priority and budget:

- **Cloud migration**, usually the most visible project in an enterprise. His slide puts 2024 global public cloud spend at $678.8 billion, growing 20.4%. Validate resilience, scalability and recovery before the embarrassing outage.
- **Observability**: game days regularly show that teams were not collecting enough metrics to know when things would go haywire, often metrics that are free and just need configuring.
- **Disaster recovery**, which many banks he worked with were not testing to their own standards.
- **Education**: he sold an almost six-figure deal to a customer who only wanted it to teach hundreds of summer interns how their systems fit together.

## How do you build the business case?

Quantify what an extra nine is worth. His table assumes $5,000 per minute of downtime: at 99% availability that is 5,256 minutes and $26.28 million a year, at 99.9% it is 526 minutes and $2.63 million. He deliberately uses a conservative figure, because an aggressive estimate hands the skeptic an easy win. Add the cost of missed SLAs, triage hours per year and past incidents the plan would have prevented.

Then write an implementation plan, because leaders fear shelfware: which applications first and why, which metrics prove success, what internal resources and executive support you need. Knowing your usage also helps you negotiate pricing that fits it.

## Who should watch?

Engineers who have been volunteered to lead a chaos (or any tooling) initiative, and anyone who has watched a good proof of concept die in procurement. Benoit also points out that leading the initiative is an audition for future leadership roles.

## Related Conf42 talks

- Kyle Shelton (Toyota) on [chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture), at the same event.
- Long Zhang and Kristina Kondrashevich (Electrolux) on [bringing chaos engineering to your organization in a fun, continuous way](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous), at the same event.
- Tejendra Bhandari (Nokia) on [the business impact of multi-domain chaos scenarios](https://www.conf42.com/Chaos_Engineering_2024_Tejendra_Bhandari_multidomain_scenarios), at the same event.

[Watch Andrew Benoit's talk](https://www.conf42.com/Chaos_Engineering_2024_Andrew_Benoit_selling_company)

[Watch the talk on YouTube](https://youtu.be/OWcOrD6JFRE).

## Watch the talk

[Selling your Company on Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2024_Andrew_Benoit_selling_company) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
