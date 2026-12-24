# Go as the glue for enterprise data pipelines, from ingest to governance

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/go-for-enterprise-data-architecture-ntt-data

In short: Sanath Chilakala of NTT DATA at Conf42 Golang 2025 on Go-based ingestion, ETL and governance, with healthcare and finance case studies.

Enterprises are not short of data; they are short of data anyone can find. At Conf42 Golang 2025, [Sanath Chilakala](https://www.conf42.com/Golang_2025_Sanath_Chilakala_data_architecture_scaling), Director of AI and Digital Solution Architecture at NTT DATA, opened with the figure that enterprise data grows 42.2% a year while 68% of it goes unused, and argued that Go is a strong backbone for the architecture that fixes the second number.

## Most companies are stuck at "collect" and "structure"

Sanath frames data maturity as four rungs. At the bottom is basic collection: many systems, fragmented and reactive. Next is structure: data in a database with some integrity, even without a formal model. Then advanced analytics on a purpose-built data model for your industry. At the top is AI readiness, where systems start to optimise themselves.

His claim is that most organisations are trapped on the first two rungs, and that a large share of a data professional's working day goes on finding and validating data instead of using it. If you have ever spent a sprint reconciling three definitions of "active customer", you have met this problem.

## Four pipeline stages, one language

The core of the talk walks a pipeline through ingestion, transformation, analysis and distribution, and says where Go earns its place in each:

- **Ingestion**: goroutines make it cheap to connect to many sources at once and handle high event rates with little CPU overhead.
- **Transformation**: lightweight concurrent ETL that scales across CPU cores, so complex transformations run in parallel on modest compute.
- **Analysis**: Go services interfacing with TensorFlow, Apache Spark or custom engines, so decisions can be made on streaming data close to when it arrives.
- **Distribution**: delivery to data lakes, warehouses and applications, with data verified cryptographically along the way.

The language case is the familiar one, made well: compiled performance close to C, faster than interpreted Python or JavaScript for this work, and native fit with Kubernetes, Docker and Prometheus plus first-party SDKs for AWS, GCP and Azure.

## Governance is a service, not a spreadsheet

Sanath spends real time on governance, which many data-platform talks skip. His framework has four parts: metadata management with a catalogue and lineage showing how an attribute moves and changes between systems; security and compliance that flags PHI and PII fields and keeps auditable definitions; quality controls that fail data which does not meet its definition; and role-based access control. His point is that a Go microservice architecture lets these governance services scale out and adapt as regulations change, instead of living in a central tool nobody can update.

## Two case studies

The healthcare example: an organisation with patient records scattered across departments, where a doctor's request for a patient history could take hours. The Go solution connected 17 disparate systems through microservices with a real-time HL7 FHIR translation engine and HIPAA-compliant verification, and Sanath reports an 83% cut in clinical data retrieval time, with histories available in seconds.

The finance example: compliance reporting spread across 28 systems, with each monthly report taking about 160 staff hours. A data fabric with cryptographically secured audit trails and automated anomaly detection cut reporting time by 94%, by his account.

He finishes with a library shortlist worth bookmarking, including Gonum, NATS, SPIFFE and SPIRE, Ory Hydra, Jaeger, BadgerDB and Terraform, and a rollout plan that starts with an audit and a tightly scoped pilot with clear KPIs before expanding.

## Who should watch

Data architects and platform leads making the case for Go in a data stack that is mostly Python and Java today. It is a strategy talk with numbers and case studies rather than code.

## Related Conf42 talks

- [Data Mesh Unleashed: Scalable Architectures for AI-Driven Enterprise Intelligence](https://www.conf42.com/Golang_2025_Arun_Vivek_Supramanian_data_mesh_ai) by Arun Vivek Supramanian, a decentralised take from the same conference.
- [What is a Data mesh for god's sake !?](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) by Ismael Hommani and Charles-Alban Benezech, if the governance section left you wanting the mesh version.
- [Go Concurrency powering a Gigabyte scale real-world data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) by Chinmay Naik, for the goroutine plumbing in detail.

[Watch Sanath Chilakala's talk](https://www.conf42.com/Golang_2025_Sanath_Chilakala_data_architecture_scaling).

[Watch the talk on YouTube](https://youtu.be/bKLl-Z2BF9M).

## Watch the talk

[Go-Powered Data Architecture: Solving Enterprise Growth Challenges at Scale](https://www.conf42.com/Golang_2025_Sanath_Chilakala_data_architecture_scaling) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
