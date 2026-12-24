# What Red Bull's 20-minute car rebuild teaches incident response

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/formula-1-red-bull-incident-management-lessons

In short: Ricardo Castro (FanDuel / Blip.pt) at Conf42 SRE 2025 uses Red Bull's repair of Max Verstappen's crashed car in Hungary to teach incident management.

Max Verstappen crashed his Red Bull into the barrier on the way to the grid, and the team had about 20 minutes to make it raceable. At Conf42 SRE 2025, Ricardo Castro, Principal Engineer for SRE at FanDuel / Blip.pt, replayed that 2020 Hungarian Grand Prix incident clip by clip and pulled out the incident-management lessons software teams can copy.

It's a short, story-driven talk, and the most watchable entry in the SRE 2025 lineup if you want to explain incident response to someone who has never held a pager.

## Decide fast with a broken picture

The setup: wet track, formation lap, Max locks up while warming his tyres and hits the wall. A timer on the broadcast shows under 23 minutes left. Red Bull must choose between the pit lane, where every tool and part lives but Max starts last, and fixing the car on the grid, which means carrying the garage out there. No mechanic has seen the damage yet; they have telemetry and Max's description of a likely broken suspension.

They pick the grid. Ricardo's lesson is to act decisively without the full picture, to stop a small problem from becoming a big outage, and to accept that some of those calls will be suboptimal or plain wrong. Protect customers, revenue and trust first, and get comfortable with the discomfort.

## Calm voices, clear process

The next clips are mechanics asking for tools and parts. Nobody shouts. Who is doing what is spoken out loud. When an engineer asks for a front wing, the person coordinating points them back to the process.

Ricardo turns this into three practices:

- **Clear communication**: the right information to the right people at the right time, which prevents confusion and keeps stakeholders in the loop.
- **Clear processes**: predefined steps, planned and rehearsed before the incident, so response is fast and consistent.
- **Teamwork**: different skills on one problem, shared responsibility, no single hero.

The calmness clip is the best one. With under seven minutes left, Red Bull's Jonathan Wheatley asks for updates without raising his voice, knowing the car will be driven at over 300 km/h under heavy g-forces. Ricardo's takeaway is that calm teams make better decisions, and that toughness is trained through game days and chaos engineering, not discovered on the day.

## Skills you sharpen before you need them

Early in the incident, Red Bull concludes it has to do the repair faster than it ever has. That only works with deep technical proficiency, so the talk argues for teams that know their systems well and have the tools to act. Knowledge is the difference between a guess and a fix.

## Start with postmortems

The final lesson is the one Ricardo would begin with. F1 teams are known for brutal postmortems, run after good races as well as bad ones, and Mercedes-AMG publishes some of its own. He argues for blameless postmortems that dig for why, not just what, and use each incident to change process. Postmortems, he says, build the other capabilities over time, because every one is a lesson the team keeps.

The ending writes itself: the car was fixed in time and Max went from seventh on the grid to second at the finish.

## Who should watch

Incident commanders, new on-call engineers, and managers who need a ten-minute story to explain why process and calm matter. F1 fans get a bonus; non-fans won't be lost.

## Related Conf42 talks

- [Ramon Medrano Llamas on postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google).
- [Einat Mahat on creating on-call heroes](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices).
- [Julie Gunderson on postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture).

[Watch Ricardo Castro's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ricardo_Castro_what_can_we) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/s2O-zbLan9w).

## Watch the talk

[What Can We Learn from Formula 1 Incident Management](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ricardo_Castro_what_can_we) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
