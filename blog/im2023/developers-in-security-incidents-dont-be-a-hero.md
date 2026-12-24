# In a security incident, the developer's job is to not be the hero

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/developers-in-security-incidents-dont-be-a-hero

In short: Tanya Janca (We Hack Purple) at Conf42 Incident Management 2023 on the five things developers must do, and not do, during a security incident

The most helpful thing a developer can do in a security incident is often the least heroic: call the security team, stay reachable, and touch nothing. At Conf42 Incident Management 2023, Tanya Janca, Founder and CEO of We Hack Purple and known online as SheHacksPurple, boiled her incident response training for IT staff down to five rules, each illustrated with a story from her years responding to incidents.

The stakes are set early. "Security incidents are the most expensive way to deal with a vulnerability," Tanya Janca said at Conf42 Incident Management 2023. She adds that it's also the most time-consuming, scary and humiliating way.

## Why train developers in incident response at all?

Janca used to do AppSec full time, and she watched well-meaning people break things, destroy evidence and make investigations much harder. So she and her colleagues trained the whole IT department: help desk, system administrators and developers, on what an incident looks like and when to call. Afterwards, she says, incidents cost less, went more smoothly, did less damage to the organisation's reputation, and relations with other teams improved.

She separates two terms. A security event is when something strange is happening and you suspect a problem, so it needs triage. A security incident is when you're certain something bad has happened or is happening. Finding your company's data for sale on the dark web is an incident, no triage needed.

## The five rules

1. **If you see something, tell the security team.** A manager once called her in a panic because his sensitive USB drives had vanished from a locked drawer. A secure courier had collected them while he was at lunch. She praised him for following the policy: "I'd rather a false positive anytime over a false negative." Her developer-specific example is an API that keeps crashing or slowing down for no clear reason, which could be a bot or a brute-force attack. Call security; they can usually tell you quickly whether it's a security problem.
2. **Don't leave without telling us.** During one incident a developer's app had cross-site scripting and was being actively exploited. She left to brief her bosses, came back 45 minutes later, and he had gone to catch his bus. He wasn't on call, nobody had his number, nobody else had permission to push a fix, and there was no WAF or CDN in front of the app. It was attacked all night while she watched, unable to stop it.
3. **It's an emergency, so treat it as top priority.** No regular team meetings, no lunch, no other deadline first. If your boss objects, send them to the security team.
4. **Follow need to know.** Don't tell anyone who doesn't need the details, your boss included. They may know you're working on an incident; anything more comes from the security team.
5. **Don't try to manage it yourself.** This one gets two stories.

## The concrete building with malware

She arrived late after a dentist appointment to find the C-level executives in a meeting room, panicking. A help desk worker had decided to run the incident himself and told them the company's second building was infected with malware. "That building is made of concrete. It does not have malware," she told them. The real cause: the building's head had banned watching the Winter Olympics, so 80 to 90% of the staff were streaming figure skating at their desks and the internet connection gave up. Because the executives had told their admins, the rumour ran for months, people wanted to evacuate, and it took her three days to get the incident back under control.

## Chain of custody is not a detail

The second story comes with a trigger warning and no graphic detail. At an office where her mentor once worked, a help desk technician investigating on his own came across images of child abuse, deleted material and only then called security. He had broken the chain of custody, so none of it counted as legal evidence and the offender went free. Four years later the technician was still in therapy. Incident responders accept that risk and know how to collect evidence, when not to look and when to call the police. Developers never agreed to carry that.

## Who should watch

Every developer, sysadmin and help desk engineer who might be first to notice something odd, and every security team that wants a ready-made briefing for them. It's an accessible talk, and the stories will stick long after the list fades.

## Related Conf42 talks

- Robert Ross on [the incident response process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process) at Conf42 Chaos Engineering 2021.
- Christopher Haller on [Atomic Red Team and closing the gap with threat actors](https://www.conf42.com/Incident_Management_2023_Christopher_Haller_atomic_red_team_threat_actors) at the same event.
- Einat Mahat on [creating on-call heroes](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices), also at Conf42 Incident Management 2023.

[Watch Tanya Janca's talk](https://www.conf42.com/Incident_Management_2023_Tanya_Janca_incident_response_developers)

[Watch the talk on YouTube](https://youtu.be/g5Lg5D0f1p4).

## Watch the talk

[Incident Response, for Developers](https://www.conf42.com/Incident_Management_2023_Tanya_Janca_incident_response_developers) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
