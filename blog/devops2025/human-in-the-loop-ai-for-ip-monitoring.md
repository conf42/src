# Human-in-the-loop AI that learns when to stop asking humans

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/human-in-the-loop-ai-for-ip-monitoring

In short: Hemang Shah of Amazon at Conf42 DevOps 2025 on IP and logo monitoring that pairs ML models with expert reviewers, then routes only the hard cases to people.

A model trained on the whole internet knows the Nike swoosh, but it has never seen the logo your startup designed last Tuesday. That gap is the starting point of Hemang Shah's talk at Conf42 DevOps 2025. Hemang, a Software Developer at Amazon who works on ML models that detect logos, copyrights and trademarks at around 20,000 transactions per second, argued for human-assisted AI in intellectual property monitoring, and for a design where the humans gradually make themselves less necessary.

## The problem got bigger with generative AI

Hemang frames the stakes with an estimate of a trillion dollars a year lost globally to counterfeits and copyright infringement, a number he says has been rising sharply. One driver is generative AI itself: bad actors can now produce infringing content quickly and spread it across the web. Companies need systems that watch actively for misuse of their IP and act on it.

## The model toolbox

He walks through the families of models that do the detection:

- **Embedding search** with models like CLIP: turn images and text into vectors and run similarity searches, which beats keyword search because it is semantic rather than string matching.
- **NLP models** like BERT and RoBERTa for text, for example telling whether "apple" in a sentence means the fruit or the company.
- **Vision models** such as the YOLO family (v5, v7) and vision transformers for spotting unauthorised logos and trademarks in images.
- **Large language models**, which bring enough context to check a paper for plagiarism or judge whether an image misuses a brand.

Then the limits. Models are good at known patterns and statistical anomalies and bad at the unknown, which is the new-logo problem. LLMs also hallucinate and can give different answers to the same request. Humans bring context and judgement the models lack.

## Active learning: every review is training data

The basic loop is simple. Let the model make inferences, but do not take automated action on them alone. A domain expert reviews the output, actions are taken on the human decision, and the reviewed data becomes a golden set for fine-tuning the next model version.

Hemang splits the payoff into two kinds. Precision improves when the model stops making the false positives reviewers corrected in areas it was already decent at. Recall improves when it learns patterns it could not see before: brand X detected, brand Y missed, reviewers annotate brand Y, the next version catches both. In his experience a human-plus-AI setup tends to reach around 20% higher precision and about 25% better recall than the model alone over time, and keeps improving with each iteration.

## Scaling both halves of the system

The AI half scales the usual cloud way: containerised ML workloads on autoscaling compute on AWS, Azure or Google Cloud, with review data stored in cloud NoSQL databases that feed straight into training pipelines.

The human half is the clever part. As versions improve, the model becomes reliable in some categories before others; his example is a logo model that is great on shoes and shaky on bags. So you let it act automatically on shoes and park bag decisions for review, then prioritise the review queue by what matters most to the business. Humans see fewer, harder cases, and those cases are exactly the training data the model needs. Hemang reports that offloading about 40% of the human workload this way still keeps around 95% precision in most cases.

## A rollout plan in a few steps

His mental model for building one: assess the current IP evaluation pipeline, find which parts can be trusted to decide alone and which have high false positive rates, design where and how humans review (a UI, plus an output format the training pipeline can consume directly), train the reviewers, train the models, and keep monitoring so human touchpoints can be removed wherever accuracy is good enough.

## Who should watch

Anyone running ML classification where mistakes are expensive: trust and safety, brand protection, fraud, content moderation. The pattern of routing by per-category confidence applies well beyond logos. It is an architecture talk without code.

## Related Conf42 talks

- [Mohsin Khan on product defect detection with computer vision](https://www.conf42.com/Machine_Learning_2022_Mohsin_Khan_product_defect_detection_computer_vision) at Conf42 Machine Learning 2022.
- [Argo Saakyan on cascade models for accuracy and performance in computer vision](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance).

[Watch Hemang Shah's talk](https://www.conf42.com/DevOps_2025_Hemang_Shah_ai_monitoring_devops)

[Watch the talk on YouTube](https://youtu.be/MWa-cUytkgQ).

## Watch the talk

[Optimizing Real-Time IP Monitoring with Human-Assisted AI: Transforming DevOps for Precision and Scalability](https://www.conf42.com/DevOps_2025_Hemang_Shah_ai_monitoring_devops) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
