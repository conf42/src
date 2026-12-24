# A layer-by-layer blueprint for a central patient data repository

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/centralized-patient-data-repository-blueprint

In short: Optum's Vishal Kumar Jaiswal maps the storage, FHIR integration, matching and security layers of a central patient record at Conf42 Machine Learning 2025.

A patient's story usually lives in four places at once: the EHR, the lab system, the pharmacy and the insurer's claims database. At Conf42 Machine Learning 2025, Vishal Kumar Jaiswal, Senior Manager of Software Engineering at Optum and a database architect with around two decades in the field, laid out how to pull those fragments into one secure, queryable repository, layer by layer, from the storage engines up to the audit trail.

The talk works like an architecture review checklist. Each layer comes with the components Jaiswal would pick and the figures he cites from published studies of public hospital deployments, so treat it as a survey of what the research reports rather than a single production war story.

## Pick the store per data shape, then put FHIR in front

The storage layer splits by data type. PostgreSQL holds structured clinical data, MongoDB takes the unstructured material, and a cloud archive tier keeps rarely touched records cheap while still answering quickly. Above that sits the integration layer: a FHIR API gateway, an HL7 message processor for the older feeds, ETL pipelines for bulk loads and a real-time event bus for clinical workflows that cannot wait for a nightly batch.

The point Jaiswal keeps returning to is that FHIR is the contract. Once every source speaks it, the rest of the system stops caring whether a record started life as an HL7 v2 message or a CSV export from a claims vendor. He also covers SMART on FHIR for authorisation, which is what lets third-party apps read the repository without each one inventing its own login.

## Patient matching is a machine learning problem in disguise

The most ML-shaped part of the talk is deduplication. The same person shows up with a typo in one system and a maiden name in another, and a central repository is only as good as its ability to decide that two rows are one human. Jaiswal walks through both families of approach:

- **Deterministic matching**: combine identifiers with rules, and improve it by looking at temporal patterns (how a record changed over time). He cites a 15-institution study where multifactor deterministic matching pushed false positives down to 0.03%.
- **Probabilistic matching**: machine learning models that score how likely two records are the same patient. The cited research reports a 92.4% match rate even when demographic data is incomplete.

In practice you run both: rules for the obvious matches, a model for the messy middle.

## Keep copies in sync with CDC, not cron jobs

For real-time synchronisation he recommends change data capture feeding an event publication layer through message queues, plus explicit conflict resolution when two systems update the same record. His suggestion is a version-vector style mechanism, which is the distributed systems answer to the question of who wins when the lab and the clinic both edit the allergy list.

## Security is four separate jobs

The security section is the most practical part of the talk. Jaiswal separates it into:

1. **Encryption**: AES-256 at rest, TLS 1.3 in transit, and field-level encryption for the most sensitive elements.
2. **Access control**: role-based access control combined with attribute-based rules, because a role alone cannot express this nurse, this ward, this shift.
3. **Break-glass access**: an emergency path to critical patient data, which the cited research says can work within 30 seconds while staying audited.
4. **Audit trails**: tamper-evident logging, including blockchain-based trails some organisations use to prove nothing was rewritten.

The break-glass point deserves more attention than it usually gets. A system that is perfectly locked down and blocks a doctor in an emergency has failed at its actual job.

## Performance comes from boring, well-placed indexes

The closing sections cover composite and partial indexes for frequent clinical query paths, full-text search for clinical notes, write-through caching to keep cached data consistent, horizontal sharding by patient ID, and monitoring and alerting tuned to catch problems before users do. None of this is exotic; the value is in seeing it applied to clinical data volumes in one place.

## Who should watch

Data architects and platform engineers in healthcare who are scoping a central repository or a FHIR integration layer will get a solid checklist. If you work outside healthcare, the patient-matching and break-glass sections are the parts that transfer best. Engineers looking for a code-level FHIR walkthrough should pair it with something more hands-on.

## Related Conf42 talks

- Gunjan Desai Rajendrakumar on [AI-enhanced FHIR data exchange as a platform engineering problem](https://www.conf42.com/Platform_Engineering_2025_Gunjan_Desai_Rajendrakumar_interoperability_exchange_fhir).
- Sreenivasul Reddy Meegada on [voice biometrics for securing healthcare systems](https://www.conf42.com/Incident_Management_2025_Sreenivasul_Reddy_Meegada_healthcare_biometrics_security), another take on the access-control problem.

[Watch Vishal Kumar Jaiswal's talk](https://www.conf42.com/Machine_Learning_2025_Vishal_Kumar_Jaiswal_repositories_architecture_patient)

[Watch the talk on YouTube](https://youtu.be/z0SOGYE72_0).

## Watch the talk

[AI and ML for Centralized Patient Data Repositories: Architecture, Security, and Optimization](https://www.conf42.com/Machine_Learning_2025_Vishal_Kumar_Jaiswal_repositories_architecture_patient) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
