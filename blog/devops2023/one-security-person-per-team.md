# Put the Sec in DevOps by upskilling one developer, not the whole team

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/one-security-person-per-team

In short: Greta Jocyte (Microsoft) at Conf42 DevOps 2023 on bringing a security mindset to dev teams with playbooks, threat modelling and automation

Most developers aren't trained in security, and sending a whole team on a two-week course isn't going to happen. Greta Jocyte, Senior Technical Program Manager at Microsoft, used her Conf42 DevOps 2023 talk to lay out a cheaper path: write down your engineering practices, threat model the big changes, automate the boring checks, and get at least one person on the team properly upskilled so the knowledge spreads from there.

Her team works in a code-with model, with Microsoft engineers building alongside customers' developers, so these are habits she has had to install in other people's teams, not just her own.

## How expensive is getting this wrong?

She sets the stakes with the IBM Security report for 2022: the average cost of a data breach globally is 4.35 million USD, rising to 5.57 million USD for organisations with high compliance failures. The figure that worries her more is time: "on average it takes 227 days for a team to be able to remediate that breach."

## Write the practices down

Her first recommendation is the least glamorous one: document your engineering best practices. She once joined a team with a high security bar that had never written any of it down, which made it hard to keep up and turned onboarding into chaos. Starting points she names are the OWASP Top 10, the SANS Top 25 and Microsoft's own CSE Engineering Playbook.

What goes in: a pull request policy (how many reviewers, how to write constructive review comments), logging and error handling, and a vulnerability management policy that says how long you have to fix a finding of a given severity and what the escalation path is when you can't. The question she wants every developer to ask before committing is whether they have reviewed those practices.

## Threat model before the security team does

Threat modelling should happen for any major architectural change, with a framework such as STRIDE or MITRE ATT&CK, and tools like OWASP Threat Dragon to walk you through it. Her story here is the best part of the talk. A customer required threat models for major changes, so her team documented a whole platform, held meetings with the customer's security team and waited for weeks, almost months. The answer: the security team couldn't do it, because they had only ever worked with on-premise systems.

So the team ran the threat model itself, using one or two people with expertise, checked it with a Microsoft security expert and handed it back. It built trust with the customer, and the developers kept thinking about hardening for the rest of the build. That is where her central tip comes from: "I also highly recommend that you upskill at least one developers that is able to go through a threat modeling exercise."

The engineer's checklist for any new component is short: is the data encrypted at rest, is it encrypted in transit, and who has access and how is that enforced?

## Automate, then ask what the tools miss

The automation list is practical: container and dependency scanning, static code analysis, git commit hooks with credential scanners (her demo uses git-secrets, installed with a single make install), automated secrets rotation and pre-built security frameworks instead of home-made auth. For container scanning she names Trivy, Aqua, the Dependency-Check plugin for SonarQube and Mend (formerly WhiteSource). Then the caveat: tools have gaps, so the developer question is what your automated tools are not catching.

## Your cloud defaults are not your cloud provider's problem

Infrastructure is the last pillar: Kubernetes security practices, runtime security and binary authorisation, and the cloud provider's security configuration. Security in the cloud is shared, and she calls out Azure directly: many Azure services ship with a setting that lets services from other tenants or subscriptions talk to yours, and she disables it on every customer engagement. She also warns against over-engineering, such as recommending VPNs to a junior team with a simple setup; a phased plan that the team can maintain beats a perfect one it can't.

## Who should watch

Team leads and engineering managers who want a starting plan for DevSecOps without hiring a security team. Security specialists will find it introductory; the threat-modelling story is worth the time either way.

## Related Conf42 talks

- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.
- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at Conf42 DevSecOps 2023.
- Simon Gurney on [subdomain hijacking](https://www.conf42.com/DevOps_2023_Simon_Gurney_subdomain_hijacking_vulnerable), from the same event.

[Watch Greta Jocyte's talk](https://www.conf42.com/DevOps_2023_Greta_Jocyte_put_sec_in_devops)

[Watch the talk on YouTube](https://youtu.be/YX6xFsRLfo8).

## Watch the talk

[Why Put Sec in DevOps – and How](https://www.conf42.com/DevOps_2023_Greta_Jocyte_put_sec_in_devops) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
