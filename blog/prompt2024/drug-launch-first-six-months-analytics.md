# A drug launch is won or lost in its first six months

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/drug-launch-first-six-months-analytics

In short: Harpreet Singh (Gilead Sciences) at Conf42 Prompt Engineering 2024 on the sales analytics, KPIs and data stack pharma uses to steer a drug launch.

A new drug costs around $2.6 billion to develop, and the company gets only a few years of exclusivity to earn it back. At Conf42 Prompt Engineering 2024, Harpreet Singh, Director of Sales Analytics & Operations at Gilead Sciences, explained how pharmaceutical companies use sales data analytics to make the launch window count, and why the first six months matter more than the rest of the first year combined.

Honest scope first: despite the title, prompts barely feature. This is a talk about the analytics side of pharma commercial operations: the models, the KPIs and the data platform behind a launch. Watch it for that.

## Why are the first months so critical?

His framing is economic. Market timing decides a lot, being first in a therapeutic area is a competitive advantage, and, by his figure, 60 percent of the revenue is generated in just the first six months of the launch. So a company has a short time to see what is happening in the market and react, and analytics is how it sees.

## What do the models actually predict?

Pharma sits on rich data: prescribers, patient-level data, medical claims, hospital purchasing. On top of it he lists the main jobs for predictive models and machine learning:

- **Physician targeting.** AI-driven segmentation finds the high-potential prescribers to engage before and after launch.
- **Pricing.** Models take multiple inputs and suggest a price that stays competitive.
- **Forecasting.** He puts current models at 80 to 90 percent accuracy.
- **Territory deployment.** Deploying sales territories with these models gives, in his words, at least 30 percent efficiency.

## How much does real-time processing buy?

With millions of data points and a narrow window, speed is the point. Real-time processing, he said, cuts the market response time from about 15 days to around three, and lets a team adjust its launch strategy within 72 hours. During those first six months, that is the difference between correcting course and reading about it in the quarterly review.

## Which KPIs tell you a launch is on track?

Two stand out. Conversion: how many doctors actually prescribe the product early on. "If you can achieve 15, 20 percent conversion in first three months, that kind of correlate with 85 percent of the probability of you would achieve, your first year target," Harpreet Singh said at Conf42 Prompt Engineering 2024. Persistency and adherence: how long patients stay on therapy at three and six months. Early conversion gives the launch momentum; persistency builds brand loyalty. He tracks these weekly or monthly, and mentions at least 50 KPIs across the pre-launch and post-launch phases.

## What does the data stack look like?

At petabyte scale, pharma companies are investing heavily in cloud data warehouses on AWS that handle millions of transactions per second. Python and R models run on top, and hundreds of Tableau and Power BI dashboards feed sales, marketing and finance with the reports each of them needs.

## Best practices that apply outside pharma

Three of his practices travel well to any analytics team:

- **Data quality first.** Garbage in, garbage out; dedicated teams validate millions of records and data governance frameworks audit them continuously.
- **Pilot before you go national.** Instead of a nationwide model costing millions, test a new-patient prediction model in one territory, collect feedback from sales and marketing, fine-tune, then roll out.
- **Keep watching the model.** Update it, check for bias and track its performance over time.

## Who should watch

Analysts and data engineers in life sciences, and anyone building forecasting or targeting models for a business with a short, expensive window. Expect a domain overview from a practitioner, not code and not prompt engineering.

## Related Conf42 talks

- Sijo Valayakkad Manikandan of Nike on [retail forecasting with AI models](https://www.conf42.com/Prompt_Engineering_2024_Sijo_Valayakkad_Manikandan_retail_forecasting_ai).
- Amit Taneja on [AI-driven drug discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) at Conf42 Platform Engineering 2024.
- Vamsi Upputuri of Gilead Sciences on [Python in drug development](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python).

[Watch Harpreet Singh's talk](https://www.conf42.com/Prompt_Engineering_2024_Harpreet_Singh_druglaunch_promotions_pharmaceutical)

[Watch the talk on YouTube](https://youtu.be/RFTaKTEH9g4).

## Watch the talk

[Enhancing Drug Launch Success Through Prompt-Driven Sales Data Analytics in the Pharmaceutical Industry](https://www.conf42.com/Prompt_Engineering_2024_Harpreet_Singh_druglaunch_promotions_pharmaceutical) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
