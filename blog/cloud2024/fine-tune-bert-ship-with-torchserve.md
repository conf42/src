# From fine-tuned BERT to an ECS endpoint, without SageMaker

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/fine-tune-bert-ship-with-torchserve

In short: Deepak Karunanidhi (Novartis) at Conf42 Cloud Native 2024 on fine-tuning BERT, tracking runs in MLflow and serving it with TorchServe on AWS ECS

Training the model is the part data scientists like. Knowing which run produced the good numbers, and getting that model behind an API, is the part that decides whether it ships. At Conf42 Cloud Native 2024, Deepak Karunanidhi, Associate Director for Data Science and Machine Learning at Novartis, walks the full path for a text classifier: a pretrained BERT from Hugging Face, fine-tuned on a GPU, every experiment logged in MLflow, packaged for TorchServe and deployed on Amazon ECS instead of SageMaker endpoints to save cost.

It's an end-to-end overview rather than a deep technical session. Each stage gets a few minutes, which makes it a good map for someone moving from notebooks to production.

## What comes before any training?

Deepak starts with the lifecycle he follows on every project: define the problem (image classification, translation, summarisation, question answering and so on), collect the data, pick performance metrics before training anything, decide the evaluation procedure, clean the data, build a baseline, fine-tune, then deploy.

For text the cleaning steps are the classic NLP ones: strip ASCII noise and special characters, remove stop words, then stemming and lemmatisation, with part-of-speech tags or embeddings where needed. The split is train, test and validation, in ratios such as 70/15/15. The metrics come from the confusion matrix, and he makes the useful point that the problem decides which one matters: if you can't afford to miss a positive, you optimise for recall and accept more false positives.

## Why fine-tune instead of train?

The demo task is binary sentiment classification: "this is an amazing model" should come out positive. Rather than building from scratch, he takes a pretrained transformer from Hugging Face, which offers per-task model families: BERT, RoBERTa, DistilBERT and XLM-RoBERTa for classification, Marian, BART and T5 for translation, GPT-2 and later for chat. BERT (bidirectional encoder representations from transformers, trained with masked language modelling and next-sentence prediction) is the general model; fine-tuning makes it specific to your task and domain.

The code uses AutoTokenizer and AutoModelForSequenceClassification, so swapping BERT for RoBERTa, BioBERT or another model is a command-line argument. Training runs on GPUs with CUDA, split across devices, and the hyperparameters he tunes are mostly learning rate and number of epochs, with batch size alongside. You keep going until recall and precision hit the benchmark the problem needs, which he puts at 85% or 95% depending on the case.

## Which run was that, again?

The best moment is the slide of plain training code: load data, extract n-gram features, train, compute accuracy. Then the question every ML engineer has asked. Deepak Karunanidhi said at Conf42 Cloud Native 2024: "Now, what version of my code was this result from? No idea."

MLflow is the fix. Wrap training in a run, log parameters and metrics, store everything in a backing store (S3 in his setup), and use the built-in UI to compare runs by timestamp, features, accuracy, precision and recall. When you fine-tune dozens of times with different seeds and parameters, it is the only way to know which one to promote.

## How does the model get to production?

Serving is TorchServe. A trained, evaluated model is converted to a MAR file and placed in a model store; TorchServe exposes an inference API and a management API, and one instance can serve several models.

The AWS layout:

1. Train on a GPU machine and push the MAR file to S3 with a script.
2. Build a Docker image and push it to ECR.
3. A Jenkins CI/CD pipeline deploys it to ECS, on EC2 in his case (Fargate also works), with a load balancer in front.
4. Applications call the TorchServe inference API.

He chose this over SageMaker endpoints for cost. The trade-off isn't explored in detail, but the reason is stated plainly, which is more than many architecture talks manage.

## Who should watch

Data scientists who have fine-tuned a transformer and now need to track and serve it, and engineers asked to host a PyTorch model on AWS without SageMaker. MLOps veterans won't find much new.

## Related Conf42 talks

- Noa Goldman on [a hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.
- Tomas Fernandez on [MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production).
- Wojtek Kuberski on [detecting silent failures in ML models](https://www.conf42.com/Machine_Learning_2022_Wojtek_Kuberski_detect_silent_failures_ml_models).

[Watch Deepak Karunanidhi's talk](https://www.conf42.com/Cloud_Native_2024_Deepak_Karunanidhi_development_productionize_cloud)

[Watch the talk on YouTube](https://youtu.be/YE1YzpKZXE8).

## Watch the talk

[Develop and Productionize the AI and ML algorithm in Cloud Environment](https://www.conf42.com/Cloud_Native_2024_Deepak_Karunanidhi_development_productionize_cloud) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
