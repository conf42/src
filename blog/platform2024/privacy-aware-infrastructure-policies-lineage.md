# Privacy is a policy layer your infrastructure has to carry

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/privacy-aware-infrastructure-policies-lineage

In short: Natalia Grybovska (Meta) at Conf42 Platform Engineering 2024 on building infrastructure that knows which data is sensitive and enforces privacy policy

Ask an engineer what privacy work looks like and you'll hear end-to-end encryption and Signal. Natalia Grybovska, Software Engineer at Meta with three years in big-tech privacy, used her Conf42 Platform Engineering 2024 talk to correct that: most privacy engineering is making infrastructure know which data is sensitive, which policies apply to it, and where it travels. Her closing advice is a roadmap by company size, from context propagation at a startup to data lineage and automated breach detection at big tech.

It is a high-level map of the domain rather than a build guide, and a very clear one.

## Why is privacy bigger than security?

"privacy is so much more than security," Natalia Grybovska said at Conf42 Platform Engineering 2024. Encryption is one part. The rest comes from regulation, and GDPR is her reference point: most newer data protection laws borrow from it, so being GDPR compliant gets you most of the way, with exceptions such as the US Federal Trade Commission.

She runs through the principles quickly: data protection, transparency (those privacy notices everyone clicks past are a legal requirement), user control including the right to be forgotten, deletion, data minimisation, purpose limitation (emails collected for registration can't be reused for marketing without consent), retention, and accountability, meaning you can prove compliance when asked.

## Policies, data and code

Her model has three parts that have to meet:

- **Regulations and commitments become policies.** A commitment is something a company promises without being required to, and is then held to; her example is WhatsApp and end-to-end encryption. Each policy has a scope, enforcement logic and a way to attach to data. Two examples: email can't be used for marketing without consent in the EU; bank statements can't be kept longer than seven years in the US.
- **Data understanding.** Categorise and register sensitive data centrally, then annotate it wherever it lives: APIs, DTOs, database and data sink schemas. The advanced step is data lineage, a graph of where an email address enters, what it passes through and where it ends up. You can buy lineage or build it from production sampling, dynamic analysis, instrumentation, probing and static analysis.
- **Infrastructure and code.** Code associates sensitive data with its policies, propagates that policy context along the call tree, and enforces the policy where the data lands.

Lineage pays for itself twice: it powers continuous checks that data isn't ending up or lingering where it shouldn't, and it generates evidence for regulators.

## Which practices prevent incidents?

Access control and encryption you probably have. Add anonymisation before data reaches third parties or analytics (swap user IDs for replacement IDs, keep the mapping on a separate security layer) and data coarsening, such as approximate rather than precise location. On the organisational side: documented privacy policies, employee training, privacy reviews on feature launches, risk assessments and audits. Staying compliant is harder than launching compliant, which is where automated breach detection comes in: scheduled verification jobs that raise an incident, whether an email or a filed task, when data drifts out of policy.

## What should you build at your size?

- **Startup:** context propagation and distributed tracing (useful for debugging anyway), a basic consent implementation, encryption and access control.
- **Growing company:** established privacy policies, training, data categorisation and annotation, policy propagation and the first enforcement logic.
- **Big tech:** data lineage, continuous compliance with automated breach detection and evidence generation, regular risk assessments and audits, because regulators are more likely to knock.

The talk has one unscripted moment near the end, "sorry, this is my cat making noise," and the cat does not derail the roadmap.

## Who should watch

Platform engineers who keep getting privacy tickets without the context behind them, and startup tech leads deciding what to put in place now so a later GDPR audit isn't a rewrite.

## Related Conf42 talks

- Antonio Murgia and Francesco Valentini on [GDPR and data governance challenges](https://www.conf42.com/Machine_Learning_2024_Antonio_Murgia_Francesco_Valentini_gdpr_beyond_data) at Conf42 Machine Learning 2024.
- Mary Sirisha Duggimpudi on [AI-driven sensitive data discovery for privacy compliance](https://www.conf42.com/DevSecOps_2026_Mary_Sirisha_Duggimpudi_datadiscovery_privacy_compliance).
- Vivekananda Chittireddy on [privacy by design for JavaScript data systems](https://www.conf42.com/JavaScript_2025_Vivekananda_Chittireddy_privacy_design_building).

[Watch Natalia Grybovska's talk](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure)

[Watch the talk on YouTube](https://youtu.be/rmwSQnrS_-g).

## Watch the talk

[Building Privacy Aware Infrastructure](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
