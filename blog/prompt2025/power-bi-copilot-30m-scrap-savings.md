# Power BI plus Copilot found $30M hiding in food scrap rates

Conf42 Blog, 2026-11-15. https://www.conf42.com/blog/prompt2025/power-bi-copilot-30m-scrap-savings

In short: Victor Gabriel of GEP Worldwide at Conf42 Prompt Engineering 2025 on pairing Power BI dashboards with Copilot prompts to cut a food maker's supply chain costs.

Sometimes the most valuable prompt is a plain question about scrap. At Conf42 Prompt Engineering 2025, Victor Gabriel, a supply chain consultant at GEP Worldwide, told how his team gave a large food manufacturer a Power BI foundation with a Microsoft Copilot prompt layer on top, and how the questions analysts could suddenly ask led to about $30 million in savings on scrap and conversion costs.

The talk title names Kellogg's; in the recording Victor describes the client as a $15 billion food manufacturer with many contract manufacturers across North America. It is a consulting case study, short and practical, with the lessons stated plainly at the end.

## Excel dashboards were not enough

The starting point will sound familiar: data scattered across systems, little real-time visibility into cost, slow detection of margin leakage, and a hard time turning numbers into decisions. The client had dashboards. What it lacked was a fast way to ask why.

## Three pillars, one source of truth

Victor's framework has three parts:

- **Power BI foundation:** real-time dashboards that present the facts.
- **Prompt engineering layer:** Microsoft Copilot for scenario modelling and questions in plain language.
- **Integration engine:** connections to manufacturing systems, supplier portals and finance data, merged into a single source of truth.

The prompt layer is the point of the talk. Instead of filing a request with the data team, an analyst can ask which factors contributed most to scrap variance in Q3 and get visuals and a summary back. Victor's line is that this made advanced analytics usable by people who are not data scientists.

## The answer was in the recipes

The focus stayed on two levers: margin performance (conversion cost, yield, profitability per product) and cost optimisation (supplier cost benchmarking, packaging efficiency, process improvements). Timing helped too: the platform went live during a corporate restructuring, so its numbers fed directly into decisions about which suppliers to consolidate, grow or move production to.

The headline finding was that scrap rates were 15% above industry benchmarks. The prompt-driven analysis traced part of it to product recipes that were not consistent across suppliers. The fixes were unglamorous: standardise the formulas, renegotiate supplier contracts and add live supplier performance alerts. Within 18 months, raw material and packaging scrap reached industry-best levels, and that is where the $30 million comes from.

It is a good reminder that the LLM did not save the money. It shortened the path from a hunch to the spreadsheet row that proved it.

## Lessons that travel

Victor's takeaways apply well beyond food manufacturing:

- Start with business questions, not tools.
- Fix data quality early, because poor data kills good analytics.
- Work cross-functionally; the integration engine only works if finance, operations and procurement share data.
- Use AI to support human judgment, not to replace it.

His getting-started blueprint is incremental: pick three to five high-impact areas, build a simple Power BI dashboard, add Copilot (or another LLM) gradually, track which insights lead to actions, then scale and standardise once value is proven.

## Who should watch

Analytics leads and data engineers in manufacturing, retail or procurement who already have a BI stack and wonder what an LLM layer adds. It is light on implementation detail (no prompt templates, no data model), so treat it as a business case, not a how-to.

## Related Conf42 talks

- [Madhusudan S Vadigicherla on information visibility and collaborative forecasting](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) at Conf42 Golang 2025.
- [Satya Manesh Veerapaneni on AI-powered business intelligence in healthcare](https://www.conf42.com/Golang_2025_Satya_Manesh_Veerapaneni_healthcare_bi_analytics), the same BI-plus-AI idea in another regulated industry.
- [Srinivas Ankam on cloud-native retail distribution](https://www.conf42.com/Golang_2025_Srinivas_Ankam_retail_distribution_supply) for the supply chain engineering side.

[Watch Victor Gabriel's talk](https://www.conf42.com/Prompt_Engineering_2025_Victor_Gabriel_supplychain_savings_bi), part of [Conf42 Prompt Engineering 2025](https://www.conf42.com/prompt2025).

[Watch the talk on YouTube](https://youtu.be/jy1NU0WH6XM).

## Watch the talk

[Power BI & Prompt Engineering: Driving $30M in Supply Chain Savings at Kellogg’s](https://www.conf42.com/Prompt_Engineering_2025_Victor_Gabriel_supplychain_savings_bi) at Conf42 Prompt Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
