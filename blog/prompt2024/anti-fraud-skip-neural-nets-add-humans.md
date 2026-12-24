# Fraud adapts faster than your neural net trains, so stack boosting and humans

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/anti-fraud-skip-neural-nets-add-humans

In short: Pavel Zapolskii (Exness) at Conf42 Prompt Engineering 2024 on building fintech anti-fraud with gradient boosting, market data and independent human filters

A payment system that quotes a fixed EUR/USD rate and lets the customer decide later whether to pay has just sold a free currency option. Pavel Zapolskii, Senior Quantitative Researcher at Exness, opened his Conf42 Prompt Engineering 2024 talk with that bug and spent the rest of it on how to catch the people who exploit it. His advice is deliberately unfashionable: skip the neural networks, build an ensemble of boring models on the right data, and put analysts and an operations team around the model, because independent filters multiply.

The abstract promises a framework that gets 80% of the result for 20% of the effort, and the talk delivers it as a design walk-through from a simple model to a full platform.

## What counts as fraud?

His definition is metric-first: fraud is customer action the company didn't intend that degrades a key metric. If the customer exploits the company's own inefficiencies, it's endogenous; otherwise exogenous. Framing it that way lets you measure each fraudster by the drop they cause in money, retention or whatever the metric is.

Two examples set the range. In free-to-play games, cheaters use software to bypass paywall levels meant for very skilled players or paying ones, which also ruins online competition; the tell is attempts per level and how fast a hard level falls. In fintech, the currency case: the billing system fixes the rate when the application is submitted, the customer watches the market, and pays only if the euro moved their way. The insurance on that option costs the customer nothing, so the strategy has a positive expected value.

## Why not neural networks?

Probability and ML work when the same event repeats under similar conditions. Fraud doesn't oblige. Zapolskii compares anti-fraud to a gladiator arena where you never know what happens next: the same scheme comes in many variations and adapts to your defences. Pavel Zapolskii said at Conf42 Prompt Engineering 2024 that because of this, "neural networks go bad faster than you set it up."

His list of what works: quantile regression on enriched data, Monte Carlo probability estimates, tree-based models (XGBoost, LightGBM, CatBoost), automatic ARIMA-GARCH, and plain trend-and-variance detection. What he'd avoid: deep learning, RNNs, Temporal Fusion Transformers and Lag-Llama.

The starting model is simple. Build a payment cost metric (money in one currency, money out in another, commissions, normalisation), use gradient boosting with autoregression to predict it and its confidence interval, and check whether actual values fall inside. Drill into segments, a country such as India for instance, and a hypothesis appears: something odd is going on with rupee and dollar payments.

## What breaks when you take it to production?

Deployment looks easy: train offline on the data lake, run the model in a persistent Kubernetes pod reading user data from Kafka, reload it on a cooldown. Then three problems show up.

- **User data isn't enough.** This fraud is defined by market moves, so the model needs currency quotes, which means engineers building an efficient market-data reader, a market provider and an aggregator, data-quality checks, and time-based joins with correct timestamps. All without slowing the product.
- **The target is too broad.** Payment cost splits into commission costs, market arbitrage, timing, and payment-system and counterparty costs. Each fraud type needs its own metrics, and the result is a stack of models plus a decision rule that matches your risk appetite. He describes supervised gradient boosting as a set of smart ifs, with the smartest if still yours to set.
- **Load is uneven.** Spark on CPU fell short; his team moved to Trino, which handles memory better (GPU Spark is an option but fiddly). At peak times the product's core functions get the resources, so the anti-fraud block either runs a cheap version that catches the biggest fraudsters, or recalculates a few minutes after load settles.

## Where do the people come in?

This is the part he calls the most important. Treat the ML model, the analysts' filters and the operations team as independent catchers with probabilities P1, P2 and P3. The chance a fraudster slips past all three is the product of their misses, so overall detection is 1 - (1-P1)(1-P2)(1-P3).

The worked example: analysts notice a metric drop in India tied to one payment system. ML engineers predict the metric and isolate the quantiles with odd behaviour; the clear cases get blocked immediately, while borderline ones, where the model is near average accuracy, go to the operations team to judge by hand.

Monitoring closes the loop. Online, track the potential business cost of fraud and how it behaves, as an early warning. Offline, use PR-AUC given the class imbalance, watch the false positive rate to protect honest users, and retrain when the model degrades.

## Who should watch

ML engineers and data scientists in payments, trading or gaming who are tempted by a shiny model for fraud. It's light on code and strong on system design.

## Related Conf42 talks

- Satyanandam Kotha on [real-time fraud detection at scale](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection) at Conf42 Machine Learning 2025.
- Venkateswarlu Boggavarapu on [financial fraud detection with graph databases](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) at Conf42 Machine Learning 2025.
- Giriprasad Manoharan on [AI and data engineering for banking fraud](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection) at Conf42 Observability 2024.

[Watch Pavel Zapolskii's talk](https://www.conf42.com/Prompt_Engineering_2024_Pavel_Zapolskii_machinelearning_antifraud_systems)

[Watch the talk on YouTube](https://youtu.be/XbwDFsVD7go).

## Watch the talk

[Leveraging Machine Learning to Create a Reliable Anti-Fraud System](https://www.conf42.com/Prompt_Engineering_2024_Pavel_Zapolskii_machinelearning_antifraud_systems) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
