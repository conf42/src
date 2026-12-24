# Your startup doesn't need an SRE team yet, it needs SRE habits

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/sre-starts-before-sre-team

In short: Evgenii Korneev (MyGig) at Conf42 SRE 2024 on running SRE without an SRE team, and the five questions that tell you when to hire one

Most small teams think of SRE as a headcount question. Evgenii Korneev, CTO at MyGig, spent his Conf42 SRE 2024 talk arguing the opposite: SRE is a set of habits you can adopt on day one, a weekly developer on-call rotation carries you a long way, and a dedicated SRE hire only makes sense once a short checklist of pressures says so.

"SRE is not about creating a team of on call engineers who will save your service day and night from crashes," Korneev said at Conf42 SRE 2024. He is clear the talk is aimed at engineering leads rather than individual engineers, and it is short: a CTO's operating manual, not a deep technical dive.

## What should a small team do first?

Define what down means for your product before you buy any tooling. Korneev's starting list is SLIs first, then SLAs and SLOs, then an error budget. His example SLIs are refreshingly specific: successful user auths at 95% a month, successful payments at 99%, articles posted at 99.5%, front-end availability at 99.8%. The matching availability criteria read like alert rules: more than 50 users an hour failing to authenticate, more than 10 payments an hour failing for internal reasons, the web app unreachable from more than one location for over 10 minutes.

After that come the unglamorous fundamentals:

- Monitoring and alerts wired to those targets, with the team told which metrics matter to the business.
- Automated builds and deploys from the start. Fewer manual steps, fewer mistakes.
- Tests, even when launch pressure says skip them, because they speed up later development as well as stabilising it.
- Restricted production access. Ideally no developer touches the production database; only operations does.
- Internal tools for running the service: dashboards, admin panels, feature toggles. These are what make the previous point survivable.

His claim is that these principles are enough until the product turns into a sprawling multi-component system.

## How do you run on-call without burning people out?

As the system grows, time to find and fix failures grows with it, and the obvious move is putting developers on call. Korneev describes the dilemma neatly. If the on-call person only answers availability alerts, quiet weeks breed complacency (his example is someone deciding they can pop to the pool at lunch, which is of course exactly when it breaks). Load them up with every production bug instead and each rotation becomes a grind that ends in burnout.

He picks the lighter option and hedges it with a roster. If this week's on-call engineer is unavailable, the next name on the list responds, then the next, and anyone who gets pulled in out of turn moves to the end of the list as a small reward. His team tried daily rotations and went back to weekly: handing over incident analysis mid-failure to the next person was too awkward. The rule that keeps a week bearable is simple: the on-call person responds only to the alerts you defined as significant, and everything else goes through the normal workflow.

## When is it time to hire an SRE?

There is no strict threshold, but he gives five questions:

1. How strict are your availability requirements? A fintech holding user funds sits higher than most.
2. How heavy is the load, and how popular is the service? Outages at scale cost more reputation.
3. How well is the development team performing, in productivity and quality? On-call eating everyone's time is a signal.
4. How complex is the system? Past a point, developers know too little of it to handle incidents alone.
5. What does the budget allow? Can you afford someone whose peak activity is during major outages?

If at least three point to yes, you probably need SRE. Even then, he suggests checking whether better test coverage or refactoring away complexity would fix the problem first. And watch the budget: the first SRE is usually a developer from the same team, whose seat still needs filling.

## Why communication counts as reliability work

The last third is about people. Work talk belongs in shared team chats rather than private messages, so everyone sees the issues, the decisions and their impact. All-team meetups cover how big tasks were solved; team-lead meetings cover cross-team design. Document at least the hardest parts of the system, put it into onboarding, and check new hires actually understood it after probation. In his summary, he puts it plainly: "there is no room for secrets in an engineering team."

He also argues for spending scarce budget on one engineer well above the market's average senior rather than two ordinary hires. Someone with ten-plus years has already met most of the failures your incident plan is guessing at.

## Who should watch

Founders, CTOs and engineering managers at small and mid-sized teams deciding whether to start an on-call rotation or open an SRE role. Experienced SREs will find little new, but may enjoy a crisp checklist to hand to their leadership.

## Related Conf42 talks

- Pravar Agrawal on [debugging cluster issues as an on-call SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall), from the same event.
- Einat Mahat on [on-call heroes and effective practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices).
- Sylvain Kalache on [burnout and on-call for SREs](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre).

[Watch Evgenii Korneev's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Evgenii_Korneev_resilient_teams_blueprint)

[Watch the talk on YouTube](https://youtu.be/Zjht3YcdF08).

## Watch the talk

[Resilient Systems, Resilient Teams: A CTO’s Blueprint for SRE Excellence](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Evgenii_Korneev_resilient_teams_blueprint) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
