# Kubeflow as the middle road between managed ML and DIY

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/kubeflow-end-to-end-ml-platform

In short: Mofizur Rahman (IBM) at Conf42 Machine Learning 2021 on Kubeflow as a portable, open source end-to-end ML platform on Kubernetes

If your models behave differently on a laptop, a GPU training box and the production cloud, every difference is a future outage. At Conf42 Machine Learning 2021, Mofizur Rahman, Developer Advocate at IBM and a contributor to Kubeflow's manifests and deployment work, argues for Kubeflow as the end-to-end ML platform that keeps those environments the same, without the lock-in of a managed service or the upkeep of building your own.

Rahman comes from containers and infrastructure, not data science, and the talk reads that way: platform trade-offs first, then components, installation and a short demo on IBM Cloud.

## Why is ML a platform problem now?

He starts from the familiar diagram where the ML code is a small box surrounded by data verification, serving and monitoring. Ten years ago, he says, IBM spent hundreds of millions of dollars a year on ML research without much direct business impact. Now ML is core to the business, so it needs the same discipline as software: version control, continuous testing, delivery and rollback. That is MLOps, which he defines with the CD Foundation's MLOps special interest group as applying DevOps principles to ML applications.

"We can't just build the model on our local laptop and just deploy it into production just by copying some files over," Mofizur Rahman said at Conf42 Machine Learning 2021. An end-to-end platform should cover ingestion, cleaning, transformation and validation, training (distributed if needed), serving, monitoring and logging, and give you a loop to improve each step.

## Buy, build, or something in between?

Managed platforms such as Google Cloud AI Platform, IBM Cloud Pak for Data with Watson Studio, Amazon SageMaker and Azure Machine Learning are fully managed, integrate with the rest of the cloud, scale with it and come with enterprise support. The costs: price, vendor lock-in (you end up doing one cloud's version of ML, not ML), no faithful local replica of the environment, closed source components and models and code that may not move.

DIY is what Uber did with Michelangelo, and Netflix, Airbnb and Lyft built their own too. You get full control and no lock-in, and you pay in engineering hours forever. Eventually you are maintaining an ML platform instead of your business.

His wish list sits between the two: scalable infrastructure, the tools data scientists already use, open source, industry backing, an option to pay for enterprise support, and portable models and code.

## How does Kubeflow fit the list?

Kubeflow is an open source, curated set of ML tools and frameworks for Kubernetes, and Kubernetes does a lot of the work. Pods and nodes scale. Kubernetes skills are easy to hire for, which he frames as scaling the team as well as the cluster. The platform is composable, so you pick the pieces you need, and multi-tenant, so one installation gives each team member their own namespace. The portability argument is the central one: run Kubeflow locally, on a GPU training cluster and in the cloud, and the gap between experiment, training and production shrinks.

The components he lists: a central dashboard; notebook servers for Jupyter, VS Code through code-server and RStudio; TensorFlow, PyTorch, XGBoost and MXNet; pipelines on Argo or Tekton; serving with KFServing or Seldon; ML Metadata; Feast as a feature store; Istio for networking, with Prometheus and Grafana for monitoring.

Installation goes through the manifests repository with kustomize and kubectl, on any Kubernetes including minikube, or through the Kubeflow Operator for Kubernetes and OpenShift. The manifests were restructured around the 1.3 release, out about a week before the talk, to make maintenance, modularity and first-time installs smoother.

## What is still painful?

He is candid. Kubeflow has many moving parts, each with its own release cycle and upgrade path, so maintaining a distribution for your company is a big job. Distributions on IBM, AWS, GCP and Azure differ slightly, so moving from minikube to a cloud is close to, but not exactly, one to one. End users mostly do not feel this; maintainers do.

## The demo

On IBM Cloud with App ID for authentication (Dex is the default), Rahman logs in as two users to show separate namespaces and notebooks on one cluster, runs a coin-flip pipeline written in the Python DSL on KFP Tekton, and points at Katib for hyperparameter tuning and KFServing for serving.

## Who should watch

Platform teams weighing a managed ML service against Kubernetes, and data teams that already run Kubernetes. If you want a deep look at Kubeflow pipelines, this is the overview, not the tutorial.

## Related Conf42 talks

- [Antje Barth on automating ML workflows with SageMaker Pipelines](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines), the managed alternative, also at Conf42 Machine Learning 2021.
- [Suraj Muraleedharan on building ML environments for regulated customers](https://www.conf42.com/Machine_Learning_2021_Suraj_Muraleedharan_ML_environment_regulatory_customers), platform guardrails on AWS.
- [Tim Spann on going from stream to lake](https://www.conf42.com/Machine_Learning_2021_Tim_Spann_From_Stream_to_Lake), the ingestion end of the platform.

[Watch Mofizur Rahman's talk](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes)

[Watch the talk on YouTube](https://youtu.be/OpH5wM4WGTY).

## Watch the talk

[E2E ML Platform on Kubernetes with just a few clicks](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
