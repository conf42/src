# Start DevSecOps with performance goals, training money and nicer words

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/devsecops-program-goals-budget-word-marketing

In short: Josh Hankins, Consulting CISO at CBTS, at Conf42 DevOps 2025 on launching DevSecOps with goals, training budget, champions and evaluation points.

The hardest part of a DevSecOps program isn't the scanner, it's getting developers to care before the deadline does. At Conf42 DevOps 2025, [Josh Hankins](https://www.conf42.com/DevOps_2025_Josh_Hankins_devsecops_program_start), Consulting CISO at CBTS, told the story of standing up a DevSecOps program from scratch in an enterprise, and his playbook is mostly organisational: get security into managers' goals, pay for the training yourself, and rename the tollgates.

This is a leadership talk from someone with nearly 30 years in the field. There's very little tooling, and that is the point.

## Make security part of the performance review

Hankins framed the whole program around one line he repeated everywhere: secure coding is a form of code quality. Developers weren't being handed a new way of working, just asked to ship fewer defects.

Then he removed the standard excuses one by one. The no-time excuse went away when he worked with the VPs of software development to cascade security into annual goals and objectives, and even supplied sample SMART goals such as how many insecure code findings a team fixed before production. The no-money excuse went away when he went to finance and secured a separate training budget, so it came out of neither his team's budget nor engineering's. His observation about calibration meetings is dry and true: nobody ever got a failing review for fixing insecure code before it shipped.

## Training that developers actually finish

The education track evolved over three years, and he's candid about what didn't work. A two-day, on-site web app pen-testing class for 40 to 50 developers had solid content, but asking developers to think like pen testers suits only one or two people per room. A remote version split into four-hour afternoons went down better. The winner was an asynchronous Application Security Foundations course written by a developer for developers, followed by a secure coding principles class, with the author later brought in for a virtual fireside chat.

Around that he ran a monthly Hack Club lunch-and-learn on the OWASP Top 10, weekly DevSecOps office hours, and eventually handed both to people on his team as leadership practice.

## The star chamber and the Grafana dial

The secret sauce, he says, was matrix teams. A cross-functional group he called the star chamber (engineering, developer services, SREs, platform and IT security) drove the program behind the scenes. A security champions program spread the message through dev workstreams. And instead of building new paths, he folded secure coding principles into the existing developer services team's paved roads.

The measurable bits: in year one, all revenue-generating applications were compliant with the SAST tool's build-breaker by July. Exceptions became an automated, time-limited process inside the ticketing system, which also told his team where to tighten firewall, WAF or SIEM controls. A simple Grafana dashboard (green good, yellow not so good, red bad) let teams click through to the finding and to the colleague who had fixed a similar one. Announcing the dashboard with a countdown to the executives did the rest.

## Word marketing is a real control

His favourite lesson: call them evaluation points, not tollgates, because nobody likes paying a toll. Same check, less resistance. He closes on SBOMs and the 2021 executive order as the next maturity step, using libcurl CVEs to show how an SBOM turns a hunt for affected systems into a lookup.

## Who should watch

Security leaders and engineering managers about to launch a program, or rescuing one that developers ignore. If you want tool comparisons, look elsewhere.

## Related Conf42 talks

- [Marek Najmajer and Aleksander Baranowski on vulnerability risk assessment beyond SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023
- [Craig Risi on building automated quality gates into CI pipelines](https://www.conf42.com/Site_Reliability_Engineering_2023_Craig_Risi_automated_quality_gates_ci_pipelines) at Conf42 SRE 2023
- [Julio Cesar Fernandez Munoz on secure coding in iOS](https://www.conf42.com/Mobile_2022_Julio_Cesar_Fernandez_Munoz_secure_coding) at Conf42 Mobile 2022

[Watch Josh Hankins's talk](https://www.conf42.com/DevOps_2025_Josh_Hankins_devsecops_program_start)

[Watch the talk on YouTube](https://youtu.be/9sUvLoaj4Sg).

## Watch the talk

[How to Start a Successful DevSecOps Program](https://www.conf42.com/DevOps_2025_Josh_Hankins_devsecops_program_start) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
