# Why your ML platform should probably be the Kubernetes you already run

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/kubernetes-machine-learning-kubeflow-salesforce

In short: Prashanth Josyula of Salesforce at Conf42 Cloud Native 2025 on running the ML lifecycle on Kubernetes with Kubeflow training, pipelines and KServe.

If your company already runs its microservices on Kubernetes, the cluster for your machine learning workloads may already exist. That is the core argument Prashanth Lakshmi Narayana Chaitanya Josyula, Principal Member of Technical Staff at Salesforce, made at Conf42 Cloud Native 2025: Kubernetes gives ML teams elastic GPUs, per-team quotas and portable YAML, and Kubeflow turns that into a full training-to-serving platform.

Prashanth says up front that the session is mostly concepts. It is a structured tour, starting from Kubernetes basics, which makes it a good first talk for data scientists who are about to be handed a cluster, and a decent refresher for platform engineers about to hand one over.

## The ML lifecycle has a load problem

He frames the ML lifecycle as data preparation, training, validation, deployment and monitoring, then repeat. Each stage stresses infrastructure differently. Data volume grows without warning, so you either over-provision storage and compute up front or get caught short. Deep learning needs GPUs, and buying enough for peak demand means paying for idle cards most of the time. Inference endpoints have their own peaks. Prashanth is careful here: Kubernetes does not make these problems disappear, but it gives you the levers to make the right decisions about them.

## Four levers: scale, quotas, portability, automation

The concrete Kubernetes features he leans on:

- **Scalability.** Horizontal and vertical autoscaling, plus KEDA for scaling on external events such as queue depth. On managed clusters you can keep GPU node pools available and pay only when jobs use them.
- **Resource management.** Namespaces with resource quotas let, say, finance and sales submit ML jobs to their own slice of the cluster without eating each other's CPUs. Taints, tolerations and node selectors keep GPU nodes for the jobs that need them.
- **Portability.** Everything is YAML and custom resources, so the same definitions run on-premises, in any cloud or in hybrid setups.
- **State.** Persistent volumes, claims and storage classes let long training runs checkpoint intermediate models and parameters.

His GPU advice is worth underlining: do not put every workload on GPUs. Use tolerations and node selectors so that only the jobs that need them, such as large deep learning models, land there.

## Kubeflow as the platform layer

Rather than building your own framework on top of Kubernetes, Prashanth points to Kubeflow, which he describes as a platform combining several tools. Three components get attention: the training operator, which lets you declare a framework training job, such as a TensorFlow job, as YAML and submit it with kubectl; Kubeflow Pipelines, a Python library for defining the whole ML workflow end to end; and KServe for model serving, where an InferenceService resource exposes a REST endpoint, with ModelMesh underneath for high-performance, scalable serving with intelligent routing. He also touches on Katib for AutoML.

The walk-through of a job's lifecycle is simple and useful: define a TensorFlow job, submit it, watch it in the Kubeflow UI, then deploy the trained model with KServe.

## Who should watch

Data scientists and ML engineers moving onto shared Kubernetes clusters, and platform teams deciding whether to support ML workloads alongside services. Experienced Kubeflow operators will find it introductory; Prashanth himself says a hands-on workshop would be the follow-up.

## Related Conf42 talks

- [Kosseila Haddalene (Cloudthrill) on running vLLM inference on Kubernetes across clouds](https://www.conf42.com/MLOps_2026_Kosseila_Haddalene_vllm_kubernetes_gpu) at Conf42 MLOps 2026.
- [Piotr Zaniewski (vCluster) on multi-tenant GPU sharing with vCluster](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) at Conf42 Kube Native 2025.
- [Rob Richardson on horizontal autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.

[Watch Prashanth Josyula's talk](https://www.conf42.com/Cloud_Native_2025_Prashanth_Lakshmi_Narayana_Chaitanya_Josyula_machine_orchestration_operations), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/x6Gpoxbp0WA).

## Watch the talk

[Machine Learning Meets Kubernetes: Orchestrating AI at Scale: Orchestrating AI at Scale](https://www.conf42.com/Cloud_Native_2025_Prashanth_Lakshmi_Narayana_Chaitanya_Josyula_machine_orchestration_operations) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
