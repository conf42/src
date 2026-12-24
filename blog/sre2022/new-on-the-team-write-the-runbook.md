# New on the ops team? Write the runbook nobody has yet

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/new-on-the-team-write-the-runbook

In short: Kazuki Higashiguchi (Autify) at Conf42 Site Reliability Engineering 2022 on three habits that get a new team member into on-call and troubleshooting fast

The newest person on a DevOps team is the one least able to judge whether an alert matters, and often the best placed to write down how things work. Kazuki Higashiguchi, a backend engineer at Autify, turned that into three habits in his Conf42 Site Reliability Engineering 2022 talk: open problem reports even when you don't understand them, write down what you learn, and write the runbooks your team is missing.

It is a short, practical talk aimed at engineers joining a team, built on his own experience at Autify (an AI-based test automation platform, where backend engineers also handle infrastructure, incidents and on-call) and on a well-chosen shelf of SRE books.

## Why is joining operations so hard?

He starts from the troubleshooting model in Google's *Site Reliability Engineering* book: a problem report, then telemetry and logs, then the current state, possible causes, a controlled change and the observed result. The process is generic; the knowledge isn't.

Take an alert that CPU utilisation is over 90%. Before deciding whether to act, you need answers you don't have yet: has the team seen this before, which workflow uses the server, do customers hit it or is it internal, is it a known issue? Mike Julian's *Practical Monitoring* splits alerts into those meant to wake someone up (all web servers down) and those that are FYI (an overnight backup failed, look at it next business day). Telling them apart depends on knowing the system's failure patterns. The same gap shows up in diagnosis: when queue processing stops and waiting events pile up, you need to know what the queue carries, the known causes, and whether retries are implemented.

## Tip one: open the alert anyway, with a timer

Click into problem reports even when you can't fix them. Each one teaches you a failure pattern. The guard rail is a time box.

"It's a good idea to set a time box, in other words a time limit, for example 30 minutes, as too much time may interfere with your main work," Higashiguchi said at Conf42 Site Reliability Engineering 2022.

## Tip two: make your learning visible

After digging into an alert, open a blank page (Autify uses Notion for knowledge and Datadog for observability, so sometimes it is a Datadog investigation note) and write down the architecture you discovered, related metrics, and similar past cases. The notes help you, and they show your peers how much of the system you understand, which is how you earn their trust for on-call.

He also leans on Lorin Hochstein's chapter in *97 Things Every SRE Should Know*: the best skill transfer comes from watching experts solve real problems and documenting how they did it. Autify works remotely, so his version is asking a colleague on Slack how they investigated an issue after the fact, then writing it up.

## Tip three: write the runbook

A runbook turns knowledge held by subject-matter experts into a shared asset, and writing one is how you take over an operation. It also attacks the anti-pattern Jeffery D. Smith's *Operations Anti-Patterns, DevOps* calls Only Brent knows: knowledge pooling around a few key people who become valuable and overloaded at once.

Higashiguchi cites *Software Engineering at Google* on timing: the first time you learn something is the best time to improve the docs, before you forget what was confusing. Of the questions *Practical Monitoring* says a good runbook answers, he recommends newcomers take two: what dependencies the service has, and what its infrastructure looks like. Both force you to organise your picture of the architecture. And for the fear of writing something imperfect, he quotes *Seeking SRE* on Anne Lamott's idea that a rough first draft beats a perfect document that doesn't exist.

## Who should watch

Engineers in their first months on a team with on-call, and leads planning onboarding. Senior SREs won't learn new techniques, but might steal the reading list and the idea of making the new hire own the runbook gaps.

## Related Conf42 talks

- Einat Mahat on [effective on-call practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.
- Anurag Gupta on [generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks).
- Lisa Karlin Curtis on [how incidents level up teams](https://www.conf42.com/Site_Reliability_Engineering_2022_Lisa_Karlin_Curtis_incidents_levelup_teams), also at Conf42 SRE 2022.

[Watch Kazuki Higashiguchi's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Kazuki_Higashiguchi_join_operational_works_devops_team)

[Watch the talk on YouTube](https://youtu.be/VV99Ls11HKo).

## Watch the talk

[A guide to join operational works in your new DevOps team](https://www.conf42.com/Site_Reliability_Engineering_2022_Kazuki_Higashiguchi_join_operational_works_devops_team) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
