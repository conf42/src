# Want a postmortem culture? Run a game day and write one

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/postmortem-culture-chaos-game-days

In short: Yury Nino (Aval Digital Labs) at Conf42 Chaos Engineering 2020 on using chaos game days to build a blameless postmortem habit, and a tool to plan them

Teams that never write postmortems won't start because someone sends a template. At Conf42 Chaos Engineering 2020, [Yury Nino](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture), DevOps Engineer at Aval Digital Labs in Colombia, argued for a different on-ramp: run a chaos game day, which ends with a postmortem by design, and automate the planning so the game day actually happens.

It's a short talk in two halves: why postmortems don't happen, then a walkthrough of Gaveta, the game day tool her team was building.

## A town that already does postmortems

Nino opens with her hometown, Garagoa in the Boyacá department. Every 16 December, people there mark the end of the year with a ceremony called the death of sadness: they review what they did over the year and make resolutions for the next. So if a town can hold a yearly postmortem, why don't software engineers hold one after an incident?

She has data from her country. In a survey of 45 software engineers, 18 (40%) had written a postmortem and 27 (60%) had not. And 55% said they didn't know what a postmortem was. Another group thought postmortems were a job for DevOps and operations engineers, not developers.

## Why blame keeps postmortems unwritten

Nino's working definition is the plain one: a postmortem answers what went wrong and how we learn from it. She points to the well-known public ones, GitLab's account of an engineer dropping a production database and AWS's write-up of the S3 outage in Virginia in February 2017.

The barrier is culture. Lack of accountability goes with a blameful culture, and she singles out the five whys, citing John Allspaw's critique: asking why so easily turns into asking who, and the postmortem ends with a human tagged as the root cause. Her closing note borrows from Sidney Dekker's *The Field Guide to Understanding Human Error*: "If something goes wrong and a human is involved, it is a symptom of a deeper trouble," Yury Nino said at Conf42 Chaos Engineering 2020.

## How a chaos game day works

A game day has three roles. The master of disaster picks a failure, often in secret, declares the start of the incident and launches the attack. The first on-call person sees, triages and tries to mitigate. The team then analyses the failure and fixes it, and the game day only ends when they write the postmortem. You get the habit of writing postmortems without the fear, because nobody caused the outage except the person whose job it was to cause it.

The catch is the planning: an agenda, roles, communications, an experiment designed like a scientific one, provisioned hardware and software, a chaos tool such as Chaos Toolkit or Gremlin, and observability so you can see what happens. On average, she says, a person spends 90 days planning a game day.

## Gaveta: the toolbox for game days

To cut that down, her team at Aval Digital Labs designed Gaveta (the name, she explains, means toolbox). It's written in Go with a hexagonal architecture: a core that orchestrates handlers for planning, communications, infrastructure, documentation and backlog, with adapters so each can use a different tool.

In the mockups she shows, the master of disaster:

- writes the agenda, which becomes Google Calendar events, and sets the roles so Slack or push notifications can remind participants;
- uploads a Terraform file that provisions the cloud provider (AWS or GCP), the chaos agent (Gremlin or Chaos Toolkit) and the observability tool (Datadog in the demo, New Relic works too);
- designs the experiment: application, hypothesis (in the demo, whether a Hystrix circuit breaker configuration holds up), a ten-minute attack and the blast radius;
- and gets a pre-filled postmortem, inspired by ChaosIQ's template, with the next actions pushed to Confluence and Jira.

Mobile matters too, she notes, because a good game day comes with food and music.

## Who should watch

Engineering leads in organisations where postmortems are rare or punitive, and anyone who has to run their first game day and wants the checklist of what goes into planning one. Gaveta was a work in progress at the time, so watch it for the design, not a download link.

## Related Conf42 talks

- [Security Chaos Engineering: Considerations for Gamedays when the Experiments are Cyberattacks](https://www.conf42.com/Site_Reliability_Engineering_2020_Yury_Nino_security_chaos_engineering_gamedays__experiments__cybera) by Yury Nino at Conf42 Site Reliability Engineering 2020.
- [Postmortems, Continuous Learning and Enabling Blameless Culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) by Julie Gunderson at Conf42 Chaos Engineering 2021.
- [Plan for Unplanned Work: Game Days and Chaos Engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) by Mandi Walls at Conf42 Incident Management 2022.

[Watch the talk on YouTube](https://youtu.be/JtLrlDNdJzg).

## Watch the talk

[Postmortem Culture: Learning from Failure](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
