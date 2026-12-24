# Resilient supply chains start with everyone reading the same forecast

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/shared-forecasts-make-supply-chains-resilient

In short: Madhusudan S Vadigicherla of Integra Lifesciences at Conf42 Golang 2025 on shared production forecasts, standard calendars and SKU segmentation.

A container can sit full of stock outside a warehouse door while customer service tells a buyer the item is out. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Madhusudan S Vadigicherla](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) of Integra Lifesciences argued that most supply chain fragility looks like that: the data exists, but the people who need it can't see it. His fix is shared production forecasts, one planning calendar and one set of metrics across distribution centres, plants and suppliers.

Fair warning for Gophers: this is a supply chain management talk with no Go in it. It's built around a case study from a consumer goods client, and it's most useful to engineers who build the planning and integration systems that sit under those processes.

## The forecast has to travel the whole chain

His model case is an intercompany network. A distribution centre in one country generates the forecast and sends it to a manufacturing plant in another. The plant then has to buy raw materials from its suppliers, build the product and ship it back. If any hop works from a different number, someone either overproduces or misses orders.

Shared visibility, in his definition, means the distribution centre, the plant and the suppliers all talk about the same SKU-level numbers: what you want to sell, what you want to produce and what you need to buy. Whether partners see it in your system or theirs matters less than that they see it at all. Industries call this synchronised or integrated business planning; the talk is a field report on making it actually happen.

## Standardise the calendar before you standardise the model

The less glamorous point is the important one. A thermometer and a hair dryer don't forecast the same way, so business units invent their own terms, calendars and KPIs. Vadigicherla's project spent much of its effort on a unified terminology, a common calendar for forecast generation timing, and shared performance indicators, so data from different units could be combined at all.

He was careful to say this isn't a one-size-fits-all model. You keep local calibration for each product portfolio, but the plumbing and vocabulary are common. Anyone who has tried to join two datasets with different fiscal weeks will feel this one.

## Segment, then spend your effort on the A items

The project used Pareto-style segmentation: classify SKUs as A, B or C by revenue contribution, then look at volatility and coefficient of variation. The high-value, critical components got the focus, with advance notifications to suppliers. That's where most of the lead-time gains came from.

## What the case study reported

In the talk, Vadigicherla reported these results once the implementation was done:

- Overall equipment effectiveness across manufacturing up 15%.
- Lead time for the A items cut by 25%.
- A 30% improvement in stockout reduction for mission-critical components.
- Communication across functions improved by 40%.

The abstract quotes slightly different figures (30% lead-time reduction), so treat the numbers as one project's self-reported outcome, not a benchmark. He also stressed that measurement and reinforcement keep it working: a KPI that's defined but never measured won't drive adoption, and segmentation done today will be stale in a few months.

## Who should watch

Engineers and analysts building ERP integrations, demand planning or S&OP tooling who want the business view of why the data contracts matter. If you came for goroutines, skip this one and come back when your planning team asks why their forecasts don't match the plant's.

## Related Conf42 talks

- [Demand Forecasting in Supply Chain Using Artificial Intelligence Basis Machine Learning](https://www.conf42.com/Machine_Learning_2025_Jubin_Thomas_forecasting_supply_chain) by Jubin Thomas at Conf42 Machine Learning 2025, for the modelling side.
- [Leveraging AI for Resilient Supply Chains](https://www.conf42.com/DevSecOps_2024_Madhusudan_S_Vadigicherla_ai_supply_chains), Vadigicherla's own earlier talk at Conf42 DevSecOps 2024.
- [Proactive Incident Management: Leveraging Forecasting Models to Enhance Retail Operational Resilience](https://www.conf42.com/Incident_Management_2024_Sijo_Valayakkad_Manikandan_43_forecasting_retail_resilience) by Sijo Valayakkad Manikandan at Conf42 Incident Management 2024.

[Watch Madhusudan S Vadigicherla's talk](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) or the [YouTube recording](https://youtu.be/rrMx-GE93b0).

## Watch the talk

[Strengthening Supply Chains: Harnessing Information Visibility and Standardized Collaborative Forecasting](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
