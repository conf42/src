# Who owns chaos? Whoever gets paged, and soon the testers

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/who-owns-chaos-engineering-testers

In short: Joyce Lin (Postman) at Conf42 Chaos Engineering 2020 on which roles start chaos programs, and why testers are starting to run chaos experiments

Chaos programs get started by the people who feel production pain, which is why testers were missing from them. At Conf42 Chaos Engineering 2020, [Joyce Lin](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos), Developer Advocate Lead at Postman, looked at who actually does chaos engineering across the community and spotted a new pattern: SREs design the experiments, testers run and automate them.

It's a short talk (Postman, she says up front, is not the subject) built from conversations at community days and conferences. Think of it as a field survey of job titles, with a few quotes worth stealing.

## Who does chaos today?

Start with the community's own map of well-known chaos engineers and tools. Most of the names have "engineer" in the job title: dedicated chaos engineers, which Lin calls vanity roles after Vilas Veeraraghavan's talk earlier that day, plus site reliability engineers. About a third come from security, ops or R&D.

The motivation is simple, and she lets Kolton Andrus, CEO at Gremlin, say it: it boils down to who gets paged. If that's an SRE or ops team, they have the most incentive to make their own lives better. It's how Andrus himself started at Netflix.

## Responsibilities, not titles

Lin maps the responsibilities that pull people into chaos work:

- **Chaos specialists**: a dedicated team where resilience is a core competency.
- **Deployment and uptime**: SREs, production engineers, a DevOps department, or, as at Postman with its microservices, the developers who build the services.
- **Incident management**: the shift from the postmortem to the pre-mortem, preventing failures instead of analysing them.
- **Domain experts**: data, storage and networking teams.
- **Testing in production**: about seven hands went up in the room. Production has the most information for recreating real failures, but regulated industries like finance and healthcare often can't touch it.

## Why aren't testers doing chaos?

Before chaos engineering there was chaos testing: when Netflix introduced Chaos Monkey, it pitched it to the test community under that name. Shift-left logic says resilience belongs early in the lifecycle, where bugs are cheapest. But testers aren't on call and don't push hotfixes, so SREs and ops pioneered the practice instead.

Lin's example of the exception is Abby Bangser, Platform Test Engineer at MOO in London, who argued that the biggest limitation to delivering software faster is the focus on adding more pre-release testing, and that chaos engineering is about building confidence that we aren't fragile. At a few very large companies, Lin found the hand-off already formalised: engineers come up with the chaos experiments, testers run and automate them.

## How does a chaos program start?

Whoever starts one needs three things: insight into the likely vulnerabilities and how to structure an experiment, access to pull the plug and roll back, and the organisational pull to get management and neighbouring teams on board. The third is the hardest, and a catastrophe makes it easy. Lin met a director of testing whose CTO ordered a chaos program after the company lost $600 million in 22 minutes.

You shouldn't wait for that. Her advice comes from Casey Rosenthal, CEO at Verica: assemble bits and pieces from the resilience engineering frameworks that appeal to you, build a practice around them, and expect not to get it right the first or second time.

Her closing point is the one that ties the event together. "A valuable chaos test will not only teach you about your systems, but also your team," Joyce Lin said at Conf42 Chaos Engineering 2020. So build resilience into the organisation too, and celebrate the failures instead of sweeping them under the rug.

## Who should watch

QA and test engineers wondering whether chaos is their job (it can be), and engineering leads deciding where a new chaos program should live. It's a quick watch.

## Related Conf42 talks

- [Journey To Resilience](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) by Vilas Veeraraghavan at Conf42 Chaos Engineering 2020, where the warning about vanity positions comes from.
- [Psychology of Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2020_Matty_Stratton_psychology) by Matty Stratton at Conf42 Chaos Engineering 2020.
- [Plan for Unplanned Work: Game Days and Chaos Engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) by Mandi Walls at Conf42 Incident Management 2022.

[Watch the talk on YouTube](https://youtu.be/ZTbrf47mCEU).

## Watch the talk

[Who is responsible for Chaos?](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
