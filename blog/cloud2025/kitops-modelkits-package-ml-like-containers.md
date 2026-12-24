# KitOps packages models, data and code as one OCI artifact

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/kitops-modelkits-package-ml-like-containers

In short: Shivay Lamba of Couchbase at Conf42 Cloud Native 2025 demos KitOps ModelKits: models, datasets and code in one OCI artifact for existing registries.

A machine learning project is not one artifact. The weights sit in one place, the dataset in a data lake, the code in Git and the hyperparameters somewhere else. At Conf42 Cloud Native 2025, Shivay Lamba, Senior Developer Experience Engineer at Couchbase and a community member of the open source KitOps project, showed how KitOps bundles all of it into a single OCI-compliant artifact called a ModelKit, so the registries and CI/CD tools you already use for containers can carry models too.

Note the scope: this is a talk about one open source project, with a live CLI demo. At the time of the talk, Shivay said KitOps was being donated to the CNCF and applying for sandbox status.

## The packaging gap

Shivay's starting point is that there is no standard for packaging and versioning everything you need to reproduce an AI/ML project. The result is that teams build a separate MLOps pipeline beside their DevOps pipeline, with manual handoffs between data scientists and the people who deploy, and duplicated effort on both sides. He cites a figure that almost 80% of models written by researchers never reach production, largely because of that deployment friction.

His historical framing: we went from machine-centric to VM-centric to container-centric, and the next step is model-centric, where the model and all its dependencies are the unit you ship.

## Kitfile, ModelKit, kit CLI

The pieces map neatly onto Docker concepts:

- **Kitfile.** A YAML manifest, the Dockerfile equivalent, listing the package details, model, code, datasets, docs and where each lives.
- **ModelKit.** The packed artifact, OCI-compliant, so it can be pushed to Docker Hub, a cloud registry on AWS, Azure or Google, or a specialised registry.
- **kit CLI.** `kit pack`, `kit push`, `kit pull`, `kit unpack`, `kit list`, with signing support so consumers can verify what they pull.

## The demo

In the terminal, Shivay logs in to Jozu Hub, a registry built for ModelKits, and runs `kit unpack` on a public YOLOv10 ModelKit. It unpacks layer by layer, like a container image, into a Kitfile, a README and the model in safetensors format. He then repacks it under his own name with `kit pack -t`, creates a repository and runs `kit push`.

The detail that will matter to teams is selective unpacking: a filter flag lets a data scientist pull only the dataset, or only the model, instead of downloading every layer every time.

## Into CI/CD and Kubernetes

Because ModelKits are OCI artifacts, they slot into GitHub Actions, Jenkins or a Dagger pipeline that rebuilds and pushes on every Kitfile change. Tags give you versioned experiments you can compare. For inference, a ModelKit can run as a container, or in Kubernetes via an init container or a containerised kit CLI. He closes on the community effort, discussed in the CNCF Slack, to make AI models first-class citizens in the OCI spec.

## Who should watch

Platform and MLOps engineers tired of maintaining a parallel toolchain for models, and DevOps teams being handed notebooks to deploy. If your organisation already standardises on OCI registries, this is a short path to reusing them for ML.

## Related Conf42 talks

- [Tomas Fernandez on MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) at Conf42 Machine Learning 2024.
- [Noa Goldman's hitchhiker's guide to the MLOps experience](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.
- [Dmitriy Volkov on Python packaging for busy people](https://www.conf42.com/Python_2025_Dmitriy_Volkov_packaging_busy_people) at Conf42 Python 2025.

[Watch Shivay Lamba's talk](https://www.conf42.com/Cloud_Native_2025_Shivay_Lamba_container_ecosystem_automation), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/dH4TDUYQGGA).

## Watch the talk

[Bringing Container-Native Simplicity to AI/ML](https://www.conf42.com/Cloud_Native_2025_Shivay_Lamba_container_ecosystem_automation) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
