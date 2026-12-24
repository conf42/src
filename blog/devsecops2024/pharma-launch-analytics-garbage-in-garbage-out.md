# A drug launch is won or lost in six months, so the data must be clean

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/pharma-launch-analytics-garbage-in-garbage-out

In short: Harpreet Singh (Gilead Sciences) at Conf42 DevSecOps 2024 on predictive models, real-time data and de-identified data pipelines for pharmaceutical launches

A new drug costs $2.6 billion on average to develop, and 60% of its lifetime revenue arrives in the first six months after launch. Harpreet Singh, Director of Sales Analytics & Operations at Gilead Sciences, opened his Conf42 DevSecOps 2024 talk with those two numbers to explain why pharma companies pour so much into launch analytics: there is very little time to correct course, so predictions have to be accurate and the data feeding them has to be trustworthy.

Fair warning on scope: the abstract frames this through DevSecOps, but the talk is mostly about analytics. Security and compliance appear as de-identification, encryption and data quality controls in the pipeline rather than as a security practice of their own.

## Why launches miss

Harpreet's framing figures: 66% of drugs fail to meet their pre-launch sales projections, the average shortfall is 34%, and development costs are rising 7.5% a year. Analytics-driven launches, he says, achieve 45% higher market penetration than traditional ones and a 23% better launch trajectory within the critical 18-month window.

## What do the models do?

The core model segments physicians by behaviour, using prescriptions, demographics and sales data, so each segment gets its own tactics. Machine learning analyses prescribing patterns, engagement metrics and patient-level data (transactions, medical claims, pharmacy claims), and ensemble models keep predictions stable across market conditions. The KPIs he tracks include prediction accuracy (above 85%), early adoption by doctors and forecast variance, which ML-based models cut from ±25% to ±8%.

## A worked example, with a caveat

His case study is a type 2 diabetes launch into a $28.4 billion market where eight competitors hold 92% share. He is explicit that "this is not a real data", so read it as an illustration of the method. In the scenario, segmentation and real-time insight reach 72% of prescribers in three months against a 65% target, and new patient starts hit 14,500 against a goal of 12,000. AI-driven territory optimisation and patient journey analysis do the rest.

## Garbage in, garbage out, at petabyte scale

The infrastructure section is where engineers will lean in. He describes cloud data warehouses with 3.8 petabytes of processing capacity, third-party data covering about 94% of retail pharmacies, and claims run through layers of quality checks before any model sees them. "It's garbage in garbage out," Harpreet Singh said at Conf42 DevSecOps 2024, which is why data stewardship is a function in its own right. With validation accuracy at 99.8%, he says, the company can change tactics within 72 hours of spotting an insight.

Privacy sits in the integration layer. Sales, demographic and social data are combined only after dedicated companies de-identify and encrypt them, so no individual doctor or patient can be identified. Gaps are filled with imputation.

## How do you roll it out?

Pilot first. Models are expensive in IT infrastructure and business investment, so start in one region (his example is California) or in high-potential territories covering 15 to 20% of the market, tune, then scale nationally. Give each team its own dashboard, refreshed daily or weekly, and add automated alerts so nobody has to stare at it. His slides add retraining every 72 hours to keep up with the market.

## Who should watch

Data engineers and analysts in regulated industries, and anyone building pipelines where privacy rules decide what can be joined. If you came for DevSecOps tooling, this one is about the data.

## Related Conf42 talks

- Harpreet Singh on [AI for drug launch promotions](https://www.conf42.com/Prompt_Engineering_2024_Harpreet_Singh_druglaunch_promotions_pharmaceutical) at Conf42 Prompt Engineering 2024.
- Amit Taneja on [AI-driven drug discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) at Conf42 Platform Engineering 2024.
- Rishi Nareshbhai Lad on [real-time APIs in pharma](https://www.conf42.com/Machine_Learning_2025_Rishi_Nareshbhai_Lad_pharmaceutical_time_api) at Conf42 Machine Learning 2025.

[Watch Harpreet Singh's talk](https://www.conf42.com/DevSecOps_2024_Harpreet_Singh_analytics_security_compliance)

[Watch the talk on YouTube](https://youtu.be/CZErmM231TI).

## Watch the talk

[Leveraging Data Analytics for Enhanced Security and Compliance in Pharmaceutical Launches](https://www.conf42.com/DevSecOps_2024_Harpreet_Singh_analytics_security_compliance) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
