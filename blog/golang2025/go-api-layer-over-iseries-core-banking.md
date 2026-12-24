# Putting a Go API layer in front of an iSeries core bank

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/go-api-layer-over-iseries-core-banking

In short: Srinivas Allam of Core ITS at Conf42 Golang 2025 on modernising IBM iSeries banking systems with Go microservices, EBCDIC conversion and zero-downtime rollout.

The fastest way to modernise a core bank is to leave the core alone. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Srinivas Allam](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech) of Core ITS, who brings over 21 years of iSeries development and banking work, described how a tier-1 bank kept its IBM iSeries (AS/400) systems running COBOL and RPG while a layer of Go microservices took over the job of talking to web, mobile and partner APIs.

It's an architecture and results talk rather than a code walkthrough, but the shape of the solution is one many banks will recognise, and Go is central to it.

## Downtime is not an option, so don't migrate in one jump

Allam's framing of the problem is blunt. Legacy platforms process millions of transactions a day and have run for decades, but customers now expect real-time processing, open APIs and omnichannel apps. The modernisation has to happen around 24/7 operations, with security and regulatory compliance intact the whole time.

His answer is a four-part architecture: the iSeries keeps running mission-critical operations; a Go API layer transforms legacy data models and routes transactions; an integration hub on enterprise message brokers carries traffic between old and new; and APIs expose banking functions to web and mobile.

## Why Go for this job

Allam's case for Go is practical:

- **Goroutines** handle thousands of concurrent transactions with little memory, compared with traditional thread models.
- **Compile-time type checking** protects transaction integrity before anything ships.
- **Memory safety** removes the buffer overflow class of bugs from code that touches financial data.
- **A single static binary** with no external dependencies simplifies deployment and compliance reviews.

The last point is underrated. When an auditor asks what's running in production, "this one file" is a nice answer.

## The unglamorous technical work

The key implementation pieces were optimised Go drivers for iSeries DB2 with ACID-compliant transactions; binary converters from legacy EBCDIC records to JSON and XML without data loss; bridging the legacy access controls to OIDC authentication; and unified telemetry across old and new components. Anyone who has debugged a character encoding problem in a payment file will appreciate that EBCDIC got its own slide.

## How they shipped it without a maintenance window

The deployment pattern combines blue-green environments for instant failover, canary releases for progressive traffic migration, continuous validation that the legacy and modern systems agree, and automated rollback with circuit breakers that trip on failure.

The case study, as Allam described it: an audit of 15+ years of customisations, a Go processing framework handling 3,000+ transactions per second, secure pipelines migrating millions of records with a full audit trail, and 50+ Go microservices. He reported transaction processing time down 78% in the implementation, response times 96% lower than the legacy path, and lower CPU and memory usage. These are the project's own figures.

## Who should watch

Engineers and architects at banks, insurers or retailers sitting on an iSeries, mainframe or AS/400 estate and looking for a strangler-pattern approach with Go. If you have never seen EBCDIC, count yourself lucky and maybe watch anyway.

## Related Conf42 talks

- [AI-Powered Mainframe Modernization](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanath_Chilakala_ai_powered_mainframe) by Sanath Chilakala at Conf42 SRE 2025, on reliability during legacy transformation.
- [Decoupling Legacy Banking: Modular Core Strategies for Speed, Scale, and Innovation](https://www.conf42.com/Internet_of_Things_IoT_2025_Swetha_Lakkaraju_banking_modular_modernization) by Swetha Lakkaraju at Conf42 IoT 2025.
- [Modularizing a 10-Year Monolith: The Architecture, The People, and the Pain](https://www.conf42.com/Golang_2026_Victor_Lyuboslavsky_modularizing_year_monolith) by Victor Lyuboslavsky at Conf42 Golang 2026.

[Watch Srinivas Allam's talk](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech) or the [YouTube recording](https://youtu.be/LwOgwRwdW7E).

## Watch the talk

[Go-Powered Banking: Modernizing iSeries Systems for the FinTech Era](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
