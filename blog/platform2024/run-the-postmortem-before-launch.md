# Run the postmortem before launch, and ban the engineers from fixing anything

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/platform2024/run-the-postmortem-before-launch

In short: Laurent Parenteau (Grow Great) at Conf42 Platform Engineering 2024 on running a pre-mortem that finds project risks without becoming a fix-it session

Postmortems are excellent, and they all share one flaw: they happen after the outage. At Conf42 Platform Engineering 2024, Laurent Parenteau, software engineering coach and mentor at Grow Great, makes the case for the pre-mortem, a group exercise where you pretend the project has already failed and work backwards to why, while there is still time to do something about it.

It is a short, practical talk with no tooling, and the most useful part is the list of ways to run one badly.

## Why bother?

Parenteau opens with a sobering figure from the Standish Group: 74% of all IT projects fail. He is careful about the definition. Most failures do not end in flames; they are delays, missing features, or a rough launch followed by a few weeks of firefighting. All of it is cheaper to prevent than to fix.

## What is a pre-mortem, exactly?

A risk discovery technique in two steps:

1. **Set up a hypothetical future.** If the project launches on May 4th, the group declares it is now the week after May 4th, and the launch was a complete wreck.
2. **Ask what went wrong.** Then brainstorm, as in a postmortem, but before anything has broken.

The framing is the trick. The slides cite University of Colorado research finding this kind of prospective hindsight increases the ability to identify reasons for future outcomes by 30%, compared with simply asking what could go wrong.

## How do you run one well?

Parenteau's dos and don'ts come from his own sessions:

- **Keep the group small.** As with any brainstorm, bigger groups mean fewer people speak and less airtime for each.
- **Mix perspectives.** Three DevOps engineers will produce one DevOps engineer's worth of risks. Bring a project manager, someone from sales, engineers from different parts of the stack, anyone relevant.
- **Do not problem solve.** This is the one engineers break first. Someone names a risk, and an engineer immediately starts designing the fix. Stop them. "So you keep note of the problem, but you prevent people from solving it," Parenteau said at Conf42 Platform Engineering 2024. The goal at this stage is volume.
- **Do not reject anything yet.** Tell people an idea is stupid and they go quiet. His example from a past session: the CEO dies before launch. Not much an engineer can do about it, but it goes on the list.
- **Keep asking why.** Vague risks hide several specific ones. "The server crashed" could mean overload, a hardware fault, an application failure, or a spike in logins or account creation at launch. Dig until you get the specific ones.
- **Remind everyone of the goal.** A room listing every way a project can burn down gets gloomy. Repeat that listing a risk does not mean it will happen, and that naming it now is how you stop it.

## Then what?

The output is a long, messy list, so the follow-up matters as much as the session:

1. **Group and clean up.** Merge items that describe the same problem in different words, and group different causes that end in the same failure. Go back to whoever raised an unclear item.
2. **Assess the risk.** Use judgement on likelihood and impact. Mitigating everything would take forever, so address the most likely ones and park the rest.
3. **Share the mitigation plan**, above all with the people who took part. Close the loop: here is what we found, here is who owns what.

That last step has a benefit beyond risk reduction. A team that sees its fears written down with an owner and a plan next to each one is more confident and more motivated, and Parenteau argues that morale alone improves the odds of success.

## Who should watch

Tech leads, engineering managers and platform teams about to launch something with a date attached. If you already run pre-mortems, the dos and don'ts are a quick sanity check; if you only run postmortems, this is a low-cost habit to add.

## Related Conf42 talks

- Julie Gunderson on [postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Yury Nino on [postmortem culture](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) at Conf42 Chaos Engineering 2020.
- Leslie Martinich on [engaged leaders and empowered teams](https://www.conf42.com/Platform_Engineering_2024_Leslie_Martinich_future_work_teams), the same event.

[Watch Laurent Parenteau's talk](https://www.conf42.com/Platform_Engineering_2024_Laurent_Parenteau_hack_premortem_success)

[Watch the talk on YouTube](https://youtu.be/WBufyPvZq7U).

## Watch the talk

[Hack the Future: Mastering Pre-Mortem Analysis for Success](https://www.conf42.com/Platform_Engineering_2024_Laurent_Parenteau_hack_premortem_success) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
