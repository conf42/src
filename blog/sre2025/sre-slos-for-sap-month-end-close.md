# Treat the month-end close like a production service

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/sre-slos-for-sap-month-end-close

In short: Pavan Kumar Bollineni of Deloitte at Conf42 SRE 2025 on applying SLOs, playbooks and blameless postmortems to SAP S/4HANA finance systems.

Finance systems get the strictest deadlines in the company and, often, the least reliability engineering. At Conf42 Site Reliability Engineering 2025, Pavan Kumar Bollineni, a Manager at Deloitte, showed how SRE practice applies to an SAP S/4HANA finance implementation: define the close as a service, give it SLOs, and staff incidents with both IT and finance people.

The problems he starts from will sound familiar to anyone who has supported an ERP. During financial close, transaction response times climbed from about two seconds to 30 seconds. Users in Asia hit timeouts at peak while Europe was fine. Outages landed during month-end, leaving incomplete entries that took days of manual reconciliation to fix.

## Financial transactions are services too

The first move is a reframe. Treat financial transactions and reporting as services with reliability and performance targets, the way a customer-facing API would be treated. That sounds obvious, but it changes who gets attention and budget: the close process stops being something only finance worries about and becomes something with an owner, a dashboard and an error budget.

From there Pavan lays out finance-flavoured SLOs:

- **Availability** for critical functions such as ledger updates and reporting at 99.99%, roughly four minutes a month.
- **Latency**, with 95% of financial transactions completing within two seconds.
- **Business-aligned targets** that tighten during month-end close, when the tolerance for downtime drops further.
- **Quarterly review** of the SLOs against observed trends and business needs.

The month-end tightening is the clever bit. A finance system does not have uniform importance across the month, so its reliability target should not be uniform either.

## Alert on what blocks the close

Monitoring follows the same logic. Alerts that affect the close are prioritised over less critical functions. Latency increases trigger alerts before users notice. And coverage goes beyond uptime to business completion metrics: did reconciliations finish, did reports generate. A system can be up and still fail the close, and only the second kind of metric catches that.

## Incidents need an accountant in the room

The incident-response section has the most portable advice. Write finance-specific playbooks for common failures such as transaction failures and data inconsistencies, with step-by-step resolution and escalation paths. Form cross-functional response teams where a finance expert can say what an error means for the financial statements while engineers fix the cause. Run blameless postmortems focused on process and systems.

Pavan reports average incident resolution dropping from four hours to one, and most recovery procedures being automated. He also describes the cultural side: IT and finance attending joint reliability reviews, sharing the prioritisation of fixes, and finance engineers and SREs cross-training on each other's domains.

## Error budgets for ERP

His implementation lessons are a compact SRE primer translated for business systems: start with business metrics like close duration, use error budgets to balance feature velocity against stability, cross-train both teams, and measure business outcomes rather than just uptime. He ends by pointing the same approach at procurement, manufacturing, HR and customer service platforms.

## Who should watch

SREs who have inherited an SAP estate, and ERP or finance-systems leads who want vocabulary for asking for reliability investment. It is a framework talk with examples rather than a deep technical one; if you already run SLOs, the value is in the finance-specific SLIs and the cross-functional incident model.

## Related Conf42 talks

- [Gobinath Kasimayan on AI-driven master data governance for incident management in SAP](https://www.conf42.com/Incident_Management_2025_Gobinath_Kasimayan_sap_governance_agility) at Conf42 Incident Management 2025.
- [Sravan Kumar Nendrambaka on the next generation of SAP Cloud ERP with AI](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization) at Conf42 Cloud Native 2025.

[Watch Pavan Kumar Bollineni's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pavan_Kumar_Bollineni_ensuring_financial_system), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/msSp8i4PLFo).

## Watch the talk

[Ensuring Financial System Reliability: SRE Principles in SAP S/4HANA Implementation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pavan_Kumar_Bollineni_ensuring_financial_system) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
