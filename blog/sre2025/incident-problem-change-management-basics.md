# Incident, problem and change management, and surviving the bridge

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/incident-problem-change-management-basics

In short: Shaalmali Raychaudhury of PayPal at Conf42 SRE 2025 on how incident, problem and change management fit together, plus tips for tough bridges and interviews.

A user who has lost access to a tool will often file it as a priority-one incident. At Conf42 Site Reliability Engineering (SRE) 2025, Shaalmali Raychaudhury, an SRE at PayPal, used that everyday mix-up to open a clear tour of how incident, problem and change management connect, then added the practical bits nobody teaches graduates: how to handle a difficult incident bridge, and how to interview for SRE roles.

This is a foundations talk, and it says so. If you have run an incident program for years, you will know the model. If you are new to SRE or incident management, or you are the person explaining it to new hires, it is a tidy reference.

## Three processes, one loop

Shaalmali's model is a loop. **Incident management** restores service fast and within agreed SLAs; think of it as the emergency response team. Access requests are request tickets, not incidents, and keeping the two apart protects the queue. **Problem management** steps back to find root causes through RCA and to ship permanent fixes or workarounds; her example is repeated server outages that incident response patches each time until problem management traces them to a misconfigured application. **Change management** then gets that fix into production safely, with risk assessment and phased, tested rollouts (a database upgrade staged across environments, in her example), so the cure doesn't cause the next incident.

## Make priority mean the same thing to everyone

Her incident tips are short and correct. Standardise logging, categorisation and priority so a P1 for one engineer is never a P3 for another. Automate communications and escalation, because writing manual updates mid-bridge eats the time you need to hit SLAs. Review SLAs and priority matrices as the business changes, and chase the RCA actions assigned to other teams so their deadlines don't quietly slip.

## The bridge is a people problem

The section on difficult bridges is where her own experience shows. Understand the actual impact first: requesters often push for P1, and if the impact doesn't match the priority matrix, explain why rather than just flipping the label. Keep empathy even when the issue isn't yours or isn't urgent, and point people to next steps instead of leaving them stranded. And hold boundaries: when someone pushes back on priority rules and escalation procedures, be assertive so time goes where the impact is.

## Interview advice for new SREs

She closes with tips for fresh graduates: ask the recruiter as many questions as you need to understand the role (SRE means different things at different companies), research your interviewers where you can, prefer short focused courses on the job's required skills over week-long tutorials, and be honest about what you don't know.

## Who should watch

Graduates and career changers heading into SRE or incident management, new incident commanders, and team leads who want a crisp explainer of how the three processes hand off to each other. Seasoned responders can skip to the bridge section.

## Related Conf42 talks

- [Dor Amram on a team that rises from crisis](https://www.conf42.com/Incident_Management_2023_Dor_Amram_rise_crisis_growth_improvement), using incidents for growth.
- [Andre Carvalho on getting insights out of incident management reports](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports), the data side of problem management.
- [Lauren Hayward Schaefer on levelling up your technical career by writing](https://www.conf42.com/Python_2023_Lauren_Hayward_Schaefer_level_up_technical_career_writing), more career advice for engineers.

[Watch Shaalmali Raychaudhury's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Shaalmali_Raychaudhury_navigating_sre_incident)

[Watch the talk on YouTube](https://youtu.be/RcHb1TkmPBk).

## Watch the talk

[Navigating SRE/Incident Management](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Shaalmali_Raychaudhury_navigating_sre_incident) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
