# Healthcare data security is a patient safety problem

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/healthcare-data-security-zero-trust-and-legacy

In short: Avinash Mavireddi of CareDx at Conf42 Python 2025 on healthcare data growth, ransomware, legacy systems, zero trust and federated learning.

When a hospital gets hit by ransomware, the choice is between paying criminals and risking patient care, which is why Avinash Mavireddi treats cybersecurity in healthcare as a patient safety issue first. At Conf42 Python 2025, the Software Engineering Manager at CareDx surveys how healthcare organisations manage exploding data volumes, compliance and attacks, and which architectures help.

This is an industry overview rather than a technical walkthrough. There is no Python and no reference implementation; the talk moves through market figures, threat statistics and solution categories, citing a lot of percentages along the way. Use it as a briefing on the problem space and follow the threads that matter to you.

## The data is growing faster than the storage

Mavireddi opens with scale. Healthcare organisations handle structured patient records, unstructured clinical notes, high-resolution imaging and real-time IoT monitoring data, and he cites figures in the hundreds of terabytes a year per organisation, with data generation outpacing storage growth. Cloud adoption is the industry's response, and he frames it as a change in how care is delivered (remote care, resilient infrastructure), not just where servers sit.

## Attacks, compliance and old systems compete for the same budget

Three pressures stack up. Attacks: frequent attempted intrusions, a sharp rise in ransomware, and breach costs he cites as the highest of any industry. Compliance: HIPAA in the US, GDPR in Europe and local laws, with a meaningful share of IT budgets going to training, audits and documentation. Legacy: many institutions run systems more than a decade old, and maintenance of those systems eats most of the IT budget, leaving little for modernisation. That last point explains the first two: old systems are both harder to secure and more expensive to keep compliant.

## Data lakes and federated learning change who moves the data

The modern-architecture section covers two ideas. Data lakes bring patient records and imaging into one queryable place, speeding up clinical decision support and complex queries. Federated learning flips the usual pattern: instead of shipping sensitive records to a central model, the model goes to each institution's data, so hospitals can collaborate on AI without transferring patient data. For anyone who has tried to get a data-sharing agreement signed between two hospitals, that is the most practical idea in the talk.

## Zero trust, masking and anonymisation

On security controls, he lists AI-driven anonymisation of patient records, dynamic data masking that protects sensitive fields in real time with low latency for both structured data and clinical notes, zero trust architecture to stop lateral movement and data exfiltration, and biometric authentication. Automated compliance monitoring and stronger data governance round it out, so breaches are detected in minutes rather than discovered in an audit.

## Phase it, train people, keep adapting

The forward-looking slides name edge computing at the point of care, blockchain for sharing medical records, quantum-safe encryption, AI diagnostics and 5G telemedicine. The implementation advice is the part to keep: phased rollouts succeed far more often than big-bang deployments, stakeholder engagement drives adoption, training reduces user-caused incidents, and the plan has to keep adapting as threats change.

## Who should watch

Engineers and managers new to healthcare IT who want the problem space in one sitting, and security folks preparing a case for zero trust or federated approaches in a clinical setting. Practitioners looking for configuration or code should pair it with the related talks below.

## Related Conf42 talks

- [Nisheedh Raveendran on managing regulatory incidents in HIPAA, GDPR and DMA environments](https://www.conf42.com/Incident_Management_2025_Nisheedh_Raveendran_compliance_hipaa_gdpr) (Conf42 Incident Management 2025)
- [Vaibhav Anil Vora on zero trust from perimeter defence to continuous verification](https://www.conf42.com/Machine_Learning_2025_Vaibhav_Anil_Vora_zero_trust_security) (Conf42 Machine Learning 2025)
- [Venugopal Reddy Depa on API-led healthcare interoperability with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability) (Conf42 Cloud Native 2025)

[Watch Avinash Mavireddi's talk](https://www.conf42.com/Python_2025_Avinash_Mavireddi_healthcare_security_resilience)

[Watch the talk on YouTube](https://youtu.be/7AxmDUx5KgM).

## Watch the talk

[Transforming Healthcare Security: A Data-Driven Approach to Zero Trust and Digital Resilience](https://www.conf42.com/Python_2025_Avinash_Mavireddi_healthcare_security_resilience) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
