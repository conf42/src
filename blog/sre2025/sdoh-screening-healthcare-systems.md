# Building social determinants of health into clinical workflows

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/sdoh-screening-healthcare-systems

In short: Roja Perumandla of ZeOmega at Conf42 SRE 2025 on screening, data standards and partnerships that bring social determinants of health into care systems.

A patient who misses three appointments may not have a compliance problem; they may not have a car. At Conf42 Site Reliability Engineering (SRE) 2025, Roja Perumandla, Director of Professional Services and Client Success at ZeOmega, made the case for treating social determinants of health (SDOH) as a systems problem: screen for them in a standard way, wire the results into clinical workflows and data platforms, and measure the outcomes.

Be clear on scope before you press play: this is a healthcare operations talk, not an SRE talk in the infrastructure sense. The engineering content is about data standards, integration and rollout, and the reliability framing is mostly in the abstract. For engineers building health platforms, that is exactly the useful part.

## Five factors, one standard screen

Roja focuses on five determinants: housing, food security, interpersonal safety, transportation and utilities. She ties each to care. Unstable housing links to more emergency visits and delayed care; food insecurity, which she puts at 10.2% of US households, makes chronic disease harder to manage; she cites 3.6 million Americans missing medical appointments because of transport; and without power, water or connectivity, medication storage and telehealth fall apart.

The fix starts with a standard questionnaire covering those five areas, a defined screening frequency (high-risk patients screened quarterly), screening embedded in EHR touch points such as annual wellness visits, transitions of care and chronic disease follow-ups, and proper training for staff on what to do with a positive screen.

## Change the team, not just the form

Her comparison of care teams is the organisational core. The traditional team of physicians, nurses and medical assistants focuses on diagnosis and treatment and has little capacity for social needs. The enhanced team adds social workers and community health workers, with clear protocols for screening, referral and follow-up, and ongoing measurement of completion rates and outcomes. She reports results from organisations that made the change, including an 86% screening completion rate and 28% fewer emergency visits in rural settings.

## The data plumbing matters most

For engineers, the standards section is the meat. Structured capture with coded terminologies such as SNOMED and ICD-10 keeps documentation consistent; FHIR-based APIs carry the data securely between health systems, community organisations and public health bodies; dashboards track referral completion and population trends; and automated alerts kick off an intervention pathway when a screen comes back positive. Analytics combine clinical, claims and community-level data, including geospatial risk mapping at neighbourhood level.

Her infrastructure checklist reads like any regulated platform: HIPAA-compliant cloud hosting with role-based access and end-to-end encryption, API management for exchanges between EHRs and referral tools, mobile and web access with offline capability for rural areas, and granular consent management so patients control what gets shared.

## Who should watch

Engineers and product people working on EHR integrations, care management platforms or public health data, and anyone curious how reliability thinking transfers outside infrastructure. If you want SLOs and incident response, pick another talk from the event. Her rollout is phased: design in months one to three, infrastructure in four to six, a pilot in seven to nine, then expansion.

## Related Conf42 talks

- [Venugopal Reddy Depa on API-led healthcare interoperability with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability).
- [Aishwarya Pai on MLOps in healthcare](https://www.conf42.com/MLOps_2025_Aishwarya_Pai_mlops_healthcare_scaling), scaling model deployment with automation and monitoring.
- [Yogesh Seenichamy on machine learning in healthcare](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare).

[Watch Roja Perumandla's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Roja_Perumandla_applying_sre_principles)

[Watch the talk on YouTube](https://youtu.be/ppb9QdfbvJ0).

## Watch the talk

[Applying SRE Principles to SDOH: Building Resilient, Equitable Healthcare Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Roja_Perumandla_applying_sre_principles) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
