# Stop shipping models, start shipping pipelines with SageMaker

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/sagemaker-pipelines-bert-review-classifier

In short: Antje Barth (Amazon Web Services) at Conf42 Machine Learning 2021 on replacing hand-built models with SageMaker Pipelines and approval gates

The unit of work in machine learning should be the pipeline, not the model. At Conf42 Machine Learning 2021, Antje Barth, Senior Developer Advocate for AI and ML at Amazon Web Services and co-author of the O'Reilly book Data Science on AWS, makes that case and then builds it live: a BERT review classifier trained, evaluated, gated, registered and pushed through staging to production with Amazon SageMaker Pipelines and SageMaker Projects.

It is a vendor talk on AWS tooling, and a well-paced one. The first ten minutes are tool-agnostic MLOps thinking that applies whatever you run.

## Why do models take months to reach production?

Barth starts with the people, not the tooling. "So while most of the time we tend to focus on the technology, people and process are equally, if not more important," Antje Barth said at Conf42 Machine Learning 2021.

Her picture of the status quo is a relay race with too many baton passes: a data engineer hands a raw dataset to a data scientist, who iterates on features and experiments until a model scores well, then throws it over to an ML or DevOps engineer for deployment. To that engineer the model is opaque, so questions bounce back. A software engineer then changes the application that calls the model, and someone else has to operate and monitor it. Each handoff costs time, and teams that rarely talk produce rework.

She also flags the parts of the ML lifecycle that do not look like software delivery: longer experimentation cycles, data processing code alongside training code, and the fact that the model is usually a small part of the system that consumes it. Enterprise process belongs in the pipeline too, so a new model might automatically open a change ticket or wait at a manual approval step.

## Phase one: orchestrate the steps you already do

The first demo turns the manual workflow into a DAG. The use case: classify product review text into a one-to-five star rating by fine-tuning a pretrained BERT model from Hugging Face on a subset of a public reviews dataset, three product categories only so training stays short.

The steps, each a SageMaker job wrapped as a pipeline step:

- **Feature engineering** as a SageMaker Processing job using a prebuilt scikit-learn container. It turns raw text into BERT embeddings and splits the data 90% training, 5% validation, 5% test. Instance count is a parameter, so scaling the job out is a matter of setting one to five or ten.
- **Training** with the built-in TensorFlow estimator, one epoch for the demo, with regex patterns that pull validation loss and accuracy out of the logs. Step caching skips steps whose inputs have not changed when the pipeline reruns.
- **Evaluation** as another processing job that writes an evaluation JSON report.
- **A condition step** that checks validation accuracy against a threshold. Pass, and the model is registered in the model registry and a deployable model object is created. Fail, and the pipeline ends, or messages the data scientist if you wire it up.

The threshold is honest demo material: "In this case, I'm using 20% as my minimum accuracy to check against," Barth said, with the caveat that real use cases should set the bar much higher. Registered models land as pending manual approval, so a human looks at the metrics before anything ships. SageMaker also tracks lineage: every artifact each step consumed and produced, from the raw data and Docker image to the features and model artifact.

## Phase two: let commits and drift trigger the pipeline

The second phase adds automated quality gates on model performance and bias, deployment strategies such as A/B tests or bandits, integration tests with pass/fail gates, and model monitoring whose drift alerts can kick off a retraining pipeline. Code changes become the other trigger.

The second demo shows that with SageMaker Projects. A built-in template creates two AWS CodeCommit repositories, one for model build and training and one for deployment, plus the CodePipeline and CodeBuild wiring. Barth copies the same pipeline code from the first demo into the build repo, pushes, and the training pipeline runs on its own. The deploy pipeline sits in a failed state until a model is approved, which is the correct behaviour.

Deployment is two-stage. Approving the model package through the API sends it to a staging endpoint, where a TensorFlow predictor returns five stars for the sample review "this is great". A second approval, the kind an integration or DevOps team would own after running its tests, promotes it to production.

## Who should watch

Teams on AWS who still train in notebooks and deploy by hand get the most out of it, as do platform engineers designing the approval flow between data science and operations. If you are not on AWS, the first section and the staging-then-production gate design still transfer.

## Related Conf42 talks

- [Joshua Arvin Lat on pragmatic ML engineering with Amazon SageMaker](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake), also at Conf42 Machine Learning 2021.
- [Mofizur Rahman on an end-to-end ML platform on Kubernetes](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes), the open-source route to the same goal.
- [Karl Weinmeister on ten things that go wrong with ML projects](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects), which ends on the same MLOps problems from the Google Cloud side.

[Watch Antje Barth's talk](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines)

[Watch the talk on YouTube](https://youtu.be/dTP4J0GcXxg).

## Watch the talk

[From idea to production: Automate your machine learning workflows with pipelines](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
