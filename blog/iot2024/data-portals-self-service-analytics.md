# A data portal is Marie Kondo for your company's scattered data

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/data-portals-self-service-analytics

In short: Robin Sarkar (Enstall) at Conf42 IoT 2024 on data portals for self-service analytics, and the security, literacy and quality traps that stall them

Most companies don't lack data, they lack the one place where anyone can find it without filing a ticket. At Conf42 Internet of Things (IoT) 2024, Robin Sarkar, Director of Analytics & Digital at Enstall, made the case for data portals: a central, governed, searchable home for an organisation's data with self-service analytics on top, so the product manager, the HR lead and the junior support agent can answer their own questions.

It's a business-facing overview, not an architecture walkthrough: no vendor, no stack, plenty of analogies. Sarkar opens by apologising for the topic, then spends the talk proving it deserves better.

## Why do we need a portal at all?

His framing: the global datasphere was projected to grow from 33 zettabytes in 2018 to 175 zettabytes by 2025, and most organisations still can't find the shirt in their own closet. "Think of data portal as your super organized friend, Marie Kondo," Robin Sarkar said at Conf42 IoT 2024. His retail example: sales, inventory, customer support and marketing live in separate systems, so every cross-team insight is a manual, inconsistent stitching job.

## What does a data portal actually include?

Five features, each with a concrete example:

- **A centralised repository.** In healthcare, patient records, lab results and billing sit in different systems; one place means up-to-date information for the people treating patients.
- **Self-service analytics.** Dashboards that non-technical users can drive without asking the data team for every report.
- **Data governance.** Access controls and compliance built in, so growth doesn't mean sensitive data in the wrong hands.
- **Search and discovery.** The analyst who needs last quarter's sales for one region types it and gets the dataset.
- **Collaboration tools.** Share an insight, tag the sales team and work on it in the portal instead of 50 emails.

## What's the payoff?

Sarkar leans on a stack of industry statistics, and it's worth being clear these are figures he quotes, not results from a portal he ran: a 33% increase in decision-making speed, 24% higher data literacy among non-technical staff, 16% higher productivity, up to 20% less time spent searching for data. On the business side he cites data-driven companies being 23 times more likely to acquire customers, six times more likely to retain them and 19 times more likely to be profitable. Treat them as directional; the talk gives no methodology.

The more convincing points are the small stories. A junior customer-service employee spots a recurring complaint pattern in the portal, it reaches a strategy meeting, and suddenly they're the office hero. A fitness company sees which classes fill up and moves the timetable. That's the actual mechanism: more people can look at the same single source of truth, so fewer insights die in someone's spreadsheet.

## Where do data portals fail?

The best section is the honest one. Sarkar lists four ways rollouts go wrong, each with a fix:

- **Security**: 67% of organisations name it a primary concern, and the IBM 2021 figure for an average breach is $4.24M. His answer is a zero-trust model, where every user and device is verified, plus encryption and regular audits.
- **User adoption**: only 20% of professionals feel confident in their data literacy. Train by role, so HR learns engagement trends and marketing learns campaign dashboards, and keep it from being boring.
- **Data quality**: garbage in, garbage out. Automated cleansing before data hits the portal, plus clear governance policies.
- **Scalability**: data grows faster than infrastructure, so go cloud or hybrid.

## Who should watch

Analytics leads trying to sell a data portal or self-service BI initiative to leadership, and engineers who will have to build one and want the business vocabulary. If you want reference architectures, catalogue tools or lineage design, look elsewhere; this is the why, not the how.

## Related Conf42 talks

- Ismael Hommani and Charles-Alban Benezech on [data mesh](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.
- Satya Manesh Veerapaneni on [healthcare BI analytics](https://www.conf42.com/Golang_2025_Satya_Manesh_Veerapaneni_healthcare_bi_analytics) at Conf42 Golang 2025.
- Sai Hanumara on [compliance analytics and governance](https://www.conf42.com/DevOps_2026_Sai_Hanumara_compliance_analytics_governance) at Conf42 DevOps 2026.

[Watch Robin Sarkar's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Robin_Sarkar_data_analytics_portal)

[Watch the talk on YouTube](https://youtu.be/yT2OnovkePs).

## Watch the talk

[Empowering Organizations with Data Portals: Unlocking Self-Service Analytics for Smarter Decisions](https://www.conf42.com/Internet_of_Things_IoT_2024_Robin_Sarkar_data_analytics_portal) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
