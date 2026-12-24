# Your reliability metric is missing the people who fix the outage

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/reliability-includes-the-people

In short: Emily Arnott (Blameless) at Conf42 SRE 2023 on defining reliability as product health, customer happiness and sociotechnical resilience

Ask ten engineers to define reliability and you get ten answers: uptime, error rate, latency, customer expectations. Emily Arnott, Community Manager at Blameless, used her [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Emily_Arnott_new_reliability) to put a third leg under the usual two. Reliability is product health, judged against customer happiness, and prioritized by sociotechnical resilience: whether your team can respond quickly, confidently and effectively when something breaks.

That third ingredient is the point of the talk. She calls it the "secret sauce" of the new definition, and most of the talk goes into making it concrete.

## Why add people to a technical definition?

Because you already do it everywhere else. Arnott's extended example is flying. You assume the airline's systems assign seats and print boarding passes, that the plane is stocked, and that the airline knows what you want. You also assume, without ever thinking about it, that the pilot can fly, the crew shows up on time, and the airport staff knows what to do.

Then she runs the US holiday travel meltdown of December 2022 through the three buckets. A once-in-a-generation winter storm and a spike in demand sit on the product health and customer side. Scheduling and seat-assignment systems hit their limits, cancellations cascaded through connecting flights, and passengers got late, conflicting messages. On the sociotechnical side, work the systems normally did automatically fell to people who weren't trained for it, at airlines that had cut staff during the pandemic and were now stretched too thin. The same three-way breakdown, she argues, explains a bad cell phone provider, a car nobody can repair, or a building whose elevator stays broken.

## Which service should get your spare engineering cycles?

Her technical example is three services. Service A has good health, middling user demand and low team resilience: it is unlike anything else in the company, with no runbooks and no escalation path. Service B is OK on health, high on demand, and well understood by the team. Service C is in bad shape but is a new feature few customers use, closely modelled on B, so engineers are confident fixing it.

Monitoring alone says fix C. Customer expectations say B. Sociotechnical resilience says shore up A before it breaks, with guides and practice. Arnott admits the answer is not clean, and that is the lesson: the framework surfaces deficiencies that dashboards alone hide.

## What questions make up each bucket?

- **Product health:** telemetry, code stability and the four golden signals (latency, error rate, traffic, saturation).
- **Customer happiness:** user journeys broken into steps and ranked by importance, with targets such as a login page that has to work 99% of the time within a latency budget. Importance comes from observing and surveying users; there is no universal formula.
- **Sociotechnical resilience:** how effective incident response is, whether service ownership is clear, whether priorities are aligned and severity scales consistent, whether on-call loads are balanced and fair, whether people are burnt out, whether they have runbooks and past cases to consult, and whether the team still works if someone is suddenly away.

## How do you measure it?

With numbers that take effort to collect. She suggests three questions: what are the sources of manual labour for each type of incident, how many incident hours has each engineer actually spent responding (not just shifts held), and how much time has the team spent fixing each service. Each points at an action. Lots of manual steps means automate. A permanently busy incident team means hire. A service that has barely gone down means nobody knows how to fix it, so run drills and write runbooks now.

"It's in the process of gathering this data and having these conversations that you can start to really figure out where your strategic priorities should lie," Arnott said at Conf42 SRE 2023.

## Who should watch

SRE leads trying to justify reliability work against feature work, and anyone whose reliability reporting stops at the dashboard. It is a framework talk with no tooling; the airline section alone is a useful story for a leadership deck.

## Related Conf42 talks

- Emily Arnott and Christina Tan on [the elephant in the room](https://www.conf42.com/Site_Reliability_Engineering_2021_Emily_Arnott_Christina_Tan_elephant_in_the_room) at Conf42 SRE 2021.
- Einat Mahat on [on-call heroes and effective practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices).
- Nick Mason and Emily Arnott on [too many people in the incident](https://www.conf42.com/Incident_Management_2022_Nick_Mason_Emily_Arnott_too_many_people).

[Watch the talk on YouTube](https://youtu.be/qorw4Vbe5zs).

## Watch the talk

[Introducing a New Reliability](https://www.conf42.com/Site_Reliability_Engineering_2023_Emily_Arnott_new_reliability) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
