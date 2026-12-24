# Incident response borrowed from wildfire crews, minus the panic

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/incident-command-without-the-panic

In short: Daniel Afonso of PagerDuty at Conf42 DevOps 2025 on incident command roles, clear severity definitions, checklists and the executive swoop.

The fastest way to make an outage longer is to have nobody in charge of it. At Conf42 DevOps 2025, Daniel Afonso, senior developer advocate at PagerDuty, walked through the incident response process PagerDuty runs on itself. It is built on the Incident Command System that firefighters created after the 1970s Southern California wildfires, and his point is that the structure, more than heroics, is what turns chaos into calm.

The talk is a practical tour of process, with no product demo. If your team already has an incident commander rota and a postmortem habit, it's a good calibration check. If it doesn't, it's a starter kit.

## Define "incident" before production defines it for you

Daniel's first step sounds almost too obvious: agree on what an incident is. Ask around and different companies, and often different teams, give different answers. PagerDuty's version is any unplanned disruption or degradation of service that is actively affecting customers' ability to use the product. A major incident is any incident that needs a coordinated response between multiple teams.

The useful advice is to tie both to business metrics, not host metrics. A high CPU reading tells you how a piece of equipment is doing. PagerDuty watches outbound notifications per second; he suggests orders per second as the Amazon-style equivalent and stream starts for Netflix. A threshold such as more than 100 errors per minute, or more than 5 percent of customers affected, ends the argument over whether this is really a major incident before it starts, which matters, because nobody wants that debate while the house is on fire.

Crossing that line also changes the rules. Practices that would be unacceptable in normal operations, like shipping a fix without tests, can become the right call during a major incident. And a wrong decision beats no decision: it at least gives you new information.

## Make triggering cheap, then follow the same loop

PagerDuty triggers automatically where reliable business metrics exist, and also lets any human trigger a response with a chat command. Lowering that barrier, Daniel says, speeds up resolution dramatically; if customer support is suddenly flooded, nobody should wait for the alarm. Flashing lights or a mariachi band are also acceptable, he notes, as long as the mechanism is fast and available to everyone.

From there the loop is fixed: triage, mobilize, resolve, prevent.

## The incident commander outranks the CEO

The roles are where ICS earns its keep. The incident commander is the single source of truth and approves every action, and they don't need deep technical knowledge, only command of the process. A scribe keeps the timeline in a dedicated Slack channel so anyone can read status without joining the call. A deputy is the commander's right hand, not a spectator. Internal and customer liaisons handle communication, including the status page. Subject matter experts, paged first, do the fixing.

Preparation is drill work. PagerDuty runs Failure Fridays, treats some low-severity incidents as major ones for practice, and keeps checklists the way pilots do, because stressed people forget steps. Then comes the post-incident review, which Daniel credits for how the process improved over the years.

## The executive swoop

The most fun section covers pitfalls, led by the executive swoop. An executive drops in asking for a fix within 10 minutes, or a list of impacted customers right now, or tells responders to do something big. None of it is malicious, and all of it pulls people off the fix. The commander's counter is polite and effective: ask whether they wish to take command. Most don't. The prevention is boring and works: regular stakeholder updates, internally every 30 minutes or right after a change.

Other traps on his list: red herrings (everyone blames the network, nobody checks the recent deploy), debating severity mid-call, all-hands-on-deck calls, keeping people on the bridge at 3am when they're no longer contributing, and reading silence as a lack of progress.

## Who should watch

Engineering managers setting up a first on-call process, SREs who keep ending up as the accidental incident commander, and anyone who has watched an executive join a bridge and felt the temperature rise. Teams with a mature ICS-style process will recognise most of it; the pitfalls section is still worth the time. Daniel also points to PagerDuty's open incident response guide at response.pagerduty.com for the full version.

## Related Conf42 talks

- Robert Ross's [Incident Ready: How to Chaos Engineer Your Incident Response Process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process) is the natural next step after Failure Fridays.
- Julie Gunderson's [Postmortems, Continuous Learning and Enabling Blameless Culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) goes deep on the "prevent" step.
- Einat Mahat's [Creating On-Call Heroes: Strategies for Effective On-Call Practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) covers the people who get paged first.

[Watch Daniel Afonso's talk](https://www.conf42.com/DevOps_2025_Daniel_Afonso_incident_response_effective)

[Watch the talk on YouTube](https://youtu.be/spcGidcmb4w).

## Watch the talk

[Don't Panic! Effective Incident Response](https://www.conf42.com/DevOps_2025_Daniel_Afonso_incident_response_effective) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
