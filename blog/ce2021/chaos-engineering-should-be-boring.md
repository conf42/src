# Chaos engineering wins the day it gets boring

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/chaos-engineering-should-be-boring

In short: Mikolaj Pawlikowski (Bloomberg) at Conf42 Chaos Engineering 2021 on why chaos engineering should become boring, and the myths still blocking buy-in

The best thing that could happen to chaos engineering is that nobody finds it exciting any more. That is the argument Mikolaj Pawlikowski, Engineering Lead at Bloomberg and author of Manning's *Chaos Engineering: Site reliability through controlled disruption*, made in the opening keynote of [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Mikolaj_Pawlikowski_chaos_engineering_2021). His takeaway: the tools are there, and what still holds teams back is buy-in, which you win by debunking a handful of myths and putting numbers on the risk.

"I'm going to argue that it should be boring and that boring is a good thing," Pawlikowski said at Conf42 Chaos Engineering 2021.

## Why does chaos engineering matter more now?

He names three trends that make the practice necessary: scale, the cloud and the cloud-native stack. Each adds a layer you have to understand when things break. Kubernetes gives you scheduling and self-healing for free, until a misconfiguration quietly turns the self-healing off. Even if every brick is coded correctly, you can still break the system with a wrong dependency version, an expired certificate, timeouts that don't line up between components, retries that turn into a thundering herd, or CPU limits nobody quite understands.

His definition, borrowed from principlesofchaos.org, comes with the fluff removed: experimenting to build confidence that the system withstands turbulent conditions. It sits on top of unit, integration and end-to-end tests rather than replacing them, and it is a game of "what if": what if latency rises, traffic spikes, the database slows down. The recipe is four steps: ensure observability, define the steady state, form a hypothesis, run the experiment. Either outcome is a win, because a break is a bug you found before a client did.

## What is actually blocking adoption?

He ran a LinkedIn poll near the end of 2020 asking what stops people doing chaos engineering. Difficulty generating buy-in took 50% of the votes and inadequate training 27%. Missing or hard-to-use tools got only 11%. In 2015 your choice was Chaos Monkey or write your own; by 2021 there were dozens of open-source and commercial tools. The bottleneck had moved from software to persuasion.

## Which myths need debunking?

Pawlikowski lists the ones he keeps hearing, so you can answer them before they come up in the meeting:

- **It's Chaos Monkey.** Random breakage is one end of a spectrum; the other is experiments designed from an analysis of your system's weak points.
- **It's testing in production.** Production is the holy grail, not the entry requirement. Some systems should never go there, and that's fine.
- **It's only for Kubernetes, microservices or giant distributed systems.** His book opens with a single legacy process on a single machine, verifying its retry logic by manipulating system calls.
- **We're not mature enough.** Start with a small part of the system.
- **We already have chaos.** The point is to reduce chaos by injecting failure you understand and control.

## How do you sell it to the people who sign off?

Two conversations, he says. For whoever carries the pager the pitch is simple: experiments run during working hours, so you get called less at night. For the manager it is risk versus reward, and that's where the sharks come in. By his count the US saw three fatal shark attacks in 2020, while heart disease kills about 650,000 Americans every year. People fear the shark and order the hamburger. A carefully scoped experiment with a small blast radius is the shark; the outage you never rehearsed is the hamburger.

## Who should watch

Anyone who has to make the case for chaos engineering to a sceptical manager, and newcomers who want a clear map of the field in 2021. Practitioners will know the definitions, but the myth list and the shark-versus-hamburger argument are worth stealing for your next planning meeting.

## Related Conf42 talks

- Russ Miles on [how to be wrong](https://www.conf42.com/Chaos_Engineering_2020_Russ_Miles_how_to_be_wrong) at Conf42 Chaos Engineering 2020.
- Vilas Veeraraghavan on [resilience adoption](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption).
- Karolina Rachwał on [onboarding chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Karolina_Rachwa_onboarding_chaos_engineering) at the same event.

[Watch Mikolaj Pawlikowski's talk](https://www.conf42.com/Chaos_Engineering_2021_Mikolaj_Pawlikowski_chaos_engineering_2021)

[Watch the talk on YouTube](https://youtu.be/g01ObyU3aEU).

## Watch the talk

[Chaos Engineering in 2021](https://www.conf42.com/Chaos_Engineering_2021_Mikolaj_Pawlikowski_chaos_engineering_2021) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
