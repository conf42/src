# A data warehouse playbook for nonprofits, from governance to SCD2

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/data-warehouse-playbook-for-nonprofits

In short: Rao Marapatla of BreakthroughT1D at Conf42 Python 2025 lays out how a nonprofit builds an enterprise data warehouse for donor, fundraising and finance data.

A nonprofit's donor data usually lives in the CRM, its fundraising data in another platform and its money in the finance system, which means nobody can answer a question that spans all three. At Conf42 Python 2025, Rao Marapatla, Director of Data Infrastructure and Reporting at BreakthroughT1D, walks through how to build an enterprise data warehouse that puts them in one place, and the unglamorous decisions that make or break it.

Honest scope first: despite the event, this is an architecture and process talk, not a Python one. You won't see code or a specific tool stack; Marapatla deliberately stays vendor-neutral and tells you to pick whatever fits your budget. What you get is a checklist from someone who has run this inside a nonprofit.

## Siloed systems give siloed answers

The core argument is simple. If only CRM data reaches your reporting database, every analysis is a CRM analysis. The moment leadership asks how giving patterns relate to financial performance, or wants one summary across business units, a siloed setup can't answer. Integration also pays off in maintenance: one team, one platform, one set of templates instead of several people pulling the same data from the same system for slightly different reports.

## Four capabilities, and the one people forget

Marapatla's core technical list is cloud infrastructure, ETL processing, an analytics engine and a data governance framework. On infrastructure, the item he flags as most often missed is the disaster recovery plan, and keeping it current with the schedule your production system actually runs on. On analytics, his point is the one every ML team learns the hard way: put AI on top of bad data and you get confident nonsense.

Governance gets the best example in the talk. One source says United States, another US, a third USA. All valid, all different, and every department has its own terminology. A governance group decides on one form with the stakeholders, explains why, and from then on the warehouse speaks one language. Multiply that by every field and you see why he puts governance next to the technology rather than after it.

## Sync times are a business conversation

A detail worth stealing: when the business asks for fresh data every morning at 6am, check when the source system updates. If the source refreshes at 9, a 6am sync delivers yesterday's numbers on schedule. The fix is talking it through with the business, with the pros and cons on the table, rather than just setting the cron.

The same thinking applies to reports. Marapatla splits them into operational reports, which need near real-time data, and analytical reports, where you agree a T-minus-one or T-minus-two day freshness. Real-time is only real if the source, the ETL jobs and the reporting tool line up, and live connections behave differently from extracts.

## Write the model down, keep the history

Two documents he treats as non-negotiable: a logical data model (tables, relationships, dependencies, reviewed by the respective teams) and a physical data model (what each table holds, primary and foreign keys). They become the master reference for everything after. For history, he recommends slowly changing dimension type 2, so you keep both the current and past state of a record.

## Plan for the systems you don't have yet

The challenges section is pragmatic. Today you integrate four systems; tomorrow the organisation onboards a fifth. Today the warehouse is one terabyte; plan, with some forecasting, for where it lands in five years. Sensitive data across jurisdictions needs masking rules per environment. And once it ships, train the staff, because an unused warehouse is an expensive archive.

## Who should watch

Data leads at nonprofits or small organisations starting their first warehouse, and engineers who keep being asked for one cross-system report that can't be built. If you want PySpark code or a tool comparison, look elsewhere; this is the planning layer.

## Related Conf42 talks

- [Sekhar Midathana on operational efficiency in nonprofits with Salesforce Nonprofit Cloud](https://www.conf42.com/Observability_2025_Sekhar_Midathana_salesforce_nonprofits_efficiency) (Conf42 Observability 2025)
- [Sruthi Erra Hareram on Kube-native ETL with PySpark and Airflow](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization) (Conf42 Kube Native 2025)
- [Manmohan Alla on IoT data warehousing with Snowflake feature stores](https://www.conf42.com/Internet_of_Things_IoT_2025_Manmohan_Alla_warehousing_featurestores_optimization) (Conf42 IoT 2025)

[Watch Rao Marapatla's talk](https://www.conf42.com/Python_2025_Rao_Marapatla_data_warehouses_nonprofits)

[Watch the talk on YouTube](https://youtu.be/wwAwNaF3TpE).

## Watch the talk

[Enterprise Data Warehouses for Nonprofits: Driving Impact with Data Strategies](https://www.conf42.com/Python_2025_Rao_Marapatla_data_warehouses_nonprofits) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
