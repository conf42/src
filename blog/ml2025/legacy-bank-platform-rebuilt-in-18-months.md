# How one legacy bank platform was rebuilt in 18 months

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/legacy-bank-platform-rebuilt-in-18-months

In short: Srinivas Allam (Core ITS) at Conf42 Machine Learning 2025 on moving an iSeries-era banking platform to microservices, APIs and cloud without downtime.

Migrating a bank is like changing the engine on a plane that has passengers' savings in the hold. At Conf42 Machine Learning 2025, [Srinivas Allam](https://www.conf42.com/Machine_Learning_2025_Srinivas_Allam_transforming_banking), IBM iSeries Senior Program Analyst at Core ITS, tells the story of an 18-month modernization of a legacy banking platform: microservices, cloud infrastructure, API-first design, and a migration he describes as running without data loss.

Despite the machine learning in the title, the transcript is mostly a platform modernization story. AI-driven personalization is where the team heads next. The value is in the sequencing and the risk controls, which apply to any big migration.

## Four phases, one question

The journey ran in four phases: planning (assess the legacy systems, pick priorities), migration (move customer accounts with minimal disruption), implementation (cloud-native architecture and API-first principles) and optimization (keep measuring and iterating after go-live). Every change, Srinivas says, was judged by one question: does this make the experience better for customers and easier for the teams?

## What was wrong with the old platform

The starting point will sound familiar to anyone near an iSeries estate. Transactions took 3.2 seconds, which sounds fine until you compare it with every other app on a customer's phone. Systems couldn't talk to each other, so there was no unified view of a customer. Security protocols were outdated enough to be a compliance risk. And maintenance needed specialised support just to keep the lights on.

## Rebuild, don't patch

The new architecture combined microservices that deploy independently, cloud infrastructure that scales with load, API-first interfaces reusable inside and outside the bank, and a zero-trust model where nothing is trusted until proven otherwise. An API gateway unified access to old and new services, a service mesh handled service-to-service traffic, and a data integration layer kept legacy and modern systems consistent. That layering is what let them modernize gradually instead of forcing a weekend cutover.

## The numbers, as reported

Srinivas puts a figure on almost everything:

- Transaction time fell from 3.2 seconds to 0.8 seconds.
- Account opening went from 48 hours with branch visits to four hours with partial automation, then to 15 minutes, fully digital with biometric verification.
- Audit preparation shrank from two weeks to three days, with continuous compliance monitoring.
- 1.2 million automated test cases covered 98.7% of the platform, and deployments went from a 72-hour weekend outage to 25 minutes with CI/CD.
- Infrastructure costs fell 42% and support tickets fell 72%.

He also reports net promoter score rising from 28 to 52 and customer retention from 76% to 92%. Banking customers rarely switch, so a retention jump is the number that will interest the business side.

## The risk controls are the reusable part

The section to bookmark is risk mitigation. Old and new systems ran in parallel with synchronized data. Canary deployments sent new features to a small slice of traffic first. Every change could be rolled back instantly. Real-time monitoring covered performance, security and health. And cross-functional teams brought technical, business and compliance people into the same room.

People got the same attention: communication campaigns explaining why, hands-on training, dedicated support during the transition, and a platform tuned on employee feedback. He reports 89% staff adoption within three months.

## Who should watch

Engineers and leads facing a legacy core banking migration, especially on IBM i, who want a realistic phase plan and a checklist of safety nets. If you came for neural networks on iSeries, that's mostly the next chapter, not this one.

## Related Conf42 talks

- [Srinivas Allam on Go-powered banking](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech) is his own follow-up on modernizing iSeries systems with Go.
- [Suman Neela on bridging legacy and cloud-native systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Suman_Neela_bridging_legacy_cloud) digs into the middleware layer that makes gradual migration possible.
- [Raghunadha Dornala on ensemble load balancing in cloud banking](https://www.conf42.com/DevSecOps_2025_Raghunadha_Dornala_banking_load_cloud) covers what keeps the new platform standing under load.

[Watch Srinivas Allam's talk](https://www.conf42.com/Machine_Learning_2025_Srinivas_Allam_transforming_banking) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/G1pxM3tY13Y).

## Watch the talk

[Transforming Legacy Banking Systems through Machine Learning - A Real-World Platform Modernization Story](https://www.conf42.com/Machine_Learning_2025_Srinivas_Allam_transforming_banking) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
