# ML expense forecasting starts with your cost-centre hierarchy

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/expense-forecasting-starts-with-cost-centers

In short: Mizuho's Vishal Gangarapu at Conf42 Machine Learning 2025 on structuring expense data so ML can classify, flag anomalies and forecast costs.

Before any model touches your expense data, someone has to decide which cost centre owns the data subscription fee. That is the unglamorous starting point of Vishal Gangarapu's talk at Conf42 Machine Learning 2025. Gangarapu, Executive Director for Finance Data Analytics and Transformation at Mizuho, makes the case that ML expense management lives or dies on taxonomy, and only then on algorithms.

## Why the old way misses

He opens with the baseline: forecasts built without historical patterns drift far from actuals, expenses land in the wrong categories, and budgets swing between the start of the cycle and the end. Finance teams lose their time to reconciliations instead of decisions. His examples come from financial services, but he says the ideas apply to any industry with a budget.

## Get the hierarchy right first

The most useful section for engineers is a short lesson in how finance actually models money. Cost centres are where expenses are booked; profit centres generate revenue. Every profit centre needs a matching cost centre, but pure cost centres like HR, IT and facilities have no profit centre at all. Expenses then fall into three buckets in his framework: direct (tied to revenue activity, about 38% of the total), allocated overhead that waterfalls one way from shared functions to front-office units (about 45%), and variable costs that scale with revenue and book straight to profit centres.

If you have ever been handed a "just predict the costs" ticket, this ten-minute primer is worth the watch on its own. Your features are only as clean as the chart of accounts behind them.

## Three models, in order of ambition

The data foundation comes next: transaction metadata, historical categorisation, normalised vendor information, primary and foreign keys, and 12 to 18 months of history before you trust a forecast.

Then the use cases, starting small:

- **Automated classification** of transactions into categories using amounts, vendor timing patterns and payment methods as features.
- **Anomaly detection** for spikes and misallocations, with dynamic thresholds that respect seasonality and a human review loop that feeds back to cut false positives.
- **Time-series forecasting**, matched to horizon: ARIMA for stable short-term costs like IT, other approaches for volatile ones like compliance, and ensembles beyond a year, measured with MAPE.

The abstract promises 91% accurate cost allocation, 87% anomaly precision and hidden savings of 12-18%. In the closing case study, a financial firm cut its misclassification rate from 30% to 6% and processing time by 76%, over an 18-month programme.

## The team is the hard part

Gangarapu's implementation roadmap puts the cross-functional team (engineers, data specialists, financial analysts) ahead of deployment, and says that is where many organisations fumble: buying a model is quick, getting value from it is not. Start with classification and anomaly detection, give time-series forecasting a couple of months, and budget for continuous recalibration as the organisation changes.

## Who should watch

Data and ML engineers who support FP&A or controllership teams, and finance leads wondering what "add ML" actually requires. It is a practitioner overview, light on code and heavy on domain structure, which is the part engineers usually lack.

## Related Conf42 talks

- Rakesh Jha (DXC Technology) on [LLM-driven real-time accounting ledgers](https://www.conf42.com/Large_Language_Models_LLMs_2026_Rakesh_Jha_ledgers_finance_accounting).
- Venkat Kamma on [predictive project financial governance in Go](https://www.conf42.com/Golang_2026_Venkat_Kamma_from_reactive_predictive).
- Balakumaran Sugumar (Synchrony) on [machine learning in payment systems](https://www.conf42.com/Machine_Learning_2026_Balakumaran_Sugumar_anomaly_detection_signals).

[Watch Vishal Gangarapu's talk](https://www.conf42.com/Machine_Learning_2025_Vishal_Gangarapu_expense_insights_management)

[Watch the talk on YouTube](https://youtu.be/d7WeekZDZ28).

## Watch the talk

[Machine Learning for Smarter Expense Management: Transforming Financial Data into Strategic Insights](https://www.conf42.com/Machine_Learning_2025_Vishal_Gangarapu_expense_insights_management) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
