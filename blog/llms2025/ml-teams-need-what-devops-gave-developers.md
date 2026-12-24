# Data scientists have the same problem ops had before DevOps

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/ml-teams-need-what-devops-gave-developers

In short: Graziano Casto of Mia-Platform at Conf42 LLMs 2025 maps ML pain to cloud native fixes: data catalogs, Kubeflow, AI gateways, drift monitoring.

Graziano Casto, DevRel Engineer at Mia-Platform, opened his Conf42 Large Language Models 2025 talk with a confession: he is not an ML person. His friend Leonardo, a data scientist, is. Over a drink, Leonardo complained that putting a model into production takes longer than building it, and Casto recognised the shape of the problem immediately. It is the wall between developers and operations that DevOps was invented to knock down, rebuilt between data scientists and the people who run their models.

The talk follows that idea through Leonardo's workflow (data preparation, training and tuning, deployment and monitoring, repeat) and, for each pain point, borrows a fix that already exists in the cloud native world.

## Bad data governance is a culture bug, not a tooling bug

Leonardo's first complaint was data: no lineage, no clear owners, no idea how sensitive a dataset is. Casto's diagnosis is that this is a missing data culture first. Tools help a culture grow, though, and the one he recommends is a data catalog: a hierarchical archive of metadata that holds both the technical side (types, storage location, lineage between datasets) and the business side (ownership, compliance level). The model is only as good as the data it was trained on, so making that data findable and traceable comes before anything clever.

## "Works on my notebook" is the new "works on my machine"

The biggest gap was between Leonardo's local Jupyter notebook, where everything runs, and the production environment the delivery team inherits. Casto's answer is Kubeflow, the collection of open source projects for running the ML lifecycle on Kubernetes. Kubeflow Notebooks run web-based development environments as containers inside the cluster, so admins can hand data scientists standard images with the right packages, and experimentation happens in the same place production does. The Kubeflow Training Operator handles distributed training and fine-tuning, letting a job scale from one machine to a cluster through Kubernetes APIs.

Anyone who lived through the move from hand-built servers to containers will find the argument familiar, which is the point.

## Put an AI gateway between your app and someone else's model

Not every team trains models. Many just call GPT, Mistral or Llama from an existing product, and then the app ends up owning authentication, authorisation, prompt management, caching and spend checks. Casto's fix mirrors the API gateway: an AI gateway as middleware between application and model. It centralises those concerns, decouples the app from a specific provider and makes switching models (or using several) a configuration change rather than a refactor.

## Monitor the inputs and outputs, not just CPU

For monitoring, CPU and RAM tell you the system is alive, not that the model is right. Casto argues for watching the inputs the model receives and the outputs it produces, to catch three kinds of drift: data drift (input statistics change), prediction drift (outputs change even when inputs don't) and concept drift (the relationship between inputs and target changes). His stack for this is the boring, proven one: Prometheus for metrics and alerts, Grafana for dashboards.

## Tools alone just add complexity

The wrap-up is the platform engineering pitch: an internal developer platform that exposes all of this through a self-service catalog, so Leonardo can pick a notebook environment or a training cluster without filing a ticket. He ends with conversational developer experience: RAG over the platform's own assets, so you can ask the platform questions in natural language. That part is presented as an early-stage idea with a repo to try, not a finished product.

## Who should watch

Platform and DevOps engineers who have been asked to support the data science team and want a map of where their existing skills apply. It is an overview talk, not a Kubeflow tutorial, and it is honest about that.

## Related Conf42 talks

- [MLOps: From Jupyter to Production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) by Tomas Fernandez at Conf42 Machine Learning 2024.
- [AI-Augmented Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Ajay_Chankramath_aiaugmented_platform_engineering) by Ajay Chankramath at Conf42 Platform Engineering 2024.
- [Running vLLM Inference on Kubernetes Across Clouds](https://www.conf42.com/MLOps_2026_Kosseila_Haddalene_vllm_kubernetes_gpu) by Kosseila Haddalene at Conf42 MLOps 2026.

[Watch Graziano Casto's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Graziano_Casto_workloads_cloud_environments) or the [YouTube recording](https://youtu.be/K6NFlEEQ2i8).

## Watch the talk

[Challenges and takeaways of managing AI workloads on cloud environments](https://www.conf42.com/Large_Language_Models_LLMs_2025_Graziano_Casto_workloads_cloud_environments) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
