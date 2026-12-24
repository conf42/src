# Mask, tokenize or anonymize? Picking the right tool for PII in cloud

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/mask-tokenize-or-anonymize-pii-fidelity

In short: Sharath Chandra Adupa of Fidelity Investments at Conf42 Golang 2025 maps encryption, masking, tokenization and differential privacy to the data you hold.

Encrypting everything is the easy part of protecting personal data. Deciding which records stay reversible, who holds the keys and how much analytical value you can afford to destroy is the hard part. At Conf42 Golang 2025, [Sharath Chandra Adupa](https://www.conf42.com/Golang_2025_Sharath_Chandra_Adupa_security_pii_cloud), Principal Architect at Fidelity Investments, laid out a toolkit for PII in cloud environments and, more usefully, which tool fits which kind of data.

Scope note: this is an architecture and policy talk drawing on his 20 years across finance and healthcare. It is language-agnostic, with no Go code, so treat it as a reference for the design review rather than the pull request.

## PII is wider than the SSN column

Sharath starts with the basics: personally identifiable information is anything that uniquely identifies a person. Social Security numbers and credit card numbers are the obvious ones. The less obvious ones are combinations, such as name plus date of birth plus address, which identify someone even though no single field does. That is the trap for anyone who classifies columns one at a time.

Regulations like GDPR, CCPA and HIPAA set the floor, and he notes that most organisations go beyond them. Moving to the cloud adds multi-tenant infrastructure to the threat model, which is why he argues for an architecture designed around privacy rather than bolted on.

## Own the keys, and keep them in the right country

The encryption section covers the three layers you would expect: application-level, volume and file-level, and database encryption. The part worth noting is key ownership. Customer-managed keys and bring-your-own-key setups let an organisation generate and store keys in its own vaults, which keeps control of the encryption material and helps meet data residency rules. He adds geographic boundary controls: region-specific key storage and operations, so the keys live where the data is required to live.

## Reversible or not is the real question

The obfuscation section is the most practical part of the talk, because it sorts techniques by whether you can get the original data back:

- **Policy-driven obfuscation** applies predefined rules to mask or transform sensitive fields automatically, so the data stays usable for things like testing and development.
- **Data masking** is irreversible: the value becomes meaningless text.
- **Tokenization** is reversible under strict control. Tokenize at rest, detokenize on retrieval for callers who are allowed to see the real value.

He cites figures for the payoff: policy-driven masking cutting compliance violations by around 85% while keeping referential integrity, and tokenization shrinking the scope of compliance audits by up to 70%. The audit-scope point is the one to take to your compliance team, since every system that only ever sees tokens is a system the auditors care less about.

Beyond that come anonymization (irreversible, including handling quasi-identifiers that could lead to re-identification), pseudonymization (artificial identifiers that can be re-linked with extra information) and differential privacy, which offers mathematical guarantees while keeping data useful for analysis.

## Match the technique to the sector

A neat slide pairs sectors with approaches. Healthcare research wants anonymization plus differential privacy and HIPAA compliance. Academic research leans on differential privacy. Market analysis can live with pseudonymization. Financial services, Sharath's home turf, combines pseudonymization with encryption because regulators and the business both need the data.

He closes on governance: mature governance and change management, in the figures he presents, reduce security incidents and disruptions, and policy-driven controls keep protection consistent across a sprawling estate. In other words, the technology works only if somebody owns the policy.

## Who should watch

Architects and data engineers designing storage for regulated data, and anyone who has to explain to an auditor why the analytics warehouse holds tokens instead of card numbers. If you already run a tokenization vault, the sector mapping is the slide to screenshot.

## Related Conf42 talks

- [Building Privacy Aware Infrastructure](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure) by Natalia Grybovska, the platform-team view of the same problem.
- [AI-Driven Sensitive Data Discovery for Secure DevSecOps and Privacy Compliance](https://www.conf42.com/DevSecOps_2026_Mary_Sirisha_Duggimpudi_datadiscovery_privacy_compliance) by Mary Sirisha Duggimpudi, on finding the PII before you can protect it.
- [Privacy by Design for DevOps](https://www.conf42.com/DevOps_2026_Vivek_Chittireddy_privacy_regulation_security) by Vivek Chittireddy, on regulation-ready data systems.

[Watch Sharath Chandra Adupa's talk](https://www.conf42.com/Golang_2025_Sharath_Chandra_Adupa_security_pii_cloud).

[Watch the talk on YouTube](https://youtu.be/yfGqFxUxxPs).

## Watch the talk

[Advanced Security Strategies for Protecting PII in Cloud Environments: Best Practices and Implementation Guidelines](https://www.conf42.com/Golang_2025_Sharath_Chandra_Adupa_security_pii_cloud) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
