# Your MLOps stack should be designed around the ML engineer's morning

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/mlops-tools-should-feel-like-home

In short: Noa Goldman (Dagshub) at Conf42 Machine Learning 2023 on designing MLOps around ML engineers' flows, from versioned data to simple deploys

Most MLOps tooling debates are about which tool. Noa Goldman, Lead Product Manager at Dagshub and a former software developer of about eight years, spent her Conf42 Machine Learning 2023 talk on a different question: what should the experience of building a model feel like for the ML engineer doing it? Her answer is a product manager's answer: stop choosing features, start mapping flows.

It is a UX talk about MLOps, not a tool tour. She says up front that by approaches she does not mean specific tools or technical integrations.

## Why is MLOps so hard to assemble?

Goldman draws the lifecycle as three blocks: data (ingest, curate, annotate), experiments (code, train and tune, track and evaluate) and models (containerize, deploy, monitor, collect production data). Every step has a pile of open source and paid options, and stitching them together is, in her words, almost impossible to get right on the first go. On top sit the human problems: data quality, model selection, explaining results to people who are not ML engineers, and a field where team standards and best practices still have not settled the way they have in software development.

## Treat your data like you treat your code

Her strongest idea comes straight from her software background. ML engineers should be data centric, which means constantly collecting new data from many sources, and that only stays manageable with data versioning: clear diffs between dataset versions, reproducible datasets, and the collaboration tools developers take for granted, such as pull requests, comments and issues on data.

Versioning alone is not enough. Engineers also need to find the data points that matter, so she argues for visualisation that shows the data next to its enrichment (metadata, annotations, predictions), fast filtering and sorting, and then an obvious next step: send the subset to annotation, or download it to retrain.

## Experiments are a communication problem

Experiment tracking is the most mature part of the stack, she says, so the gap is not the hyperparameter table. It is the meeting afterwards. An engineer who believes a model is the right one still has to convince a manager, so tracking tools should produce visual outputs that non-ML stakeholders can read, ideally exportable, without the engineer walking someone through three tools.

## Deploying without filing a ticket

For models she borrows from production software practice: a model registry as the one place where every version lives with its details, plus a deployment path ML engineers can use themselves. If a model misbehaves in production, rolling back should be fast and should not require a DevOps engineer. Even where the full process can't be self-service, engineers should be able to do most of it and understand the rest.

## Simplicity is a feature

The closing section is the one worth stealing for any internal platform team. Goldman thinks many tools are missing simplification: so many capabilities that the core workflow gets buried. "Make sure you don't add extra abilities and features just because you think someone thinks it's cool," Noa Goldman said at Conf42 Machine Learning 2023. Her other rule: integrate tools ML engineers already love. If the team lives in pandas, pick tools that behave like pandas, so the new thing feels like home rather than homework.

The method behind all of it: think about what an ML engineer is trying to do when they wake up with a task, map that step by step, and build or buy for the flow instead of the feature list.

## Who should watch

Platform and MLOps teams building internal tooling, and anyone choosing an ML platform for a team. Expect principles and a product mindset rather than demos or code. Hardcore infrastructure engineers looking for architecture details can skip it.

## Related Conf42 talks

- Alejandro Cantos gives an [introduction to MLOps at the edge](https://www.conf42.com/Machine_Learning_2023_Alejandro_Cantos_introduction_mlops_edge) at the same event.
- Tomas Fernandez on [taking Jupyter work to production with MLOps](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production).
- Wojtek Kuberski on [detecting silent failures in ML models](https://www.conf42.com/Machine_Learning_2022_Wojtek_Kuberski_detect_silent_failures_ml_models).

[Watch Noa Goldman's talk](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience)

[Watch the talk on YouTube](https://youtu.be/BAfR1Mx5DPs).

## Watch the talk

[A Hitchhiker's Guide to the MLOps Experience](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
