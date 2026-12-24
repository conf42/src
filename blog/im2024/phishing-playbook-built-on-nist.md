# Write the incident playbook before the incident writes it for you

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/phishing-playbook-built-on-nist

In short: Chinyere Chinekezi (Sapphire) at Conf42 Incident Management 2024 on building security incident playbooks on NIST phases, with a full phishing example

Security teams spend most of their time building controls to stop incidents, and then the incident happens anyway. Chinyere Chinekezi, an XDR security analyst at Sapphire, argued at Conf42 Incident Management 2024 that the difference between chaos and a clean response is a written playbook: a trigger, steps, owners and a communication plan, mapped onto the NIST incident response phases. She closes with a worked phishing playbook you could adapt on Monday.

This is a foundations talk for security and operations teams, structured and practical, with a good tool map at the end.

## What problem is a playbook solving?

She opens with the scene everyone knows: a major security issue, time running out, people scrambling and communications falling apart. "But the reality is that the incident happens or will happen," Chinyere Chinekezi said at Conf42 Incident Management 2024.

Her list of what goes wrong without one: no clear procedure, so people work on assumptions and make mistakes; poor categorisation and prioritisation, so the team chases the least important incident first; missing tools; inadequate training; and broken communication and collaboration.

A playbook is a detailed, structured set of procedures for detecting, responding to and recovering from a specific kind of incident. Organisations need several, chosen by their threats, size and line of business: ransomware, data breach or loss, malware, denial of service, insider threat, social engineering, website compromise and zero-day vulnerability are her starting list.

## How do you build one?

Her recipe, in order:

1. **Define what counts as an incident** for your organisation, using penetration testing and vulnerability assessments to find your real weaknesses. That is also what lets you set severity and priority sensibly.
2. **Create a reporting checklist**, a template for initial details, steps taken and outcomes.
3. **Define clear procedures** to detect, investigate and prioritise by severity and impact.
4. **Establish roles and responsibilities**, so escalation is obvious.
5. **Develop communication plans**, internal and external.
6. **Test** with a tabletop exercise.
7. **Refine** based on the gaps the exercise exposed.

Every playbook then has four elements: initiating conditions (the trigger), process steps, roles and responsibilities, and a communication plan. The steps differ per playbook, since a phishing response and a malware response flow differently.

## What does a real playbook look like?

Her example: a large financial institution hit by a sophisticated phishing campaign aimed at stealing data and getting into company systems. The trigger is an employee reporting a suspicious email, or the security team spotting unusual login attempts.

- **Detection:** verify the phishing attempt by checking the indicators (malicious links, attachments, impersonated domains) against threat intelligence such as Recorded Future, Shodan or AbuseIPDB.
- **Containment:** block the sender address and malicious domain organisation-wide, quarantine affected mailboxes and isolate compromised systems, revoke access granted through stolen credentials, and tell employees not to click.
- **Eradication:** scan affected endpoints, search email logs for anyone else who received or interacted with the message, reset passwords and enforce MFA on compromised accounts.
- **Recovery:** confirm accounts and devices are clean, restore affected data, and simulate the phishing exploit again to verify containment.
- **Post-incident:** document what happened and what the response did, find out how the email got past the controls, tighten filters and run awareness training using the incident itself as the example.

## Which tools automate it?

She maps the stack by category: SIEM (Splunk, IBM QRadar, ArcSight), EDR (CrowdStrike Falcon, Carbon Black, Microsoft Defender for Endpoint), SOAR (Microsoft Sentinel, FortiSOAR, Rapid7 InsightConnect), incident management systems (TheHive, IBM Resilient, Palo Alto Networks Cortex XSOAR) and threat intelligence platforms. Her caveat is that automation does not replace human intelligence: an analyst still has to look at the behaviour and decide whether an alert is a true or a false positive.

The pitfalls she warns about are short and blunt: outdated playbooks (attackers change tactics, so playbooks need updating too), untested processes and tools, and poorly defined communication so nobody knows who to escalate to.

## Who should watch

Security analysts and SOC leads writing their first playbooks, and SRE teams who want to see how security incident response lines up with their own runbooks. If you already run SOAR-driven playbooks at scale, the phishing example is still a decent sanity check.

## Related Conf42 talks

- Anurag Gupta on [using generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.
- Mikhail Baranov on [cutting costs with strategic security initiatives](https://www.conf42.com/Incident_Management_2024_Mikhail_Baranov_29_cybersecurity_costs_initiatives) at the same event.
- Victor Onyenagubom on [cyber-awareness in incident management](https://www.conf42.com/Incident_Management_2024_Victor_Onyenagubom_47_incident_cyber_awareness), also at Conf42 Incident Management 2024.

[Watch Chinyere Chinekezi's talk](https://www.conf42.com/Incident_Management_2024_Chinyere_Chinekezi_12_incident_playbooks_response)

[Watch the talk on YouTube](https://youtu.be/LKDm43jhu9c).

## Watch the talk

[Master Incident Response: Elevate Efficiency with Playbooks](https://www.conf42.com/Incident_Management_2024_Chinyere_Chinekezi_12_incident_playbooks_response) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
