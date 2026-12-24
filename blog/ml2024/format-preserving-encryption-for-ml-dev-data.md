# Give data scientists encrypted production data, keep the key in prod

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/format-preserving-encryption-for-ml-dev-data

In short: Antonio Murgia and Francesco Valentini (Agile Lab) at Conf42 Machine Learning 2024 on GDPR-safe ML data sharing with format-preserving encryption

Every ML team has the same quiet sin: the model works on dev data, falls over in production, so someone copies a sample of production into a lower environment. Antonio Murgia and Francesco Valentini, data architects at Agile Lab, an Italian data management consultancy, used their [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Antonio_Murgia_Francesco_Valentini_gdpr_beyond_data) talk to compare the GDPR-friendly alternatives, rate each one honestly, and propose a recipe that hands data scientists realistic data with only the sensitive columns encrypted, and never the key.

Antonio covers the regulation; Francesco covers the techniques and the architecture.

## Why does data minimisation keep clashing with ML?

Antonio opens with the data-is-the-new-oil metaphor and follows it through to the bad parts. "For example, data breaches are very similar to oil spills," Antonio Murgia said at Conf42 Machine Learning 2024, alongside privacy violations as pollution and regulatory fines as environmental fines. The numbers behind it: the 50 biggest breaches from 2004 to 2020 compromised 117 billion records, with Yahoo's 2013 breach at 3 billion and Facebook's 2019 exposure at 530 million.

He walks through GDPR's principles (lawfulness, purpose limitation, accuracy, storage limitation and the rest) and its obligations, such as impact assessments, breach notifications and a data protection officer, then picks one to focus on: data minimisation, Article 5(1)(c), collect and process only what is necessary. The trouble is that people building models need real data, and that clashes with the principle almost every time.

## Which anonymisation technique wins?

None, which is the useful finding. Francesco runs through generalisation (ages become a 20-30 band, birth dates become the year), randomisation by noise addition or shuffling, and suppression or redaction. Each has a cost: suppress the age column in a study about age and illness and the dataset is useless; redact an integer into 2* and you've silently turned it into a string and broken every downstream contract.

Their comparison matrix rates each method on secrecy, privacy and utility. Suppression and noise addition score best on secrecy and privacy but poor on utility; generalisation is good on utility but poor on secrecy. It depends on the use case.

## Where do encryption techniques fit?

Two get serious treatment:

- **Format-preserving encryption (FPE)**, a NIST-standardised symmetric scheme with several modes of operation, keeps the length and format of a credit card number, SSN or phone number while encrypting it. It is weaker than AES, but existing applications and schemas keep working. Implementations include Bouncy Castle and Google Cloud's DLP library.
- **Homomorphic encryption** lets you compute on ciphertext, in partial, somewhat and fully homomorphic flavours (Microsoft SEAL and others implement it). It sounds like magic, he admits, and it is computationally heavy, slow and hard to implement.

Tokenisation and synthetic data (Faker, Mockaroo) round out the menu. The recap is a fair pros-and-cons table: sampled production data is realistic but a compliance and breach risk and goes stale; synthetic data is safe but may miss real-world nuance and is hard to validate; encrypted data complicates key management and testing; anonymised data risks re-identification when joined with other datasets.

## What does the recommended setup look like?

On a cloud data lake with a medallion architecture (bronze, silver, gold), in their example on AWS:

1. In the production account, encryption with FPE becomes a mandatory step in the pipeline, from ingestion through normalisation to delivery, owned by the data teams.
2. A read-only cross-account policy lets the non-production account read the encrypted layer. "The minor environment never writes to prod," Francesco Valentini said, and the encryption key never leaves production.

Because FPE preserves format, referential integrity holds, schemas don't change and business logic runs without code changes. Data engineers prototype new silver datasets from encrypted bronze, analysts build new models and reports, ML engineers train on realistic data with only sensitive columns scrambled, and CI/CD from dev to QA to production keeps working.

## How do you forget someone across five copies?

The add-on is crypto-shredding for the right to be forgotten: encrypt the data, then delete or overwrite the key, and every copy across every medallion layer and environment becomes unreadable at once. Combined with FPE from day one of a new data platform, it solves both safe sharing and multi-copy deletion. Both speakers stress that none of it works without knowing where PII lives and its lineage.

## Who should watch

Data platform engineers and architects who own the line between production and dev, and ML leads tired of asking for production extracts. Lawyers won't learn new GDPR here; engineers will get a concrete design to argue about.

## Related Conf42 talks

- Nisheedh Raveendran on [compliance for HIPAA and GDPR](https://www.conf42.com/Incident_Management_2025_Nisheedh_Raveendran_compliance_hipaa_gdpr) at Conf42 Incident Management 2025.
- Trista Pan on [dynamic data masking and encryption for MySQL and PostgreSQL](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql) at Conf42 Quantum Computing 2023.
- Neha Asthana on [simulation and synthetic data](https://www.conf42.com/Machine_Learning_2026_Neha_Asthana_simulation_synthetic_data) at Conf42 Machine Learning 2026.

[Watch the talk on YouTube](https://youtu.be/IUcc9zAekLs).

## Watch the talk

[GDPR and Beyond: Demystifying Data Governance Challenges](https://www.conf42.com/Machine_Learning_2024_Antonio_Murgia_Francesco_Valentini_gdpr_beyond_data) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
