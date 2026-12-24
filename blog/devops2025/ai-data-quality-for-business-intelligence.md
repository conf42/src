# Bad data is the BI problem, and AI can clean it at scale

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/ai-data-quality-for-business-intelligence

In short: Shashank Reddy Beeravelly of Walmart at Conf42 DevOps 2025 on using AI to find, fix and fill data quality gaps in finance and manufacturing.

Every dashboard is only as honest as the table behind it, and most tables are less honest than we'd like. At Conf42 DevOps 2025, Shashank Reddy Beeravelly, Software Engineer at Walmart, made the case that data quality is the real bottleneck in business intelligence and that AI (anomaly detection, NLP standardisation and ML-based gap filling) can fix it at a scale manual cleansing never reaches, with examples from financial services and manufacturing and a phased plan for rolling it out.

It's an overview with a lot of figures. The talk presents them as industry and case study results without naming the organisations or methods behind them, so read them as directional.

## Four ways data goes bad

Shashank names four problems most data engineers will recognise. Data teams spend a large share of their time, he says around 40 percent, firefighting quality issues. Enterprise systems are often incomplete, so insights hide in missing fields. A sizeable fraction of customer and vendor records are duplicates, which wastes effort and gives customers inconsistent treatment. And data decays: corporate data goes stale year by year, with B2B data degrading fastest. Each one quietly skews decisions made on top of it.

## What AI does about it

The solutions map onto the problems:

- **Detection and correction**: algorithms that find and fix inconsistencies automatically and much faster than rule-by-rule cleaning.
- **Standardisation**: NLP models normalising data across languages so a global dataset reads consistently.
- **Gap filling**: ML models inferring missing values so nobody has to key them in by hand.
- **Real-time validation**: systems checking records as they arrive, so errors are caught before they reach a decision rather than after.

The last point matters most for BI. Cleaning data after a report has gone to the board is an apology, not a control.

## Finance and manufacturing

In financial services, he describes machine learning accelerating transaction validation and fraud detection, pattern recognition cutting data-related errors and the regulatory risk that comes with them, and automated collection and validation shortening regulatory reporting. In manufacturing supply chains, AI validation watches production data in real time to catch defects, automated harmonisation keeps data consistent across global suppliers, supplier matching and verification drops from weeks of manual work to minutes, and models trained on history predict delivery times more accurately.

He then extends the same story to forecasting and inventory planning, customer segmentation and marketing, and operational overhead, the business outcomes that clean data feeds.

## Roll it out in phases

The practical section is the one to keep:

1. **Baseline first**: assess where your data stands today, then set quantifiable goals for customer, financial and operational data.
2. **Size the platform for growth**: plan for data volumes to keep climbing year on year, so you aren't re-platforming in three years.
3. **Pilot**: a 10 to 14 week pilot to test and refine before going wide.
4. **Validate in layers**: automated testing, business process validation and user acceptance testing.

None of this is AI-specific, which is the point. The model is the easy part; the baseline and the validation layers are what make the numbers believable.

## Who should watch

BI and analytics leads building the case for investing in data quality, and data engineers who want a quick outline of where ML fits in a cleansing pipeline. Engineers looking for specific tools, model choices or code won't find them here. Shashank also gave data-quality talks at Conf42 Chaos Engineering 2025 and Conf42 Python 2025.

## Related Conf42 talks

- [Shashank Reddy Beeravelly on AI-driven data quality management with Python](https://www.conf42.com/Python_2025_Shashank_Reddy_Beeravelly_data_quality_management).
- [Sunil Kumar Mudusu on data quality and validation in ML pipelines](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation).
- [Siyuan Feng on catching data masking failures before test data ships](https://www.conf42.com/DevSecOps_2026_Siyuan_Feng_datamasking_testdata_validation), validation from the privacy angle.

[Watch Shashank Reddy Beeravelly's talk](https://www.conf42.com/DevOps_2025_Shashank_Reddy_Beeravelly_ai_data_strategies)

[Watch the talk on YouTube](https://youtu.be/TG7tBjuy8gw).

## Watch the talk

[Revolutionizing Business Intelligence with AI-Powered Data Quality: Metrics, Case Studies, and Strategies for Success](https://www.conf42.com/DevOps_2025_Shashank_Reddy_Beeravelly_ai_data_strategies) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
