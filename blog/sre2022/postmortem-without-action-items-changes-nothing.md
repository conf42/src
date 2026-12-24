# A postmortem without action items is just a well-formatted diary

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/postmortem-without-action-items-changes-nothing

In short: Ramon Medrano Llamas (Google) at Conf42 Site Reliability Engineering 2022 on blameless postmortems and why action items decide whether you learn anything

Writing the postmortem is the easy half. At Conf42 Site Reliability Engineering 2022, Ramon Medrano Llamas, Senior Staff SRE at Google in Zurich, walked through how Google writes, reviews and uses postmortems, and his main point was blunt: the document only matters if the action items get prioritised, done and closed. Everything else is paperwork.

It's a compact, practical tour of the process described in the Google SRE books, from the person who has to live with it on the authentication stack.

## Why does Google write postmortems at all?

The starting point is error culture. Disks, machines and network links fail all the time underneath you, so 100% is the wrong reliability target for nearly everything, and the gap between the SLO and 100% becomes the error budget you spend on features, changes and rollouts. When something does fail, the postmortem is the written record: what state the system was in, what people did before and after, the user impact, the root causes and the trigger.

Ramon draws a clean line between those last two. The root cause is the latent flaw, maybe a bug committed years ago. The trigger is whatever finally exercised it: a feature flag flipped, a new version, a change in customer behaviour. Aviation and medicine have done this for decades; IT is catching up.

## Blameless means fixing systems, not people

The talk is firm on blamelessness. Someone will always have pushed the release or pressed the button, but that person is not the root cause; the system that let one push take it down is. "So just to emphasize, let's fix systems and processes, not people, right?" Ramon said at Conf42 Site Reliability Engineering 2022.

The less-quoted corollary: don't celebrate heroism. If your reliability depends on one person who can be paged at any hour and pulls long nights, that dependency is itself a flaw. Action items that try to fix humans are a smell; fix the playbook, protect the dangerous flag, automate the risky step.

## When should you write one, and who owns it?

Define the criteria before the incident: users affected, revenue lost, a severity scale. If the criteria are met, a postmortem is mandatory. If they would have been met without luck, you should write one. Near misses and interesting alerts are optional, lightweight write-ups with relaxed review, and they double as training material for new on-callers and a risk register for the service.

One person owns it, typically the incident commander or a tech lead or manager, and coordinates contributions from every team whose service caused or felt the outage. Readers come in three tiers: the team (every detail), the wider company (directors, architects, with an executive summary) and customers (a differently structured, higher-level document to regain trust, sometimes required by an SLA).

## What goes in it?

The minimum is root cause, trigger, impact tied to business metrics, an action plan, and lessons learned split into what went well, what went poorly and where you got lucky. The luck column is the useful one: every lucky break is a candidate action item, because nobody wants reliability that depends on luck.

The worked example is the Shakespeare search outage from the SRE book: down for 66 minutes after a newly discovered sonnet sent traffic through the roof, an estimated 1.21 billion queries lost, a cascading failure from a file descriptor leak, mitigated by sending traffic to a sacrificial cluster and adding 10x capacity. Ramon admits the timeline is his favourite part, because it shows the outage started long before anyone was paged.

## Action items are the whole point

The process is draft fast (dump every log and graph into the doc before you lose them), analyse, review, publish, then execute. "There's no difference between nothing and a postmortem without action items," he said, paraphrasing Ben Treynor Sloss's line that to users a postmortem without follow-up is indistinguishable from none.

To get root causes worth acting on, he recommends Five Whys, starting from the impact and asking until the answer is actionable, since there is almost always more than one cause. Balance band-aids with long-term fixes, think beyond prevention to detection and mitigation, and add a Detect-type item whenever users noticed before your monitoring did. Then review open items regularly and give executives visibility so closing them gets rewarded.

Google also keeps postmortems alive after publication: review clubs, a postmortem of the month, and Wheel of Misfortune sessions that replay an old incident to train new team members.

## Who should watch

Teams starting a postmortem process, or teams whose postmortems quietly die in a shared drive. It is a 101 with Google's templates attached, not a story of a novel incident.

## Related Conf42 talks

- Julie Gunderson on [postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Yury Niño on [postmortem culture](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) at Conf42 Chaos Engineering 2020.
- Noaa Barki and Shimon Tolts on [100 Kubernetes post mortems](https://www.conf42.com/Site_Reliability_Engineering_2021_Noaa_Barki_Shimon_Tolts_100_Kubernetes_Post_Mortems).

[Watch Ramon Medrano Llamas's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google)

[Watch the talk on YouTube](https://youtu.be/qgHWzQ2zcqQ).

## Watch the talk

[Postmortem Culture at Google: How do we learn from failures and how can you too?](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
