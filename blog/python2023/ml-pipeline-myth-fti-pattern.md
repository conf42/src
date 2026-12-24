# Nobody ships the end-to-end ML pipeline; split it into three

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/ml-pipeline-myth-fti-pattern

In short: Jim Dowling (Hopsworks) at Conf42 Python 2023 on replacing the monolithic ML pipeline with feature, training and inference pipelines on a shared feature store

The end-to-end ML pipeline from the MLOps diagrams is a myth, according to Jim Dowling, CEO of Hopsworks. At Conf42 Python 2023 he argued that real systems are three separate Python programs (a feature pipeline, a training pipeline and an inference pipeline) glued together by a feature store and a model registry, and that you can build one without becoming an infrastructure engineer.

"You don't need to become a dockers or a Kubernetes expert in order to do ML ops," Jim Dowling said at Conf42 Python 2023. The talk is his case for that claim, followed by a credit-scoring demo.

## What's wrong with one big DAG?

He starts with the diagrams: Google's MLOps chart, Databricks' version, the classic TensorFlow Extended flow where data enters on the left and a served model leaves on the right, all in one orchestrated graph. "I've never seen an end to end pipeline written like this," he said. Kubeflow Pipelines gets singled out for promising reusable components that save you rebuilding each time, which he has never seen happen in practice.

His objection is coupling. Training deep learning models wants GPUs; feature engineering doesn't, so a single pipeline ends up burning GPUs on pandas. New data might arrive daily while predictions run hourly. "Inference should not be coupled to feature engineering when they run at different cadences," he said. A monolith also stops you reusing features across models and makes a minimal viable ML product harder to reach.

For developers, he says, MLOps comes down to testing, versioning and small changes: get a working system with a baseline, then improve it, with features and models both tested and versioned so you can upgrade one without breaking the other.

## The FTI pattern

His replacement is what he calls the FTI pattern:

- **Feature pipeline**: reads raw data, computes features (and labels, for supervised learning) and writes a DataFrame to the feature store. It's operational, so you schedule it with Airflow or something like Modal on an hourly or daily cron.
- **Training pipeline**: selects features and labels from the feature store, trains the model and saves it to a model registry. It can run on a laptop or in Colab, on demand, when the model goes stale.
- **Inference pipeline**: reads new features and the model, makes predictions and writes them where a dashboard or an operational system will use them, logging as it goes.

On the feature side he compares the options honestly. Pandas tops out around 10 GB and Polars around 100 GB, per his slides. Spark scales but is harder to debug and operate. SQL has low overhead but turns things like embeddings into UDF misery. Flink gives low-latency features on clusters of 10,000+ nodes, at the price of complexity and a Java-centric API.

## Point-in-time joins and the skew you didn't notice

The feature store earns its place in the middle of the talk. Tables of features are feature groups, each with a primary key and, ideally, an event-time column. Selecting features from several groups into a feature view lets the store do a point-in-time correct join, so no row picks up values from its own future. That's data leakage, and writing that join by hand is a wall of SQL; in the Hopsworks Python API it's a select and a join on two feature groups.

The feature view also carries model-specific transformations. Features are stored untransformed (a categorical column stays unencoded, because CatBoost wants it raw and gradient-descent models want it encoded), and the view applies a label encoder or standard scaler when it reads training data, batch inference data or an online feature vector. Do that by hand in two places and the training and inference code drift apart, which he calls skew. Because scaling needs state such as the training set's mean, the predictor class initialises the feature view at the training dataset version the model was trained on.

## The demo: credit scores on free tiers

The demo is the credit-scoring tutorial from the Hopsworks tutorials repo, run in notebooks on his laptop. A backfill pipeline reads CSVs of loan applications, bureau balances, credit card data and payment installments into feature groups; one has 72 features. A second feature pipeline generates synthetic rows from the historical distributions, a handy trick when the real data can't leave the bank. He creates a feature view with a label encoder on categorical columns and a standard scaler on numerical ones, creates a training dataset with an 80/20 split, trains a scikit-learn random forest or XGBoost model, and registers it. The batch inference notebook pulls the model and the new data and writes predictions.

He sketches a serverless stack around it: Modal schedules the pipelines, Hugging Face Spaces hosts the UI, and Hopsworks' free tier (25 GB of storage) holds features and models. He counts 40 or 50 public examples built this way, including air quality predictions for Poland and an electricity price forecast for New York.

## Who should watch

Data scientists whose notebook model never made it to production, and ML engineers drowning in orchestration YAML. It's Hopsworks' API on screen, but the FTI split applies with any feature store, or with none. His serverless-ml.org course is the follow-up.

## Related Conf42 talks

- Tomas Fernandez on [MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) at Conf42 Machine Learning 2024.
- Noa Goldman's [hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.
- Tim Markin on [feature stores](https://www.conf42.com/Machine_Learning_2026_Tim_Markin_feature_stores_management) at Conf42 Machine Learning 2026.

[Watch Jim Dowling's talk](https://www.conf42.com/Python_2023_Jim_Dowling_pipeline_myth_production_ml_systems_feature_training_inference_pipelines)

[Watch the talk on YouTube](https://youtu.be/nQR3fz1KD3g).

## Watch the talk

[The machine learning pipeline is a myth - build production ML systems with feature/training/inference pipelines](https://www.conf42.com/Python_2023_Jim_Dowling_pipeline_myth_production_ml_systems_feature_training_inference_pipelines) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
