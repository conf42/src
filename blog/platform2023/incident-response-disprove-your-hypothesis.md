# During an incident, try to disprove your hunch, not prove it

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/incident-response-disprove-your-hypothesis

In short: Ivan Merrill (Fiberplane) at Conf42 Platform Engineering 2023 on applying Karl Popper's falsifiability to incident hypotheses

The most expensive hour in an incident is the one spent proving the wrong theory. At Conf42 Platform Engineering 2023, Ivan Merrill, Head of Solutions Engineering at Fiberplane, argues that responders should borrow from science: write down a hypothesis, then try to disprove it, following Karl Popper's theory of falsifiability.

Ivan spent 15 years in the financial sector on monitoring and observability, rolling out tools and joining incidents where the stakes were high. The talk mixes those war scars with the resilience engineering research of Richard Cook and John Allspaw.

## Why are incidents so hard?

He uses Allspaw and Cook's definition: incidents are a set of activities, bounded in time, related to an undesirable system behaviour. Not one thing, and not just something broke. And from Cook's How Complex Systems Fail: catastrophe is always around the corner, because the potential for catastrophe is a hallmark of complex systems. Firefighters don't each grab a hose and spray random walls, and tech incident response, still young next to aviation, healthcare or emergency services, too often descends into exactly that.

## What goes wrong in the room?

Ivan lists the pitfalls he has seen:

- **Over-reliance on dashboards and runbooks.** Every team's dashboard is green while the incident rages, the watermelon effect: green outside, red inside. Mean time to innocence is low for everyone. Runbooks are useful, but if the only skill is if X then Y, nobody builds troubleshooting skill or updates their mental model.
- **Guesswork.** Failing over to the second site sometimes works. That is luck, and luck teaches nothing.
- **The wrong hypothesis.** Ivan said at Conf42 Platform Engineering 2023: "Spending a long time on the wrong hypothesis is a massive time sink and can be really, really costly for organizations." Confirmation bias makes us collect evidence for what we already believe.
- **Fear of failure.** Even at 99% certainty, fear of consequences delays action. Responders need psychological safety.

Postmortems have their own traps. Hindsight makes the answer look obvious, so record the context of each decision. Normative language ("The team missed this obvious error") replaces learning with blame; human error should rarely be the conclusion. Mechanistic reasoning collapses a set of contributing factors into one root cause, a Scooby-Doo ending where it was the regional database failure all along.

## Where do humans fit?

Cook's above-the-line, below-the-line model: code and infrastructure are below the line, and we only infer them through our interactions. Humans are the adaptive part of the system, and every change we make adds new ways to fail. Fix the small failures and the next one takes something bigger.

Research on troubleshooting (Jonassen and Hung) finds experienced people lean on case-based strategies, cycling through hypotheses from past incidents. That experience is hard to transfer, and people leave.

## How does falsifiability help?

Map the scientific method onto the incident. The observation is undesirable behaviour. Research means checking monitoring and observability. Form the most likely hypothesis, then experiment, and the key move is in his own words: "we attempt to disprove the hypothesis, right? Disprove, not prove." If it falls, you learned something; take the next one. The first hypothesis you can't disprove becomes the working theory, to narrow or act on.

His written example: a possible explanation for a high error rate is high database latency backing up requests and filling the API's DB connection pool. You can disprove it by checking available connections in the pool and comparing database latency with an earlier period.

Why bother writing it down? It kills bad lines of investigation early, adapts as the incident changes, gives decisions a shared formal language, offers psychological safety through documented reasoning, avoids normative language and leaves context that defeats hindsight bias.

To generate hypotheses he borrows Allspaw's heuristics: look for changes first, then widen the net (many shallow hypotheses, perhaps one or two per team, disproved fast) and remember Occam's razor. He closes with Cook: "All practitioner acts are a gamble." Science can't remove the gamble, but recording your reasoning shrinks it.

## Who should watch

Anyone on call, incident commanders and people who run postmortems. No tooling pitch, despite the vendor badge.

## Related Conf42 talks

- Gunnar Grosch on [hypothesis development through resilience modelling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) at Conf42 Chaos Engineering 2024.
- Kurt Andersen on [varieties of incident response](https://www.conf42.com/Incident_Management_2022_Kurt_Andersen_varieties_incident_response) at Conf42 Incident Management 2022.
- Austin King on [games we play to improve on incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Austin_King_games_improve_incident_response) at Conf42 SRE 2021.

[Watch Ivan Merrill's talk](https://www.conf42.com/Platform_Engineering_2023_Ivan_Merrill_incident_response_lets_do_science_instead)

[Watch the talk on YouTube](https://youtu.be/cB03JhntZVc).

## Watch the talk

[Incident Response? Let's do science instead](https://www.conf42.com/Platform_Engineering_2023_Ivan_Merrill_incident_response_lets_do_science_instead) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
