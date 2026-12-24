# Ten ways ML projects fail, and domain knowledge fixes the worst

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/ten-ml-project-failure-modes

In short: Karl Weinmeister (Google) at Conf42 Machine Learning 2021 on ten common ML project failures, from missing baselines to drift, and the tools that help

Most ML projects stall for reasons that have nothing to do with the algorithm. At Conf42 Machine Learning 2021, Karl Weinmeister, Engineering Manager for Cloud, AI and ML at Google, walks through ten things that go wrong with ML projects, grouped into building a model, model accuracy, transparency and fairness, and MLOps, each paired with a practice and a Google Cloud tool.

It is a checklist talk with a Google Cloud slant: every problem gets a product, mostly from Vertex AI. The practices underneath travel well beyond it.

## Building a model: goals, prototypes, training time

**1. No goal, no baseline.** Your model has to serve a business goal, and you need to know how the current approach performs, whether manual, rule-based or an older model, to know whether you have improved anything. He recommends a 30-minute DeepMind video on product management for AI and draws three lessons: stay focused on the goal but flexible on tactics, set milestones you can adapt because research is hard to schedule, and involve users at every stage. He adds a quick fit test: predictive analytics on historical data, unstructured data such as images and text, automation of manual steps, and personalisation are good ML territory.

**2. Skipping the prototype.** Start simple. A quick prototype exposes data access problems, unknown integration points and accuracy ceilings early. BigQuery ML trains models from SQL in the data warehouse, and AutoML gives a performance baseline plus feature importances that hint where feature engineering could pay off.

**3. Training takes days.** When every experiment means waiting until tomorrow, iteration dies. Serverless training on Vertex AI spreads jobs over GPUs and runs hyperparameter tuning, and Cloud TPUs are there for heavier workloads.

## Accuracy: imbalance and the plateau

**4. Imbalanced data.** In fraud detection a model that calls everything benign scores well and is worthless. The TensorFlow tutorial on imbalanced data covers class weighting, oversampling, undersampling and synthetic data with packages such as SMOTE. Weinmeister says class weighting worked best for him. In AutoML, switching the optimisation objective to area under the precision-recall curve helps the minority class, and the confusion matrix shows which class is losing.

**5. Accuracy stops improving.** This is the one that kills projects, and his answer is the most useful part of the talk. Modelling flight delays, he joined BigQuery public weather data to airports by latitude and longitude. It helped, but not much: a study he cites puts extreme weather at about 6% of the root causes of delays, while the biggest cause is the aircraft arriving late. Better data engineering would follow the chain of inbound flights instead. "So that's my number one tip is look at improving domain expertise for the problem you're trying to solve," Karl Weinmeister said at Conf42 Machine Learning 2021. More and more varied data, feature engineering, removing features that overfit, other architectures, tuning and ensembling come after that, with AutoML as a gut check of what the data allows.

## Transparency and fairness

**6. The model does not serve all users well.** Use a responsible AI framework and ask the questions early: who is the user, what are the risks, how was the training data collected, sampled and labelled. The What-If Tool slices data and lets you change inputs to see how predictions move, so it is almost like a debugging tool for your model. TensorFlow Model Analysis reports metrics per slice; in the Chicago taxi tips example, trips at 5 and 6 a.m. are rare, which shows up as uneven accuracy by hour.

**7. The model ships with no documentation.** Software ships with docs, models usually do not. Explainable AI shows which features drive predictions, and model cards, with a Model Card Toolkit that can plug into a TensorFlow Extended pipeline, record data collection, performance curves and architecture.

## MLOps: bad models, drift and traffic spikes

**8. A bad model reaches production.** Vertex Pipelines codifies the build steps and adds CI/CD-style guardrails and tests before deployment.

**9. Accuracy drifts downward.** Unlike a unit test, ML degrades gradually as the world shifts. Continuous evaluation samples predictions against ground truth, and continuous training retrains on a schedule or when enough data changes, with the trick being neither too many models nor stale ones. Vertex Model Monitoring watches for drift and training-serving skew.

**10. Inference load is spiky.** Vertex Prediction endpoints autoscale between a minimum and maximum node count, with logging and GPU options.

## Who should watch

Team leads and engineers starting their first production ML project, especially on Google Cloud. Seasoned MLOps people will recognise most of the list, but the flight delay story is worth the time.

## Related Conf42 talks

- [Tempest van Schaik on responsible AI in health, from principles to practice](https://www.conf42.com/Machine_Learning_2021_Tempest_van_Schaik_Responsible_AI_in_Health), which goes much further on problem six, also at Conf42 Machine Learning 2021.
- [Hila Fox on monitoring AI pipelines' output as a product](https://www.conf42.com/Machine_Learning_2021_Hila_Fox_Monitoring_AI_Pipelines_Output_As_Product), problem nine in practice.
- [Antje Barth on automating ML workflows with pipelines](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines), problem eight on AWS.

[Watch Karl Weinmeister's talk](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects)

[Watch the talk on YouTube](https://youtu.be/LiRMZSlBzW0).

## Watch the talk

[10 Things That Can Go Wrong with ML Projects (and what you can do about it)](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
