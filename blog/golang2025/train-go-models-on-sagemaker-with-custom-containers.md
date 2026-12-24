# Bringing Go models to AWS SageMaker with your own container

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/train-go-models-on-sagemaker-with-custom-containers

In short: Likhit Mada of Intuit at Conf42 Golang 2025 on SageMaker for FinTech ML, its deployment options, and training Go models via custom Docker images.

SageMaker doesn't ship a Go kernel, but it doesn't need to. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Likhit Mada](https://www.conf42.com/Golang_2025_Likhit_Mada_fintech_aws_sagemaker) of Intuit, a senior software engineer in FinTech, walked through the whole AWS SageMaker lifecycle for financial ML and then showed the escape hatch: write your model in Go, put it in a Docker image, push it to ECR and let SageMaker train and serve it like anything else.

It's a long, thorough product tour of SageMaker, with the Go material concentrated in two places: the bring-your-own-container path and Go as the high-throughput glue around the models.

## Why FinTech teams reach for a managed ML platform

Mada lists the bottlenecks as talent (too few people who know both models and infrastructure), infrastructure complexity (GPUs and distributed compute), compliance and data security, and the gap between a trained model and production inference. SageMaker's answer is to manage the infrastructure so engineers spend their time on models. He said SageMaker gave his model development a roughly 40% boost.

The security pieces he highlighted are the ones a regulator will ask about: IAM for fine-grained access to data and models, a VPC so sensitive financial data never crosses the public internet, and encryption at rest and in transit.

## Three ways to build, from no-code to Go

The tour runs through data prep (JupyterLab, the visual Data Wrangler, EMR for terabyte-scale data, Glue interactive sessions) and then three development modes:

- **Built-in algorithms and JumpStart**: supply data, hyperparameters and compute; pick foundation models with a click.
- **Script mode**: your own Python or R script on supported frameworks like TensorFlow or scikit-learn, with SageMaker handling the rest.
- **Bring your own container**: for algorithms or languages SageMaker doesn't support. This is where Go comes in. You write the model in Go, add a Dockerfile with its dependencies, push to Elastic Container Registry, and create a training job that points at your image, your data and an S3 output path.

Since SageMaker is built on containers anyway, the Go model is a first-class citizen once it's packaged.

## Pick the inference mode by traffic shape

The deployment section is a handy decision table. Real-time endpoints suit continuous traffic and small payloads, like immediate fraud detection. Serverless inference fits bursty traffic that tolerates cold starts. Asynchronous inference handles payloads up to about 1 GB with longer processing. Batch transform covers large offline jobs such as churn prediction. Model Monitor and CloudWatch then watch for drift.

## Go around the model, not only inside it

Mada was candid that Go isn't the first language people think of for ML. He pointed to a growing set of Go ML libraries, Gonum for numerical computing, GoLearn and GoCV among them, and suggested Go for pre- and post-processing of large or streaming data, for calling SageMaker through the AWS SDK for Go, and for Go Lambda functions that trigger retraining when new data or a new image lands. His closing advice is honest: new to ML, start with Python and SageMaker; comfortable in Go and chasing efficiency, bring your own container.

## Who should watch

Engineers evaluating SageMaker for regulated workloads, and Go developers who've been told ML means Python. Skip it if you already run SageMaker in production; most of the tour will be familiar.

## Related Conf42 talks

- [From idea to production: Automate your machine learning workflows with pipelines](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines) by Antje Barth at Conf42 Machine Learning 2021.
- [Natural language modelling with Amazon SageMaker BlazingText algorithm](https://www.conf42.com/Machine_Learning_2021_Dinesh_Subramani_Natural_language_modelling_Amazon_SageMaker_BlazingText_algor) by Dinesh Subramani at Conf42 Machine Learning 2021.
- [Langchain with Golang](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) by Alexandre Evangelista de Souza at Conf42 Golang 2024, for another way to do AI from Go.

[Watch Likhit Mada's talk](https://www.conf42.com/Golang_2025_Likhit_Mada_fintech_aws_sagemaker) or the [YouTube recording](https://youtu.be/DYTYNghY4Es).

## Watch the talk

[Accelerating Fintech Innovation with AWS SageMaker: Unlocking the Power of Predictive Analytics and Machine Learning](https://www.conf42.com/Golang_2025_Likhit_Mada_fintech_aws_sagemaker) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
