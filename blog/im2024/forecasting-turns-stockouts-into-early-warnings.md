# A stockout is an incident, and forecasting is its early warning

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/forecasting-turns-stockouts-into-early-warnings

In short: Sijo Valayakkad Manikandan (Nike) at Conf42 Incident Management 2024 on demand forecasting that moves retail incident response from reactive to proactive

In retail, the outage is an empty shelf, and by the time someone notices, the fix is an expensive emergency truck. Sijo Valayakkad Manikandan, a data scientist at Nike who works on forecasting at the scale of millions of time series, argued at Conf42 Incident Management 2024 that demand forecasting is incident prevention: if you can see the stockout coming weeks out, the supply chain team stops firefighting.

The talk is broad, covering the retail value chain, why forecasting is hard, three families of models and two anonymised case studies, and his practical tips for building forecasters are the part most engineers will keep.

## Why does retail need to guess so far ahead?

Goods flow from manufacturer to distribution centre to store to consumer, often across continents and several modes of transport, while customers now expect same-day or even ten-minute delivery. A jacket that needs to be in a city next winter needs to be ordered long before anyone knows how many people want it. Customers are fickle too: a celebrity in the right jacket and demand spikes. Omnichannel retail breaks the old proxy of foot traffic, because a visit to the store may end in an online order, or none.

## One forecast does not fit every team

His clearest framing is the forecast horizon, because each horizon serves different people:

| Horizon | Decisions it feeds |
|---|---|
| 1 to 3 weeks | Store and distribution centre replenishment, inventory allocation, end-of-season clearance |
| 3 to 12 weeks | Workforce optimisation, capacity management |
| 3 to 24 months | Assortment planning, space optimisation, long-lead-time purchasing, S&OP |
| Beyond 24 months | Strategic planning, product design, contractual obligations |

Short-horizon users want high accuracy at the SKU and store level; strategic planners want gallons of milk for a whole region. On top of that come hierarchy (store forecasts must add up to state, region and country forecasts), data fragmentation across POS, e-commerce and payment types, demand volatility, and the trade-off between accuracy and the compute to get it. COVID-19 made all of it worse at once: buying moved online, factories in Wuhan shut, and retailers had to rebuild forecasting to be flexible and resilient.

## Statistics, machine learning or deep learning?

He walks through the three classes with honest trade-offs. Statistical models such as ARIMA and exponential smoothing (including Holt-Winters for seasonality) are simple, interpretable and good for stable demand, but struggle when patterns shift fast. Machine learning (decision trees, random forests, gradient boosting) handles non-linear relationships and external inputs such as weather, promotions and social media buzz, at the cost of more data, compute and explainability. Deep learning (RNNs, LSTMs) captures long-range dependencies for volatile, large-scale forecasting, but needs lots of data and is the hardest to explain to the planners who must trust it.

## How should you start?

This is the section to bookmark. Start with exploratory data analysis to check you are solving the right problem and to find quality issues. Check for gaps and stationarity in the series. Pick metrics that fit the goal, MAPE or WMAPE for example, and always set a naive baseline. "If your advanced models can't beat this, there is something wrong, right?" Sijo Valayakkad Manikandan said at Conf42 Incident Management 2024. Start simple, and skip deep learning when data is thin: with 50 data points, he notes, a naive model may well win. And be able to explain why you chose your model; if you cannot, something is off.

## Did it work anywhere?

He offers two case studies and says up front that he does not have all the details. A global retailer with over 1,000 stores, stuck in reactive last-minute replenishment, moved to an ML demand forecast using weather and regional events and saw 30% fewer stockouts and 25% fewer emergency replenishments. A quick-service restaurant chain with 2,000+ locations, where missing lettuce means missing menu items, used AI-driven forecasting to get 20% fewer ingredient shortages and 15% less food waste. In both, incident management went from reacting to warnings ahead of time.

Looking ahead, he expects more IoT data for real-time inventory, social media and event data for demand sensing, privacy rules shaping what can be collected, and LLMs turning forum and social text into features for demand models.

## Who should watch

Data scientists and engineers new to retail forecasting, and SREs who want to see how incident thinking applies to supply chains. Forecasting veterans will know the material; the implementation tips are still a good checklist for juniors.

## Related Conf42 talks

- Piotr Stepinski on [time series forecasting](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) at Conf42 Machine Learning 2024.
- Ancilia Dmello on [inventory forecasting for retail](https://www.conf42.com/Machine_Learning_2026_Ancilia_Dmello_forecasting_inventory_retail) at Conf42 Machine Learning 2026.
- Mahesh Yadlapati on [cloud-powered retail resilience](https://www.conf42.com/Incident_Management_2025_Mahesh_Yadlapati_retail_aws_resilience) at Conf42 Incident Management 2025.

[Watch Sijo Valayakkad Manikandan's talk](https://www.conf42.com/Incident_Management_2024_Sijo_Valayakkad_Manikandan_43_forecasting_retail_resilience)

[Watch the talk on YouTube](https://youtu.be/11nnMKKW7As).

## Watch the talk

[Proactive Incident Management: Leveraging Forecasting Models to Enhance Retail Operational Resilience](https://www.conf42.com/Incident_Management_2024_Sijo_Valayakkad_Manikandan_43_forecasting_retail_resilience) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
