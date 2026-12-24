# Your model works in winter. It still recommends coats in summer

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/mlops-intro-why-models-need-more

In short: Ryan Dawson (Seldon) at Conf42 Site Reliability Engineering 2020 on why running ML in production differs from DevOps, from training to drift detection

A model can be bug-free and still go wrong because the world changed. At Conf42 Site Reliability Engineering 2020, [Ryan Dawson](https://www.conf42.com/Site_Reliability_Engineering_2020_Ryan_Dawson_machine_learning_in_production), an engineer on the Seldon open-source team, gave SREs an introduction to MLOps: how the build, deploy and monitor loop for machine learning differs from the DevOps one, and which tools sit at each stage.

It's a 101 aimed at ops people, and a clear one. Dawson works on Seldon Core, so expect its examples in the serving section.

## Why isn't MLOps just DevOps with bigger files?

"Fundamentally, MLops is different from DevOps because machine learning is different from programming," Ryan Dawson said at Conf42 Site Reliability Engineering 2020.

Programs codify rules. Models capture patterns from data and reapply them to new data, so the training data becomes part of the artifact. He cites surveys suggesting 80% to 90% of models never make it to live, and points to the Hidden Technical Debt in Machine Learning Systems paper, where the ML code is a tiny box surrounded by data collection, processing, infrastructure and monitoring.

His worked example: a salary benchmark model built with scikit-learn. One prediction is easy. Then the business wants it every year, then another department wants it, and suddenly you need a predict function behind a REST API, in a Docker image that shouldn't contain the training data. Hence the common pattern of pickling the model to a file and loading it into a separate serving app.

## How is the workflow different?

In DevOps the trigger is a code change in Git, Jenkins builds, an executable in a Docker image gets promoted. In ML the trigger might be new data, which won't live in Git once it reaches gigabytes, and the work is exploratory: a slice of data on a laptop, longer experiments in a hosted environment, Jupyter notebooks, a serialised model at the end. Dawson focuses on offline training, the more common case, where training is separate from prediction.

Organisational silos make it harder. A data scientist hands notebooks to a DevOps team, and the DevOps team's reaction is, roughly, what is this? Mature setups have data engineers, data scientists and ML engineers with clear handoffs.

## Where do the tools fit?

He splits the lifecycle into data prep, training, serving, and rollout plus monitoring, and the tool sprawl gets easier to read:

- **Training**: Kubeflow Pipelines, MLflow, Polyaxon. Pipelines look like CI, but they are also parameterised experiments: run the same pipeline with different step sizes and pick the best model, which means you need an automated definition of best.
- **Serving**: TensorFlow Serving, TorchServe, cloud offerings, and framework-agnostic Seldon Core and KFServing, both in the Kubeflow ecosystem. In Seldon, a Kubernetes custom resource points at a storage bucket URI and names the toolkit.
- **Rollout**: A/B tests over a statistically significant sample, shorter canaries as a sanity check, and shadowing, where the new model gets all the traffic but only the live model's answers go back. In Seldon you set a traffic percentage per model in the manifest.
- **Monitoring**: Prometheus metrics and Grafana dashboards out of the box, plus asynchronous request logging to Elasticsearch for audits and for comparing a shadow with the live model.

## What can go wrong after deploy?

The interesting part. Outliers: models can be overconfident on data far from the training distribution, giving high probabilities to answers that are completely wrong. Drift: the whole input distribution moves, like a fashion recommender trained on winter purchases that keeps pushing coats into the summer. Detectors fed asynchronously from live traffic can flag both, and can also watch for adversarial inputs.

Then governance: explaining why a loan was denied, spotting bias, and reproducing exactly what was trained when. That last one is harder than in DevOps, because you need the data, every transformation, the parameters, and luck with randomness.

## Who should watch

SREs and platform engineers about to inherit their first model in production. Data scientists curious what their ops colleagues worry about will get the other half of the picture. If you already run Seldon or KFServing, skip to the drift section.

## Related Conf42 talks

- Tomas Fernandez on [taking MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production).
- Noa Goldman's [hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience).
- Sudarshan Kasera on [monitoring drift in models](https://www.conf42.com/Machine_Learning_2026_Sudarshan_Kasera_monitoring_drift_models).

[Watch Ryan Dawson's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Ryan_Dawson_machine_learning_in_production)

[Watch the talk on YouTube](https://youtu.be/UlmCJl8ZsT4).

## Watch the talk

[Machine Learning in Production: An Intro to MLOps](https://www.conf42.com/Site_Reliability_Engineering_2020_Ryan_Dawson_machine_learning_in_production) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
