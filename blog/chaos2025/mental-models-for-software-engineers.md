# Mental models that make you a better software designer

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/mental-models-for-software-engineers

In short: Mihaela-Roxana Ghidersa of Signant Health at Conf42 Chaos Engineering 2025 on circle of competence, second-order thinking and inversion for developers.

Most bad software decisions are thinking errors before they are code errors. At Conf42 Chaos Engineering 2025, [Mihaela-Roxana Ghidersa](https://www.conf42.com/Chaos_Engineering_2025_MihaelaRoxana_Ghidersa_mindset_software_build), Technical Lead at Signant Health, borrowed a handful of mental models (circle of competence, the map is not the territory, second-order thinking, inversion, Occam's razor) and showed what each one looks like on a real software team.

There are no YAML files or dashboards in this one. It's a talk about how developers reason, and it sits on a chaos engineering lineup for a good reason: the failures chaos experiments find were usually designed in by someone who didn't see them coming.

## Breaking stones or building a castle

She opens with an old story. A traveller asks workers on a hill what they're doing. Most say they're breaking stones; the last one says he is building a castle. Ghidersa's point is that developers switch between both modes. Some days you close the ticket and nothing more. Other days you try to understand the business and the system around the ticket. She is honest about why people get stuck in stone-breaking: the organisation, missing information, fear, burnout, or simply the wrong job.

The fix she proposes starts with a growth mindset. Telling yourself you're just not good at algorithms is a fixed statement; admitting you don't understand it *yet* leaves room to learn.

## Your circle of competence has a blind-spot ring

The circle of competence gets the most airtime. The inner circle is what you understand deeply, so deliver there with confidence. The next ring is what you know you don't know, so set goals and take projects just outside your comfort. Then come the dangerous zones: things you think you know (she brings in the Dunning-Kruger effect) and things you don't know you don't know.

A practical aside: don't identify as a .NET developer or a Java developer. Identify as a developer who uses .NET today. Technologies change; a label that welds you to one of them is a cage you built yourself.

For the blind spots she leans on Shane Parrish's *The Great Mental Models*: get more perspectives, keep ego out of it, and stay close to the consequences of your decisions. Teams that never live with the fallout of their choices end up with broken windows: small unrepaired issues in code and process that invite more damage.

## The spec is a map, production is the territory

The map is not the territory: that model may be the most useful model for anyone who has shipped something that passed every requirement and still broke. A specification, a diagram, a model: all simplifications. The running system has edge cases the document never mentioned, which is why she argues for testing the real behaviour and not just the paper version.

## Ask what happens next, then what happens after that

Second-order thinking gets the cobra effect as its cautionary tale: a bounty on dead cobras led people to breed cobras, and ending the bounty released them, leaving more snakes than before. Her software example is an e-commerce build where the first-order goals (search, checkout, payment, speed) are obvious, and the consequences of those choices further down the line are where the real design work hides.

## Invert the deadline

Inversion is the most immediately usable trick. Facing an aggressive deadline, skip the ten-steps-to-productivity listicle and ask what made you miss the last deadline, then avoid doing that. You've already validated the failure modes; start there. Occam's razor rounds it off: begin with the simplest solution unless the problem explicitly demands more, and watch for complexity chosen to look clever.

She closes with a line from Christopher Alexander: "When you build a thing, you cannot merely build that thing in isolation. You must repair the world around it."

## Who should watch

Engineers moving from senior to lead, and anyone mentoring juniors who need vocabulary for slowing down and thinking about the whole system. If you've already read Parrish or Munger, this is a well-applied refresher with software examples; if you want hands-on chaos tooling, look elsewhere on the lineup.

## Related Conf42 talks

- [Test estimation - how did I become a fortune-teller](https://www.conf42.com/Chaos_Engineering_2023_Grzegorz_Niczyporuk_test_estimation_fortuneteller) by Grzegorz Niczyporuk at Conf42 Chaos Engineering 2023, another honest look at how engineers reason under uncertainty.
- [Level Up Your Technical Career by Writing](https://www.conf42.com/Python_2023_Lauren_Hayward_Schaefer_level_up_technical_career_writing) by Lauren Hayward Schaefer at Conf42 Python 2023, for growing outside your inner circle.

[Watch Mihaela-Roxana Ghidersa's talk](https://www.conf42.com/Chaos_Engineering_2025_MihaelaRoxana_Ghidersa_mindset_software_build) or the [YouTube recording](https://youtu.be/iLLHVimdXFA).

## Watch the talk

[Mindset by Design: Transforming How You Build Software](https://www.conf42.com/Chaos_Engineering_2025_MihaelaRoxana_Ghidersa_mindset_software_build) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
