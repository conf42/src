# Cybersecurity scales with the size of the company, not the size of the threat

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/a-ciso-asks-are-we-safe

In short: Gordon Rudd (Stone Creek Coaching) at Conf42 Python 2021 on why company size and maturity, not a vendor list, should shape a cybersecurity program

Gordon Rudd, CEO of Stone Creek Coaching and a former CISO who started out writing Fortran, used his Conf42 Python 2021 talk to argue that there is no one-size-fits-all security program: a mom and pop shop and a trillion dollar corporation need different tools, different processes and a different idea of what enough looks like. The useful part is the scaffolding he hangs that on, from a five-level maturity model to the one question every board actually asks.

It is a management talk at a Python conference, and he knows it. Python shows up as the tool security teams reach for when they need to find one drop of bad data in a lake of logs, and as the reason programmers are part of the security team whether they signed up or not.

## Why is everyone still building castles?

His framing device is the castle doctrine: inner walls, watchtowers, limited entry, a DMZ. We have built defences that way for a thousand years and the model still holds. The layers are what matter. Take incoming email: three or four products may touch one message, so when one layer misses a bad actor, another catches it.

The first layer is the perimeter kit (web application security, content filtering, firewall, VPN, intrusion prevention). The second is threat intelligence, vulnerability assessment and patch management, which only work together if you know every asset on the network. The third is encryption: data, email and devices. On top he puts behavioural analytics, because a bad actor can sit on a network for roughly 280 days before exfiltrating anything. That is a long window to spot them, if something is watching.

## How big are you, really?

The spine of the talk is a capability maturity model mapped onto network size. Level one is the small shop with a router, wifi and a firewall, held together by what he calls competent people and heroic efforts. Level three brings standardised processes, log collection and a SIEM. Level four is the campus, with Active Directory in both its hosted and Azure flavours, and quantitative management. Level five is mergers, outsourced departments and walled-off teams for regulatory reasons.

Picking tools is then a matter of four points of alignment: economics, talent, existing equipment and function. He has seen plenty of organisations replace software that already did the job because nobody took the class. And the economics are blunt: an asset worth a dollar might deserve ten cents of protection, not a dollar.

## What does the board want to hear?

This is the section worth the price of admission. After years of governance committee meetings, his conclusion is short.

> "The bottom line is the men and women that make up your board of directors and your senior management team want to know one thing, are we safe?"

Gordon Rudd said that at Conf42 Python 2021, and the reporting cadence follows from it: the board or a board committee quarterly if not monthly, the CEO monthly or as needed, the C-suite and department heads with threats, vulnerabilities and patch status layered on. For the risk appetite, ask the CFO what counts as a material loss. At the bank where he worked, the answer was $25,000 in his first week and $300,000 in his last, which set the line for what needed mitigating.

## The war stories

The numbers he brings are vivid. A three to five billion dollar bank sees around 500 million bad actors pass its firewall a year. His first asset inventory at an 800-person company came back with something like 8 million assets, mostly every Adobe Reader since the dawn of time baked into the desktop image. He also admits clicking on his own team's phishing test during a crunch and getting sent straight to extra training, which is the correct outcome and a decent argument for running those tests at all.

He closes with a clock: justify technology every 18 months, train for five days every 90, a Monday 8am meeting where the team says what is on its calendar, daily vulnerability assessments, annual risk assessments. Programmers get a specific ask: learn the OWASP model, because everything grows a web interface eventually.

## Who should watch

Engineers moving toward security leadership, and Python developers who want to see their code from the CISO's chair. If you want exploits or code, this is not that talk.

## Related Conf42 talks

- Gordon Rudd again, on [the CISO's 30-60-90 day plan](https://www.conf42.com/Golang_2021_Gordon_Rudd_306090dayplan_careerdevelopment_ciso_career_mapping_ciocareermapping_cyberse) at Conf42 Golang 2021.
- Ilan Finkelstein and Pieter VanIperen asking [whether the CISO role is dead](https://www.conf42.com/DevSecOps_2024_Ilan_Finkelstein_Pieter_VanIperen_ciso_dead_what) at Conf42 DevSecOps 2024.
- Michal Davidson on [the domains of cybersecurity](https://www.conf42.com/DevSecOps_2023_Michal_Davidson_cybersecurity_security_domains) at Conf42 DevSecOps 2023.

[Watch Gordon Rudd's talk](https://www.conf42.com/Python_2021_Gordon_Rudd_cybersecurity_scalability_sustainability_ciso)

[Watch the talk on YouTube](https://youtu.be/04dSp07n8iM).

## Watch the talk

[Scalable, Sustainable Cybersecurity for Any Size Organization](https://www.conf42.com/Python_2021_Gordon_Rudd_cybersecurity_scalability_sustainability_ciso) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
