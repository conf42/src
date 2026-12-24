# Check SageMaker for a two-line fix before you build it yourself

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/sagemaker-features-before-from-scratch

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 Machine Learning 2021 on shipping ML on SageMaker by reusing built-in features, with time as the metric

Most ML teams lose months to plumbing that already exists. At Conf42 Machine Learning 2021, Joshua Arvin Lat, CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of the Machine Learning with Amazon SageMaker Cookbook, argues for a blunt rule: before building anything, check whether Amazon SageMaker already does it in two or three extra lines of code. His metric for picking an approach is time.

It is a practical tour of the SageMaker Python SDK, with code from the book's GitHub repository (PacktPublishing/Amazon-SageMaker-Cookbook, about 80 recipes), not an architecture talk. Expect estimators, `fit`, `deploy`, and a running count of how few lines each feature adds.

## Why is time the metric?

A slow build pays for infrastructure, overhead and salaries the whole way, and the requirements may move before you finish.

"If you can build something in 3 hours, I would prefer that over something which can be built in three months," Joshua Arvin Lat said at Conf42 Machine Learning 2021. His summary of the cost side: "time will always be a multiplier".

The opening example makes the point with a lookup table. Anomaly detection maps to the SageMaker Random Cut Forest algorithm, product recommendation to Amazon Personalize, forecasting to SageMaker DeepAR, image and video analysis to Amazon Rekognition, document classification to the BlazingText algorithm and translation to Amazon Translate. His claim: even a newcomer gets a working proof of concept in four to eight hours, and spends the tuning budget only after approval.

## Infrastructure is one line of config

He leads with the compute abstraction. Each stage of the workflow declares its own instance type and count: two instances for data preparation, six for training and tuning, one small one for the endpoint, since inference rarely needs the training hardware. Changing any of those is a single line.

Training instances are transient. They are created for the job and deleted when `fit` returns, so nobody writes cleanup code and nothing idles on the bill. So he recommends going bigger: an ml.m5.2xlarge that runs for two minutes barely registers on the bill and cuts training time. Deploying a DeepAR forecasting model is one `deploy` call with an instance type and count, then a wait of roughly three to five minutes for a production endpoint.

You also don't have to start over. SageMaker takes its 17 or so built-in algorithms, your own container image (an R script included), or your existing TensorFlow, PyTorch, MXNet or Hugging Face code with minimal changes.

## The features worth knowing about

He runs through the catalogue (Processing, Experiments, Feature Store, Autopilot, Studio, Model Monitor, managed spot training, Data Wrangler and more), then shows a few in code. The mindset behind all of them: the cool custom solution loses to whatever solves the problem fastest and cheapest, and some other AWS customer has probably asked for your feature already.

- **SageMaker Debugger**: about three extra lines on the estimator. In his example it saves a snapshot every two steps to Amazon S3 and applies a rule that flags a loss that stops decreasing, handy when the failing job is a distributed run.
- **Automatic model tuning**: three to four lines on top of the same estimator. He sets continuous and integer ranges for three hyperparameters, min_child_weight and eta among them, calls `fit`, and after 15 to 20 minutes gets the best model by the objective metric (validation AUC in his case).
- **SageMaker Clarify**: bias detection before and after training, plus explainability via SHAP values. Configure the data and SHAP configs, run the explainability job, wait three to seven minutes, and get a ranking of which features drove the output, without learning SHAP first.

## Deployment has more shapes than one endpoint

The deployment section is a menu of patterns: a model inside an AWS Lambda function (cheap, minus the other SageMaker features), Lambda calling a SageMaker endpoint to pre- and post-process data, API Gateway mapping templates calling the endpoint with no Lambda at all, and a model in AWS Fargate. On the SageMaker side there are multi-model endpoints (several models behind one endpoint, which cuts cost), multi-container endpoints, A/B testing with production variants, and Lambda's container image support.

## Retraining should not be a calendar reminder

The last part covers automation: new data lands in S3 each month and a better model gets swapped in without anyone rerunning a notebook. Option one combines the SageMaker SDK with the AWS Step Functions Data Science SDK for a linear train, build and deploy pipeline you can trace in Step Functions. Option two is SageMaker Pipelines, the dedicated service, with a graph view where clicking the train step shows its metrics. By his count it costs roughly two to three lines per step, chained together and started with `execute`.

## Who should watch

Engineers and data scientists who are new to SageMaker, or who have used it only for training and haven't touched the rest. It is a 2021 snapshot of a service he says ships something new every month, so check the current docs. If you already run SageMaker Pipelines in production, you can skip it.

## Related Conf42 talks

- Dinesh Subramani on [natural language modelling with the SageMaker BlazingText algorithm](https://www.conf42.com/Machine_Learning_2021_Dinesh_Subramani_Natural_language_modelling_Amazon_SageMaker_BlazingText_algor), also at Conf42 Machine Learning 2021.
- Likhit Mada on [SageMaker for fintech](https://www.conf42.com/Golang_2025_Likhit_Mada_fintech_aws_sagemaker) at Conf42 Golang 2025.
- Tomas Fernandez on [getting MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) at Conf42 Machine Learning 2024.

[Watch Joshua Arvin Lat's talk](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake)

[Watch the talk on YouTube](https://youtu.be/Fv9cbZ0G8Yg).

## Watch the talk

[Pragmatic Machine Learning and ML Engineering in the Cloud with Amazon SageMaker](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
