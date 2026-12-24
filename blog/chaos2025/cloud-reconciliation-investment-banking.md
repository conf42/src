# Why investment banks are moving reconciliation off spreadsheets

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/cloud-reconciliation-investment-banking

In short: Jaya Krishna Vemuri of State Street at Conf42 Chaos Engineering 2025 on cloud reconciliation engines with automated matching, real-time sync and audit trails.

Reconciliation is the job of proving two systems agree about money, and in many banks it still involves a person, a spreadsheet and a deadline. At Conf42 Chaos Engineering 2025, Jaya Krishna Vemuri, a vice president at State Street Bank and Trust Company with more than 14 years building trading and reporting systems, laid out what a cloud-based reconciliation platform changes, from ingestion to the audit trail.

This is an architecture-and-benefits talk aimed at people who know the back office. It doesn't demo a product; it explains the moving parts and why each one matters to compliance.

## What breaks in the legacy flow

Vemuri lists the familiar failures. Analysts prepare data in spreadsheets, load it, match source against target, chase exceptions and build reports, mostly by hand, so period close slips. Manual steps add errors: a missed transaction, a wrong match, a file that never got loaded. Systems are disjointed because accounting software, custodians and banking platforms come from different vendors. Batch updates mean nobody sees today's position until tomorrow. And with so much manual work, auditing each step is slow and expensive.

## Four layers of a cloud reconciliation engine

The architecture section is the core of the talk:

- **Ingestion** through APIs and connectors for trade confirmations, settlements and market feeds, with error handling and buffering so a peak-hour surge gets queued instead of breaking the system or forcing users back to small batches.
- **A matching engine** with configurable rules plus machine learning for matching across many sources. Routine matches are handled automatically and only exceptions reach a human, who can comment, annotate and push changes back.
- **Processing and validation**, an ETL layer with built-in validation rules and anomaly detection for data quality and completeness.
- **Resolution and reporting**, with workflow routing that sends each flagged issue to the right person, plus dashboards and regulatory reports.

Underpinning it all is the audit trail: who changed what, when, how, and what broke. For a regulated firm that's the feature that sells the rest.

## The numbers he cites

Vemuri shares three anonymised examples. An investment bank cut manual processing errors by 70 percent within six months, took reconciliation time from 44 hours to under 45 minutes, and lowered reconciliation operating cost by 40 percent. A $10 billion hedge fund automatically resolves 92 percent of position breaks within minutes. A $50 billion asset manager shortened its daily reporting cycle from six hours to 90 minutes, raised accuracy from 96 to 99.8 percent, and handles three times the transaction volume. The talk doesn't name the firms or detail the methods, so treat these as illustrations of the ceiling.

## Where it goes next

He closes with three directions: AI pattern recognition that predicts and resolves discrepancies from historical data, blockchain ledgers and smart contracts as a shared source of truth between counterparties, and predictive dashboards that forecast issues before they hit operations. His three takeaways are to automate away the spreadsheet work, back automation with strong data governance and validation, and treat reconciliation as a source of real-time insight rather than a back-office chore.

## Who should watch

Engineers and architects joining a fintech or banking data team, and operations leaders making the case for modernising reconciliation. If you already run a streaming reconciliation platform, the architecture slides will feel familiar.

## Related Conf42 talks

- [AI-Driven Financial Reconciliation: Enhancing Accuracy, Speed, and Compliance Through Human-AI Synergy](https://www.conf42.com/Large_Language_Models_LLMs_2025_Naveen_Gowda_financial_reconciliation_compliance) by Naveen Gowda at Conf42 LLMs 2025.
- [The Race You Don't Want to Win - The Hidden Danger in Financial Transactions](https://www.conf42.com/DevSecOps_2024_Paul_Edward_race_financial_transactions) by Paul Edward at Conf42 DevSecOps 2024.
- [Modern Data Warehousing in Banking: How Smart Architecture Drives 60% Faster Analytics](https://www.conf42.com/DevOps_2025_Bharath_Gaddam_data_banking_analytics) by Bharath Gaddam at Conf42 DevOps 2025.

[Watch Jaya Krishna Vemuri's talk](https://www.conf42.com/Chaos_Engineering_2025_Jaya_Krishna_Vemuri_investment_banking_accuracy)

[Watch the talk on YouTube](https://youtu.be/QIhW-O8Q9OU).

## Watch the talk

[Revolutionizing Investment Banking: Cloud-Driven Reconciliation for Financial Accuracy and Efficiency](https://www.conf42.com/Chaos_Engineering_2025_Jaya_Krishna_Vemuri_investment_banking_accuracy) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
