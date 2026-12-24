# Plain SMS as the workhorse of population health outreach

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/sms-closes-population-health-care-gaps

In short: ZeOmega's Roja Perumandla at Conf42 Machine Learning 2025 on a HIPAA-compliant, event-driven SMS framework for closing care gaps between visits.

The cheapest channel in healthcare IT might also be the one that reaches the most patients between appointments. Roja Perumandla, director of professional services and client success at ZeOmega, a population health management company, argued at [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) that an SMS framework with intelligent message routing and an event-driven back end can close care gaps that portals and phone calls leave open.

It is a short, domain-first talk. The value is in the map of where care breaks down and which message fixes which break, more than in any model or code.

## The gaps are timing problems

Perumandla lists the usual suspects in population health: patients not sticking to treatment plans, missed appointments that break continuity of care, medication non-adherence, and social factors like food, transport and housing that never show up in the chart. Her sharpest number is about speed: traditional outreach, she says, reaches only 38% of patients within 24 hours, which is a long time when the intervention is time-sensitive. Another: traditional one-way channels reach only up to 62% of high-risk patients, and tell care teams little about what happens between visits.

The common thread is that care happens in clinic, and the problems happen at home.

## The architecture, layer by layer

The system she describes sits on four layers. A healthcare integration layer talks to EHRs over HL7 and FHIR interfaces and feeds quality reporting. A clinical message processing engine decides what goes to whom and when. A protected health information database holds the sensitive data. A compliance layer wraps it all for HIPAA. The talk abstract adds AES-256 encryption and multi-factor authentication, and claims 99.99% uptime, up to 50,000 clinical alerts per hour and delivery latency under 200 milliseconds.

The FHIR link is what makes it more than a reminder service: care gaps can be identified automatically from clinical data and turned into outreach.

## One channel, many care pathways

Most of the talk walks through use cases, each a structured message sequence rather than a single text:

- **Chronic disease:** for diabetes, pathways aligned with American Diabetes Association guidelines, with blood glucose monitoring prompts and adherence support.
- **Care transitions:** discharge instructions reinforced over several messages, follow-up appointment reminders with preparation steps, medication reconciliation check-ins, and post-discharge symptom assessments with alert thresholds that escalate to the care team.
- **Prevention:** risk-stratified cancer screening reminders, structured immunisation outreach and pre-visit guidance so wellness visits cover more ground.
- **Social determinants:** structured assessments that connect vulnerable patients with community resources; she cites up to 35% more patients connected.

There is a sensible equity argument underneath. Rural and low-income patients, with transport limits and inflexible appointment systems, are exactly the ones a text message can still reach, and tailored messaging can work around literacy and language barriers.

## About the numbers

The abstract lists a long set of outcome figures, including a 42% improvement in treatment-plan adherence, a 37% reduction in missed appointments and a 51% increase in medication adherence. The talk itself does not walk through how they were measured or over which populations, so read them as the speaker's reported results rather than a study you can reproduce.

## Who should watch

Engineers and product people building patient engagement, care management or health messaging, especially anyone integrating with EHRs over FHIR. If you came for machine learning internals, there aren't any: the intelligence here is in routing and clinical pathways.

## Related Conf42 talks

- [De-risking a legacy CRM migration for a governed Salesforce patient engagement platform](https://www.conf42.com/Feature_Flags_2026_Jaymin_Sutarwala_crm_migration_salesforce), Jaymin Sutarwala (United Therapeutics Corporation), Conf42 Feature Flags 2026
- [SRE and healthcare data compliance: balancing security and reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sidhartha_Velishala_sre_healthcare_data), Sidhartha Velishala (Humana), Conf42 SRE 2025
- [Enhancing healthcare chatbot transparency with explainable AI](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency), Abhishek Vajpayee (Metropolis Technologies), Conf42 DevSecOps 2024

[Watch Roja Perumandla's talk](https://www.conf42.com/Machine_Learning_2025_Roja_Perumandla_population_management)

[Watch the talk on YouTube](https://youtu.be/0BHrAHnZ-jU).

## Watch the talk

[Revolutionizing Healthcare Population Management: Using SMS Tech to Boost Engagement & Outcomes](https://www.conf42.com/Machine_Learning_2025_Roja_Perumandla_population_management) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
