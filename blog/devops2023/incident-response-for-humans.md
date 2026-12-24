# Run incident response, observability and capacity planning on yourself

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/incident-response-for-humans

In short: Julie Gunderson (AWS) and Ana Margarita Medina (Lightstep) at Conf42 DevOps 2023 on applying reliability practices to humans to prevent burnout

We put more care into our clusters than into the people who run them. At Conf42 DevOps 2023, Julie Gunderson, Senior Developer Advocate at AWS, and Ana Margarita Medina, Staff Developer Advocate at Lightstep, took the practices engineers already trust (incident response, observability, capacity planning, blameless postmortems) and applied them to human systems, with burnout as the incident to prevent.

It opens with a true story. At a conference in Spain, a friend went for a swim and asked Medina to keep an eye on them every five to ten minutes. Then came the beach balls, frisbees and margaritas, and the bobbing head was gone. She had, as Gunderson puts it, literally forgotten a human.

## The technical side, briefly

Gunderson starts with the AWS Well-Architected Framework's definition of reliability: a workload performing its intended function correctly and consistently when it is expected to. Systems keep getting more interconnected (the death star diagrams of large microservice estates), so one failure cascades. The design principles follow: automatically recover from failure by watching KPIs that measure business value, test recovery procedures (both speakers have taught chaos engineering for years), scale horizontally so no single resource is a single point of failure, stop guessing at capacity, and manage change through automation.

Then the pivot. Humans are complex systems too, circulatory, respiratory, muscular, digestive, nervous, and a failure in one cascades into others.

## What does incident response look like for a person?

Incident response did not come from tech. It grew out of the Incident Command System, created after the 1970s wildfires in southern California, when thousands of firefighters knew how to fight fires alone or in small groups but had no common framework to work together. The phases are familiar: prepare, detect, assess, respond, resolve, recover, learn.

Gunderson maps each phase onto life, because life happens: illness, a family matter, burnout, a power cut just before you were due to give a conference talk. Write a personal incident plan. Watch for signals. Decide the severity (a two-hour power cut versus a long health crisis). Mobilise the right people, a colleague who can take your talk, family, friends, medical professionals. Respond, and then actually recover rather than sliding back. Finally, reflect with a postmortem on yourself.

## Burnout is the outage

Medina takes burnout. Herbert Freudenberger, one of the first to write about it, in a 1980 book, defined it as the "state of mental and physical exhaustion caused by one's professional life". She argues it reaches beyond work, into parenting, community work and social life. Ana Margarita Medina said at Conf42 DevOps 2023: "Burnout is not depression, but it can definitely lead you there." A Yerbo survey she cites found two in five tech workers at high risk of burnout, and she suspects the number is higher for people who get paged. The warning signs: exhaustion, loss of concentration, lack of motivation, alienation, frustration, physical symptoms, low self-esteem and substance abuse.

## Observability and capacity planning for humans

Your body ships with observability out of the box, but its signals are biased by perception: an ordinary day can still produce a panic attack. Medina's suggestion is to add telemetry deliberately: wearables like the Apple Watch, Fitbit or Oura ring for heart rate and sleep, plus logging through food, mood, habit and connection tracking. Did the 11pm donut make you cranky this morning?

Capacity planning carries over too. Humans have a maximum capacity, physical, emotional, financial, educational. Know your values, count your spoons, and put on your own oxygen mask first.

## Be blameless, with yourself too

Gunderson brings it back to the beach. A blameless postmortem asks how and what, not why, and looks at the conditions: frisbees, sunscreen, people, and one person as a single point of failure. The same applies when you lie in bed replaying the day. Julie Gunderson said at Conf42 DevOps 2023: "Be kind to yourself. Practice blamelessness."

To move from reactive to proactive, they suggest building human connection, setting goals, keeping a personal board of directors of past managers and peers, and prospection, borrowed from future-directed therapy. And because it is a DevOps conference, `kubectl apply -f humans.yaml`, with resource limits set.

The ending resolves the story: the lost swimmer was Gunderson. Her location was shared with Medina, but her phone was on the beach. She came out a quarter of a mile away, uneaten by sharks.

## Who should watch

On-call engineers, SREs and the people who manage them. It is light on tooling and heavy on practical self-care, and it closes with mental health resources (Open Sourcing Mental Health among them) and a reminder that it is OK to ask for help.

## Related Conf42 talks

- Sylvain Kalache on [burnout in on-call SRE work](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.
- Ana Margarita Medina on [continuous reliability](https://www.conf42.com/Chaos_Engineering_2022_Ana_Margarita_Medina_continuous_reliability) at Conf42 Chaos Engineering 2022.
- Quintessence Anx on [effective incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Quintessence_Anx_dont_panic_effective_incident_response) at Conf42 SRE 2021.

[Watch Julie Gunderson and Ana Margarita Medina's talk](https://www.conf42.com/DevOps_2023_Julie_Gunderson_Ana_Margarita_Medina_dont_forget_humans)

[Watch the talk on YouTube](https://youtu.be/9B4jRr98gpQ).

## Watch the talk

[Don't Forget the Humans](https://www.conf42.com/DevOps_2023_Julie_Gunderson_Ana_Margarita_Medina_dont_forget_humans) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
