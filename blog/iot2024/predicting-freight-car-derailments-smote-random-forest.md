# Predicting freight car derailments with SMOTE, a random forest and one decision tree

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/predicting-freight-car-derailments-smote-random-forest

In short: Maksim Kariagin (Metyis) at Conf42 IoT 2024 on a derailment model for a big European railway that cut accidents 80% and saved $12M a year

Derailments are rare, which is great for the railway and terrible for your training set. At Conf42 Internet of Things (IoT) 2024, Maksim Kariagin, Data Science Lead at Metyis, told the story of a model built for one of the largest railway companies in Europe that predicts which freight cars are likely to derail, and the trick that made it useful to the business: turning a random forest's probabilities into readable risk profiles with a decision tree.

The talk title says roads; the case study is rails. Nobody should complain, since the numbers he reports are an 80% reduction in accidents and $12M a year in savings on repair costs.

## What data goes into a derailment model?

The team started with historical derailments as the target and 78 key parameters pulled from a long list of railway systems, covering January 2016 to July 2019: wagon location by station and track, wagon characteristics and repair history, track incidents and defects, repair schedules, train manifests with cargo weight, wagon technical passports, speed restrictions, weather station data and station coordinates. On top of that came sensor data from the track and the wagons, so the model saw near real-time readings and not only daily records.

They also engineered 30 calculated indicators, such as average cargo weight and time between repairs. Quantitative variables were standardised and categorical ones one-hot encoded.

## How do you train on a 1% event rate?

Here was the first real problem: only 1% of the records were derailments, 99% were non-events. Undersampling the non-events throws away information. A model with no rebalancing at all, Kariagin said, gave poor results. The answer was SMOTE, which generates synthetic minority-class samples from the patterns in the independent variables instead of just duplicating rows at random.

For the algorithm they picked a random forest: strong on lots of tabular data, interpretable through variable importance, and less prone to overfitting than the other models they tried on imbalanced data. It reached a ROC AUC of 0.91, with true positive and false positive rates around the 80% mark in his telling. He makes the point that ROC AUC alone is not enough with this much imbalance, so the team also checked PR AUC, which focuses on how well the model finds the minority class.

## A threshold sized to your inspection crews

The output is a derailment probability per wagon, and the cutoff threshold becomes a business dial. Few inspectors: set it high and look only at the riskiest freight cars. More capacity: lower it and catch wagons with lower, but still meaningful, risk. It's a nice reminder that the threshold is an operations decision, not a modelling one.

## Feature importance is not a risk profile

Gini-based variable importance showed what mattered: concrete track sections, winter, tanker wagons, cargo weight, average speed, gravel ballast, train length, even engineer overtime and work experience. Some of that you can't change (winter keeps arriving). Some you can, like wagon type, cargo weight and track material.

But a ranked list of variables doesn't tell a maintenance team which combination is dangerous. So they fed the random forest's probabilities into a decision tree, trading a little sophistication for rules a human can act on. One profile: fewer than 38.5 wagons, under 51.5 years since issue, and a ratio of speed on the last section to average speed below 1.0385, which carries a 94.5% probability of derailment and covers 21% of cases.

"So not only probability, but clear actionable patterns," Maksim Kariagin said at Conf42 IoT 2024, summing up what the company actually needed.

## Who should watch

Data scientists working on rare-event prediction (fraud, outages, failures), and anyone who has shipped an accurate model that the business then ignored because nobody could explain it. It's a short talk, and the random-forest-into-decision-tree step is the part worth stealing.

## Related Conf42 talks

- Abhijit Joshi on [predictive maintenance in manufacturing](https://www.conf42.com/Kube_Native_2025_Abhijit_Joshi_maintenance_predictive_manufacturing) at Conf42 Kube Native 2025.
- Sudhakar Kandhikonda on [fraud detection](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Kandhikonda_fraud_detection) at Conf42 Machine Learning 2025, another rare-event problem.
- Avraam Tolmidis on [traffic and smart systems](https://www.conf42.com/Machine_Learning_2025_Avraam_Tolmidis_traffic_smart_systems) at Conf42 Machine Learning 2025.

[Watch Maksim Kariagin's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Maksim_Kariagin_data_road_emergency)

[Watch the talk on YouTube](https://youtu.be/uua3MMSTCzk).

## Watch the talk

[Predicting and Mitigating Emergency Situations on the Roads: A Data-Driven Approach](https://www.conf42.com/Internet_of_Things_IoT_2024_Maksim_Kariagin_data_road_emergency) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
