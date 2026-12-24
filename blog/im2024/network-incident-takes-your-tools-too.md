# When the network goes, it takes your monitoring with it

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/network-incident-takes-your-tools-too

In short: Maksim Kupriianov (Meta) at Conf42 Incident Management 2024 on why network incidents cascade, and the out-of-band prep that keeps you able to respond

The worst part of a network incident is not the outage, it is that your dashboards, your SSH and your team chat all ride on the network that just broke. At Conf42 Incident Management 2024, Maksim Kupriianov, Production Engineer at Meta and a former SRE and long-time system administrator, explains why network incidents were the most devastating ones he has seen, and what to build before one hits: redundancy, an out-of-band management network, monitoring and playbooks you can reach from outside, and regular drills.

It is a practical, experience-driven talk that sits squarely in the incident management track, with as much on human behaviour during the chaos as on routers.

## What counts as a network incident?

His definition: an unexpected event that disrupts or degrades critical network services, hurting their availability, integrity or performance. The interesting part is the list of what counts as critical: DNS, DHCP, routing, VPN and NTP/PTP; firewalls, IDS/IPS, certificate centres and physical access control; directory services for authentication and authorisation; cloud and container orchestration; and the load balancers, web servers and CDNs that deliver traffic.

These incidents almost always cascade. When a DNS server fails, everything that depends on DNS starts to misbehave. "By the way, please never depend on DNS," Kupriianov said at Conf42 Incident Management 2024, adding the realistic caveat that plenty of services still do. Then you lose access to your monitoring and diagnostics, usually fast, while everybody in the company asks what is going on.

He backs it with a list of big-name outages: Cloudflare in July 2020 (20 minutes, a router misconfiguration), Google Cloud in December 2020 (authentication, about 50 minutes), Microsoft Azure and Teams in March 2021 (3 hours, Active Directory), Fastly in June 2021 (1 hour, a bug triggered by a customer configuration), Facebook in October 2021 (6 hours) and AWS in December 2021 (6 hours 30 minutes). His conclusion: "In the IT world, network incidents are as certain as sunrise."

## How does one actually unfold?

The triggers are varied: failing power supplies or line cards, a CPU that silently corrupts data, software bugs and unsupported scenarios, misconfiguration, attacks, fibre cuts, and in one case from his own career, an animal that got into a transformer and caused a fire and a power outage. From his marketplace years he adds Black Friday, when you are only as safe as your capacity planning.

Then comes the cascade. Interdependent systems fail, such as everything behind authentication. Applications retry, the callers of those applications retry too, and the wave of requests finishes off whatever was still standing: a server built for a hundred requests a minute does not survive a million. Links saturate. Monitoring goes dark or floods you with alerts, remote access disappears, and the chat tool you would coordinate in may be down too.

He flags a security trap: the temptation to open a firewall hole or disable it to get things working. Attackers wait for exactly that. Lowering the security level during an incident is, in his words, very bad practice.

## What should exist before it happens?

- **Redundancy**, including geographic, for the external events no router config can fix.
- **An out-of-band management network**, so the alternative is not driving to the data centre with a console cable.
- **Backups and failover**, with backups stored away from the systems they protect.
- **Continuous audits and health checks**: network assessments, hardware maintenance, capacity planning. Not a PDF of green ticks.
- **A subset of monitoring reachable out of band**, for example general health metrics exported to a rented service elsewhere.
- **Playbooks and network docs kept outside your network**, and checked regularly, because people forget the alternative password and where they stored it.
- **Drills**: turn off DNS in one location and watch what happens.

## How do you behave when everything goes dark?

Stay calm first; panic makes everything slower. Gather information from logs, out-of-band access and user reports, and determine the scope. Appoint an incident manager as the single point of contact who tracks state and talks to stakeholders while engineers dig. Have a secondary communication channel that everyone already knows how to join; he has seen incidents where people could not even find a colleague's phone number. Tell stakeholders plainly, without jargon. Prioritise critical services, decide what can wait, find the root cause, make a plan and stick to it.

His pitfalls are the usual suspects, and still common: rushing without a plan, poor communication, skipping procedures that exist for security or legal reasons, fixing symptoms instead of the root cause, and burning out the team on a long incident instead of rotating people. Afterwards, run a post-incident review and update the runbooks, or wait for history to repeat itself.

## Who should watch

SREs and network engineers, and incident commanders who have never had to run an incident without their usual tools. If your playbooks live only on the wiki inside your network, start here.

## Related Conf42 talks

- Ravi Theja Kambhampati on [routing and switching foundations for incident management](https://www.conf42.com/Incident_Management_2024_Ravi_Theja_Kambhampati_38_network_resilience_scalability), from the same event.
- Mandi Walls on [managing vendor incidents](https://www.conf42.com/Incident_Management_2024_Mandi_Walls_25_vendor_incidents_management), also at Conf42 Incident Management 2024.
- Sunil Govindankutty on [network fault injection on Amazon ECS](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments) at Conf42 Chaos Engineering 2025.

[Watch Maksim Kupriianov's talk](https://www.conf42.com/Incident_Management_2024_Maksim_Kupriianov_solving_network_incidents)

[Watch the talk on YouTube](https://youtu.be/sOQPuBzefIU).

## Watch the talk

[Network Incidents: What to Know Before the Chaos Strikes!](https://www.conf42.com/Incident_Management_2024_Maksim_Kupriianov_solving_network_incidents) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
