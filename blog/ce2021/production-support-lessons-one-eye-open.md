# Production support is mostly talking, and the fix comes second

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/production-support-lessons-one-eye-open

In short: Quintin Balsdon (Zuhlke Group) at Conf42 Chaos Engineering 2021 on surviving production support - questions, runbooks, code review at 3am and a buddy rota

Your phone rings at 03:00 and the first decision is not which log to open but which hat to put on. Quintin Balsdon, Expert Software Engineer at Zuhlke Group and an Android developer by day, turned seven years of production support into a talk at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Quintin_Balsdon_production_support_experiences). His main point: support is a communication job first. The way you ask questions, share roles and refuse shortcuts matters as much as the fix.

The talk started as a write-up his company asked for after an intense three-year project where support was a big part of the work. His credentials include supporting an Excel macro he wrote, for seven years. He also wrote a joke app that took off after someone made a Reddit page for it, and suddenly had 30,000 people using it at once with no way to support them.

## Why should everyone do some support?

Balsdon thinks everybody should be involved, which does not mean everybody gets woken at 03:00. People who have done support understand how the infrastructure really fits together and spot trouble earlier. The more you do it, the less you have to, because you learn which component keeps failing and go and fix it. There is an upside too: a team that has walked off the battlefield together, tired and broken, gets very close.

He also learns from other people's outages in the news: TSB's month-long migration failure in 2018 that locked 1.9 million customers out of their accounts, an expired third-party certificate that cut 30 million mobile customers off for most of a working day, and Google's single sign-on going down for an hour in December 2020. His lesson from that last one: when YouTube, Gmail and Docs all fail together, stop blaming each service and look at the shared authentication layer.

## Drop your agenda and ask questions

His first rule is to leave your agenda at the door. If you go in sure that the component you have always wanted to rewrite is the culprit, you will push that theory, and when you are wrong you become the person nobody trusts in a crisis. "Blaming will only get you so far. Understanding will get you so much further," Balsdon said at Conf42 Chaos Engineering 2021.

Questions do the steering instead. Ask "could it be this component?" rather than announcing it. Make testers spell out their repro steps: did you press back before or after the next screen finished loading? Agree on what words mean, because one person's crash is another's freeze. Then the operational ones: where did the report come from, how many unique users are affected, how will we know it is fixed? Did the user try iPhone, or the web? That one question often tells you whether the backend or the Android app is at fault.

## Split the roles before the pings arrive

His best war story is a failed hardware security module. All traffic ran through a single server while a new part was driven to the data centre. Two people were on call, and they agreed early that one would monitor and diagnose and the other would only handle communication. Requests came in over WhatsApp, email, Slack, Teams and an internal tool, and none of it reached the person doing the diagnosis. He recommends agreeing on one communication tool with management for the same reason.

The rest of the toolkit is plain, and that is why it works. Runbooks per feature, each with the core team to ask (not to blame), emergency contacts, a link to a status report, an architecture diagram and the repository. Access reviewed ahead of time, so the one person with the production password does not get woken for every incident. Reports read with suspicion: a crash count is not a count of unique users, because one frustrated customer may retry ten times.

## Trust the process when people are standing over you

At one of his first jobs, with people standing over him demanding a release, Balsdon woke another developer for a code review anyway. The review caught an error that would have caused a massive crash. Skipping review and testing in the name of a quick fix is a risk you take on behalf of the whole organisation. Sometimes the right call is to leave a problem alone: "If it's not worth waking up 20 developers, six qas, and five managers at that particular point in time, you might have to leave it."

He closes on people. Take time off after a call-out and agree the terms in writing before an incident, because being on call costs sleep even on nights nobody pages you. That is where the talk's title comes from. Run a wash-up the next day so others learn from the incident, keep release notes, and run a primary-and-secondary buddy rota so nobody is on call three weeks in a row.

## Who should watch

Anyone about to join their first on-call rota, and team leads writing one. It is all stories and habits rather than tools, and none of it is specific to Android.

## Related Conf42 talks

- Robert Ross on [the incident response process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process) at the same event.
- Paul Marsicovetere on [optimizing incident response](https://www.conf42.com/Chaos_Engineering_2022_Paul_Marsicovetere_optimizing_incident_response) at Conf42 Chaos Engineering 2022.
- Pranjal Deo on [blameless postmortem culture](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless) at Conf42 Chaos Engineering 2021.

[Watch Quintin Balsdon's talk](https://www.conf42.com/Chaos_Engineering_2021_Quintin_Balsdon_production_support_experiences)

[Watch the talk on YouTube](https://youtu.be/Hb8rRfi7_b0).

## Watch the talk

[Sleeping with one eye open: Experiences with production support](https://www.conf42.com/Chaos_Engineering_2021_Quintin_Balsdon_production_support_experiences) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
