# In healthcare IT, the legacy integration is the bottleneck

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/healthcare-it-legacy-integration-bottleneck

In short: VijayaAshwin Jagadeesan at Conf42 Incident Management 2024 on AI, analytics, FHIR and cloud in healthcare IT, and why legacy integration gates all of it

An AI model that predicts kidney injury two days early is only useful if the patient data reaches it from a twenty-year-old hospital system on time. At Conf42 Incident Management 2024, VijayaAshwin Jagadeesan, a Technical Architect, surveys where AI, data analytics, cloud and blockchain are taking healthcare IT, and the thread running through it is the unglamorous one: none of it works until the legacy systems are integrated.

Scope check: the abstract frames the talk around incident management, but what he delivers is a market and trends overview of healthcare technology, dense with cited industry figures. The incident angle is indirect, through failure prevention, data quality and integration. Go in expecting a briefing, not a runbook.

## How fast is digital health growing?

Jagadeesan opens with the market. Digital health was worth $96.5 billion in 2020 with a projected 15.1% compound annual growth rate from 2021 to 2028, and the CDC reported a 154% jump in telehealth use in 2020 over the previous year. COVID was the catalyst; telemedicine stayed. AI in healthcare specifically was valued at $6.7 billion in 2020, with a projected 41.8% CAGR through 2028.

## What does AI actually do in a hospital?

The clinical examples carry the most concrete numbers. AI image recognition in breast cancer screening cut false positives by 5.7% and false negatives by 9.4%. At the Mayo Clinic, AI-guided treatment improved remission rates for depression by 6%. Predictive models can flag acute kidney injury in hospitalised patients up to 48 hours before onset with 92% accuracy, which is the difference between intervening and reacting. He also covers sepsis early warning, chronic disease monitoring from wearables, clinical decision support, NLP over electronic health records, and AI-assisted triage in emergency rooms.

On the operations side, healthcare data grows by 48% a year. His analytics example: at Johns Hopkins Hospital, predictive analytics cut emergency department boarding hours by 20% and raised early discharges by 21%. Supply chain forecasting for critical medicines gets a mention too, an outage of a different kind.

## Why is legacy integration the real problem?

This is the section incident responders should watch. New tools such as EHRs, telehealth platforms and AI diagnostics have to plug into infrastructure that, in his words, is often fragmented. "These legacy systems are often outdated, fragmented, and incompatible with the modern technologies," Jagadeesan said at Conf42 Incident Management 2024. The result is data that cannot be accessed in real time and clinical workflows that slow down. He cites 19% of hospital executives naming legacy integration as their top IT priority.

His answer is standards first. FHIR (Fast Healthcare Interoperability Resources) gives systems a uniform protocol for exchanging data, and he cites FHIR-based solutions cutting data integration time by 75%. Cloud migration is the second lever, with the healthcare cloud market projected at $64.7 billion by 2025; his deck cites Beth Israel Deaconess Medical Center cutting IT costs by 30% after migrating. Blockchain is the third, for tamper-resistant data sharing: a provider-data pilot by Humana and UnitedHealthcare reportedly halved administrative costs by removing data discrepancies.

Most figures come without methodology, so treat them as signposts, not benchmarks.

## What should organisations do next?

His closing advice is four items: invest in digital infrastructure (linked to 2.5% higher hospital profit margins), fix data governance (poor data quality costs US healthcare billions a year, and better data management can cut errors by 30%), train staff on the tools (23% higher productivity and 18% better patient outcomes in hospitals that invested in digital training), and partner with technology companies rather than building everything in-house.

## Who should watch

Architects and IT leads new to healthcare who want the big picture and its numbers in one sitting. Engineers looking for implementation detail on FHIR or clinical AI will want something more hands-on.

## Related Conf42 talks

- VijayaAshwin Jagadeesan's [JavaScript for the future of healthcare IT](https://www.conf42.com/JavaScript_2024_VijayaAshwin_Jagadeesan_72_healthcareit_emergingtechnologies) at Conf42 JavaScript 2024, a companion talk on the same trends.
- Ram Meka on [AI in incident management for dialysis healthcare](https://www.conf42.com/Incident_Management_2024_Ram_Meka_37_ai_dialysis_healthcare), from the same event.
- Venugopal Reddy Depa on [API-led healthcare interoperability with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability) at Conf42 Cloud Native 2025.

[Watch VijayaAshwin Jagadeesan's talk](https://www.conf42.com/Incident_Management_2024_VijayaAshwin_Jagadeesan_48_healthcare_ai_cloud)

[Watch the talk on YouTube](https://youtu.be/2ATQsXei_jg).

## Watch the talk

[Transforming Incident Management in Healthcare IT: Leveraging AI, Data Analytics, and Cloud Solutions](https://www.conf42.com/Incident_Management_2024_VijayaAshwin_Jagadeesan_48_healthcare_ai_cloud) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
