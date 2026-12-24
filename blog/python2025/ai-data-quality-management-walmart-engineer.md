# Why data quality is a budget problem, and where AI helps

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-data-quality-management-walmart-engineer

In short: At Conf42 Python 2025, Walmart software engineer Shashank Reddy Beeravelly surveys AI-driven data quality management, from deduplication to validation at scale.

Bad data is expensive before it is ever wrong in a dashboard. Shashank Reddy Beeravelly, a software engineer at Walmart, opened his Conf42 Python 2025 talk with the cost: data teams spend about 40% of their time on quality issues, which can eat up to a quarter of operating budgets. The rest of the talk surveys how AI techniques attack those issues and what a rollout plan should look like.

Calibrate before watching: this is a business-oriented survey, short and slide-driven, with no Python code and no named tools. The figures are presented as industry and case-study results without sources or methodology, so treat them as the speaker's framing rather than benchmarks.

## Four ways data goes bad

Shashank's problem list is a good checklist for any data platform:

- Incompleteness: many enterprise systems run at only 75 to 80% completeness.
- Duplicates: 25 to 30% of customer and vendor records, wasting effort and producing inconsistent customer contact.
- Decay: corporate data goes stale at roughly 23% a year, and B2B data at 36%.
- The time sink above, which turns all of this into lost engineering hours.

The decay numbers are the ones to remember. A perfectly clean table is a snapshot, and it starts rotting on the day you load it.

## Where AI fits in the pipeline

He groups the AI techniques by job. Anomaly and inconsistency detection fixes errors automatically, which he credits with a 67% lower error rate at 50 times the speed of traditional methods. NLP models standardise records across languages (94% accuracy in his figures). ML models fill gaps in incomplete records, and real-time validation systems check records in flight, at up to 850,000 records per minute.

He then applies this to two sectors. In financial services, ML speeds up transaction validation and fraud checks and cuts the time spent on regulatory reporting. In manufacturing supply chains, real-time validation catches production defects early, and automated supplier data matching turns weeks of manual reconciliation into minutes.

## The rollout plan is the most reusable part

The implementation advice is concrete enough to borrow:

1. Start with a baseline assessment of where your data stands, and set measurable targets for customer, financial and operational data.
2. Size the platform for growth. He suggests planning for 42% annual data volume growth.
3. Run a 10 to 14 week pilot before full rollout.
4. Validate in layers: automated tests, business process validation and user acceptance testing.

## Why it matters downstream

The last section ties quality to outcomes: better demand forecasts and inventory planning, tighter customer segmentation and retention, and less data-management overhead. The argument is the right one even if you discount the percentages: every forecast, model and segment inherits the quality of the rows underneath it.

## Who should watch

Engineering managers and data leads building a case for investment in data quality will find the problem framing and pilot plan useful. Engineers looking for implementation detail, libraries or code should pair it with something more hands-on.

## Related Conf42 talks

- [Sunil Kumar Mudusu: Data Quality and Validation in ML Pipelines](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation), the hands-on counterpart for ML teams.
- [Shashank Reddy Beeravelly on AI for chaos-resilient data quality](https://www.conf42.com/Chaos_Engineering_2025_Shashank_Reddy_Beeravelly_ai_data_quality), his talk on the same theme for a resilience audience.
- [Mario Garcia: How To Generate Test Data for Your Database Project](https://www.conf42.com/Python_2023_Mario_Garcia_generate_test_data_database_project), for testing your validation rules before production data does.

[Watch Shashank Reddy Beeravelly's talk](https://www.conf42.com/Python_2025_Shashank_Reddy_Beeravelly_data_quality_management)

[Watch the talk on YouTube](https://youtu.be/YG4KIWkuBIQ).

## Watch the talk

[AI-Driven Data Quality Management: Boosting Accuracy and Speed with Python](https://www.conf42.com/Python_2025_Shashank_Reddy_Beeravelly_data_quality_management) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
