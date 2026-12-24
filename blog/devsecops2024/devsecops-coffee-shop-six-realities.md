# DevSecOps explained as a coffee shop, then the six things that go wrong

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/devsecops-coffee-shop-six-realities

In short: Joshua Arvin Lat and Raphael Joseph Rosario (NuWorks Interactive Labs) at Conf42 DevSecOps 2024 on six realities of rolling out DevSecOps and their fixes

A coffee shop can open without CCTV. It just won't stay open long once someone notices. Joshua Arvin Lat, CTO of NuWorks Interactive Labs, and his colleague Raphael Joseph Rosario, IT Supervisor there, used that picture at Conf42 DevSecOps 2024 to introduce DevSecOps, then spent the second half on the six realities teams hit when they actually roll it out, each with a reality, a challenge and a fix.

This is an introductory talk, delivered as a two-hander (they call each other "Sir Arvs" and "RJ"). It suits people starting a DevSecOps programme more than people three years into one.

## What does a coffee shop have to do with a pipeline?

The analogy maps cleanly. Developers are the interior designers: they lay out the bar, tables and chairs for a smooth customer experience, and can leave blind spots if nobody thinks about security. Security is the CCTV, watching for theft and suspicious activity. Operations is the shop manager who makes sure the cameras actually record and the footage is stored.

The extensions are the useful part. Automation is motion detection: nobody watches every hour of footage, the system flags unusual activity, the way automated tests flag vulnerabilities before they get serious. Monitoring is reviewing the footage for patterns, like a door that keeps being left open. And a tight budget is the shop that can only afford basic cameras, which is the honest version of most security tool selection.

The pipeline section is a quick tour: CI builds and tests every push, CD packages and ships, security scanning checks for vulnerabilities, insecure dependencies and policy compliance along the way, and operations monitoring tracks health and alerts after deploy.

## The six realities, and what to do about each

Joshua Arvin Lat takes the second half, and it's the reason to watch. Each item follows the same pattern.

**1. Resistance to change.** Breaking down silos is hard. "Developers may view security as a blocker," he said at Conf42 DevSecOps 2024, while security teams are used to working alone. Fix: cross-team communication, training, shared responsibility, and small early wins you can celebrate, with key stakeholders involved from the start.

**2. Speed versus security.** The perception that security slows delivery is not entirely wrong: the early stages do feel slower while checks are embedded. Fix: lightweight automated checks that run in the background and give fast feedback.

**3. Integration challenges.** CI/CD, scanning and monitoring mean many tools, and legacy systems make tool overload worse. Fix: start with a few key tools and automate the critical security checks first.

**4. Developers without security expertise.** And security teams who don't know development workflows. Fix: secure coding training, and security champions inside the development team.

**5. Legacy systems.** Many have no APIs and no automated tests, so they don't drop into a modern pipeline. Fix: modernise gradually, adding APIs or wrapping them in automation where you can.

**6. Budget and resources.** New tools, training and maybe staff cost money. Fix: start with open source tools, scale up gradually, and justify further spend with the cost savings from fewer vulnerabilities and faster releases.

## Is the advice new?

Not really, and it doesn't try to be. The value is the structure: six named failure modes, each with a concrete first move, which is roughly the slide you need when someone asks why the DevSecOps rollout stalled. The pattern of fixing culture with small wins and champions before buying more scanners is the right order.

## Who should watch

Team leads and engineering managers starting a DevSecOps rollout, and developers who want a gentle introduction to why the security team keeps adding pipeline steps. Practitioners after tooling depth can skip it.

## Related Conf42 talks

- Kuldeep Deshwal on [building a security culture in teams](https://www.conf42.com/DevSecOps_2025_Kuldeep_Deshwal_culture_teams_secure) at Conf42 DevSecOps 2025.
- Christopher Harrison on [changing culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.
- Anaïs Urlichs on [cloud native security and SRE culture](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture) at Conf42 DevSecOps 2022.

[Watch Joshua Arvin Lat and Raphael Joseph Rosario's talk](https://www.conf42.com/DevSecOps_2024_Joshua_Arvin_Lat_Raphael_Joseph_Rosario_devsecops_roadmap_integration)

[Watch the talk on YouTube](https://youtu.be/diDyK-tLZA8).

## Watch the talk

[Breaking Down Silos: A DevSecOps Roadmap for Scalable Security Integration](https://www.conf42.com/DevSecOps_2024_Joshua_Arvin_Lat_Raphael_Joseph_Rosario_devsecops_roadmap_integration) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
