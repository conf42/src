# Deutsche Bahn's first game day hit a 100% error rate

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/deutsche-bahn-game-days-chaos-circus

In short: Maik Figura (codecentric AG) and Oliver Kracht (Deutsche Bahn) at Conf42 Chaos Engineering 2021 on a year of game days at DB Vertrieb

The first experiment was a rolling update under load, and every veteran in the room bet nothing would break. Maik Figura, IT consultant at codecentric AG, and Oliver Kracht, Implementation Lead at Deutsche Bahn, told that story at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Maik_Figura_Oliver_Kracht_clear_the_ring_deutsche_bahn): a year of chaos engineering at DB Vertrieb, the part of Deutsche Bahn that sells train tickets, told as a circus show, with the detours, the failures and the five excuses they heard most.

## Why did DB Vertrieb need chaos engineering?

DB Vertrieb sells a couple of million tickets a day through vending machines, apps, the web and, outside a pandemic, in person. The old platform was a stable WebSphere monolith surrounded by even older systems, some in COBOL, and changing anything took three months or more. Operations loved it. Business wanted changes in hours.

So they changed everything at once: a cloud-ready stack, many more teams split along domain boundaries, continuous delivery and deployment, automated testing instead of manual QA, new incident processes. The abstract puts the result at 300+ microservices and 100+ developers. As Kracht puts it, a CI/CD cannon shoots features straight into a running show.

## What went wrong first?

The first feature on the new platform was Komfort-Check-in, which lets you check in to your seat so the conductor doesn't ask for your ticket. It was also the first feature connecting the new platform to the old monolith. On a Friday at 5pm it went down silently, the restart caused a cascading failure, and customers couldn't download tickets they had already bought, right when everyone was taking the train home. The post-mortem efficiently found who was responsible; the lesson they took was that they had asked the wrong question, and post-mortems became blameless.

## Can you just deploy the monkeys?

Their next fix was technical acceptance tests: developers ran performance tests, then threw the artefact to a separate Ops department, which tested a rolling update. That didn't work either. Then they asked what Netflix would do and deployed Chaos Monkey for Kubernetes, which killed pods and containers as advertised. The microservices weren't ready, they started far too big, and worst of all nobody noticed, because they lacked the observability to see the errors.

"A fool with a tool is still a fool," Figura said at Conf42 Chaos Engineering 2021.

## What happened at the first real game day?

They started over with the basics: pick an aspect of the system, plan the experiment, prepare the environment, measure the steady state, run it, write down what you found. No budgets, cages or consultants required. The first game day put Ops, architecture, business operations and developers in one room, and combined the two tests that had always run separately: a rolling update while the service was under load.

The error rate sat at about 100% for 15 minutes. Dev had only ever load-tested and Ops had only ever done rolling updates without load, so nobody had tried both at once. It was depressing, Figura admits, and also the end of their buy-in problem: after showing management that result, they never had trouble getting support.

## Which excuses did they hear most?

Their top five, with answers:

- **Go-live is in a few days.** Make QA a friend and fold experiments into the test plan, or shift them left into daily development.
- **We don't have the access rights.** Often a knowledge gap; ask whether they've tried, and talk to Ops.
- **We can't think of a useful experiment.** A coaching problem: offer standard experiments, use-case-driven ones and other formats such as red teaming.
- **We're only doing features right now.** Functional and non-functional requirements are connected, and technical debt you ignore finds you in production.
- **The product owner won't prioritise it.** Show the value with one small-scope game day, and recruit security as a lever.

## What did a year of game days produce?

More than 80 game days and more than 120 weaknesses that won't hit production, enough trust to run their first game day in production, and teams hosting their own. They added formats such as red teaming, wheel of misfortune and incident-process drills, and keep all experiment write-ups in one shared place. Tooling: an APM solution (they use Instana), Pumba and Chaos Monkey for Spring Boot to start, with Steadybit under evaluation and the awesome-chaos-engineering list on GitHub for the rest. They only automated experiments after about half a year and 50 game days.

The final warning: don't let the process eat you. Once chaos engineering succeeded, QA wanted mandatory experiments on a checklist; they pushed back, because teams know best what to test.

## Who should watch

Anyone bringing chaos engineering into a large organisation with a Dev/Ops split and a monolith that still matters. It's culture-first and full of honest failures.

## Related Conf42 talks

- John Fletcher and Manuel Wessner on [Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot) at Conf42 Chaos Engineering 2020.
- Joey Parsons on [service ownership and organisational chaos](https://www.conf42.com/Chaos_Engineering_2021_Joey_Parsons_service_ownership_organizational_chaos) at the same event.
- Benjamin Wilms on [reliability and uncertainty](https://www.conf42.com/Chaos_Engineering_2023_Benjamin_Wilms_reliability_uncertainty) at Conf42 Chaos Engineering 2023.

[Watch Maik Figura and Oliver Kracht's talk](https://www.conf42.com/Chaos_Engineering_2021_Maik_Figura_Oliver_Kracht_clear_the_ring_deutsche_bahn)

[Watch the talk on YouTube](https://youtu.be/aTs7Rspyb4I).

## Watch the talk

[Clear the ring for Chaos Engineering at Vertrieb Deutsche Bahn! One year sensations and attractions!](https://www.conf42.com/Chaos_Engineering_2021_Maik_Figura_Oliver_Kracht_clear_the_ring_deutsche_bahn) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
