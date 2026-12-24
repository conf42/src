# Six sevs that page you at 3am, and the fix each one taught

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/six-sevs-and-what-each-one-taught

In short: Zuodong Xiang at Conf42 Incident Management 2024 on six real outage patterns, from retry storms to untested runbook scripts, and how to stop them

Most outages are reruns. At Conf42 Incident Management 2024, Zuodong Xiang (who goes by Shawn) walked through six incident patterns he has seen in production, from a traffic flood that kills its own autoscaling to a runbook script that takes availability to zero, and pulled one durable lesson out of each. The second half turns those lessons into a checklist for prevention, detection, mitigation and the review afterwards.

It is a practical talk with no product in it. If you carry a pager, most of it will feel familiar, which is exactly the point.

## How does more capacity make a traffic flood worse?

The first sev starts with CPU near 100% on every host after a site-wide traffic spike. Autoscaling kicks in, but a host pinned at 100% CPU cannot answer its health check, so the autoscaler marks it dead and replaces it. The replacement gets the same flood and dies the same way. More hosts, same outage.

The mitigation was to cap max connections per host so a box only accepts the traffic it can serve, and let the fleet come back. The long-term lesson: load test for the maximum number of connections a host can actually handle, before a busy day finds that number for you.

## Why is a retry storm multiplication, not addition?

His retry example is worth drawing on a whiteboard. A client calls service 1, which calls service 2, which calls the database. The database is down. Service 2 retries twice, fails, and reports back. Service 1 then retries twice, and each of those attempts triggers service 2's two retries again. That is six retries from one request, and every extra layer multiplies it. The bottom of the stack gets flattened by its own callers.

During a big shopping event the fix was blunt: drop most of the traffic, stop retrying, add hosts. The lasting fix is to standardise retry logic with exponential backoff, respect HTTP 429 Too Many Requests, and put a circuit breaker on each dependency so a struggling service stops getting hammered.

## Plan B can take down someone else's plan A

The third pattern is the circuit breaker's evil twin. Dependency A fails, so traffic fails over to dependency B, which was never sized for it and falls over too, breaking every other service that relies on B. His advice is uncomfortable but sound: in day-to-day operation, focus on fixing dependency A, and do not introduce a backup dependency unless it has been prepared properly, for example as a lever for a planned high-traffic event.

## A bad commit is a process bug

When a commit takes server availability down 100%, Xiang argues the commit owner is the wrong place to look. Code review, unit and end-to-end tests, manual QA, feature gating, change management and risk assessment all had a chance to stop it. "So every bad commit actually carries some positive lesson for you to reflect what was missing in the release process," Zuodong Xiang said at Conf42 Incident Management 2024.

The remaining two patterns are smaller but nastier. Code orphaned by a reorg gets escalated to a team that has never heard of the feature (fix: ownership annotations in code, tooling or the wiki, plus a real handover process). And a script referenced in a runbook, never tested, takes the system to 0% availability. Production-impacting scripts deserve the same testing, QA and review as production commits.

## What goes on the checklist?

The prevention list is defensive coding: gate features and ramp them gradually, log exceptions with the context you will need at 3am, fail fast instead of leaning on backups, handle errors gracefully, be null-safe (he name-checks Kotlin), set timeouts on every dependency call, and retry sparingly with exponential backoff.

For detection, alerts should come from an operational goal such as an availability target or an SLA, use historical data to sit between noisy and missed, and always link a runbook. "3am stuff shouldn't be needing any thinking," he said. Dashboards cover trends and correlation, and load and chaos testing tell you your system's real limits.

Mitigation is the emergency room: follow the runbook, then ask whether the problem lines up with a time, a commit, an app version or a gating change, and whether other teams see the same thing. For known high-traffic events and big launches, prepare a risk plan, dedicated dashboards and levers for the worst case, and re-run your load and chaos tests first. The sev review stays blameless: a timeline to shorten time to detect and mitigate, a five-whys root cause, and tracked action items with dates, because untracked lessons are just stories.

## Who should watch

On-call engineers early in their pager career will get the most out of this, and team leads can lift the checklist straight into an onboarding doc. Seasoned SREs will recognise every pattern, but the retry arithmetic and the Plan B warning are good to have in someone else's words.

## Related Conf42 talks

- Julie Gunderson on [postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Einat Mahat on [effective practices for on-call heroes](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.
- Mandi Walls on [managing vendor incidents](https://www.conf42.com/Incident_Management_2024_Mandi_Walls_25_vendor_incidents_management) at the same event.

[Watch Zuodong Xiang's talk](https://www.conf42.com/Incident_Management_2024_Zuodong_Xiang_52_resilient_systems_amazon)

[Watch the talk on YouTube](https://youtu.be/gMyrTQ3QAUI).

## Watch the talk

[What can possibly go wrong: lessons in building resilient systems at Amazon and Meta](https://www.conf42.com/Incident_Management_2024_Zuodong_Xiang_52_resilient_systems_amazon) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
