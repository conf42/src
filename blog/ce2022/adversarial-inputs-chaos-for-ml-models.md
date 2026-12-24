# ML models have no steady state, so chaos testing has to change

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/adversarial-inputs-chaos-for-ml-models

In short: Soumen Chatterjee and Nathalie Rauschmayr (AWS) at Conf42 Chaos Engineering 2022 on adversarial inputs and catching them in deep layers with SageMaker

A speed limit sign that reads 80 to you and stop to the model is a chaos experiment you didn't schedule. At Conf42 Chaos Engineering 2022, Soumen Chatterjee, a partner solutions architect at AWS, and Nathalie Rauschmayr, Senior Applied Scientist at AWS, ask what chaos engineering means for machine learning, then show a working way to spot adversarial inputs in production: compare a deep layer's activations at inference with those from training, using Amazon SageMaker Debugger and Model Monitor.

The first half reframes chaos engineering for ML; the second half, Nathalie Rauschmayr's, is the technical meat.

## Why doesn't classic chaos engineering fit ML?

Soumen Chatterjee starts from Werner Vogels' line that everything fails all the time, then explains why ML fails differently. Traditional software is deterministic and tested with unit, regression and integration tests. ML systems are stochastic and probabilistic, shaped at every stage by the data that flows through them, and the model is only one part of the system next to data preparation, training, tuning, deployment and monitoring.

That breaks two steps of the usual chaos loop. Soumen Chatterjee said at Conf42 Chaos Engineering 2022 that "there is no as such steady state, because models are not steady": a model at 98% accuracy today may not stay there. And verification isn't a pass or fail; you inspect metrics and plots summarising performance, closer to error analysis than to a test report.

He sorts ML use cases into four categories (when you can't code it, can't scale it, need to personalise, or can't track it) and shows how each is exposed: manipulated images in manufacturing quality checks, spam that slips past a filter, misread signs in automated driving. The attacks come in three predominant kinds: evasion, poisoning and model extraction.

## How small can an attack be?

Nathalie Rauschmayr's examples make the threat concrete. A starfish image from the Caltech 101 data set is classified correctly; after a projected gradient descent (PGD) attack the image looks the same to a human, and the prediction is wrong. The epsilon parameter sets how much noise is added, and she explains that "The higher the amount of noise, the more likely the attack is going to be successful." Only when epsilon is raised further do visible artifacts appear. The German traffic sign data set gives the scary version: the 80 km/h sign classified as a stop sign after a near-invisible change.

## Where do adversarial samples give themselves away?

Not in the input. A t-SNE embedding of clean and attacked test images shows the two distributions overlapping completely, so anything that inspects the raw images won't separate them.

Inside the network it's different. Repeating the analysis on activations from a ResNet-18, layers 0 and 4 show no difference, layers 8 and 12 begin to cluster apart, layer 14 more so, and layer 15, the penultimate layer before classification, separates them clearly. It makes sense: an attack has to change the representation that reaches the classifier, while early layers only learn basic features. The detector is a two-sample test with maximum mean discrepancy (MMD), a kernel-based measure of similarity between distributions, comparing deep-layer activations captured during validation with those captured at inference.

## The SageMaker pipeline

The production version uses two SageMaker features. Debugger, with its open-source, framework-agnostic smdebug API, records tensors: a hook configuration takes a regular expression of the layers to capture and an S3 output path, both during training and on the deployed endpoint. Model Monitor normally compares captured requests with a baseline computed from training data, flagging, say, a column that was always 0 to 10 in training and suddenly arrives between -100 and 100.

Here a custom Model Monitor job runs the MMD test every hour, writes violations and the most likely adversarial images to S3, and publishes metrics to CloudWatch. In the demo, the first hour is clean; then adversarial samples hit the endpoint and the detection rate sits at roughly 100% from 5 to 6 a.m., falls off, and by 7 a.m. the attacker is gone. The same smdebug trial object lets you pull the recorded tensors for further t-SNE analysis.

## Who should watch

ML engineers and MLOps teams responsible for models in production, and SREs who've inherited one. The first half is conceptual; stay for the second, which is a reusable detection pattern with specific layers, tests and AWS services. It closes on chaos engineering as a continuum: build ML systems that withstand turbulent conditions and adversarial inputs every time they run.

## Related Conf42 talks

- Anmol Agarwal's [beginner's guide to adversarial machine learning](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial) at Conf42 Machine Learning 2024.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops), from the same event.
- Indika Wimalasuriya on [smart chaos with generative AI](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI) at Conf42 Chaos Engineering 2024.

[Watch Soumen Chatterjee and Nathalie Rauschmayr's talk](https://www.conf42.com/Chaos_Engineering_2022_Soumen_Chatterjee_Nathalie_Rauschmayr_at_the_age_of_ai_and_ml)

[Watch the talk on YouTube](https://youtu.be/NmpjMg62wuw).

## Watch the talk

[Chaos Engineering: At the age of AI and ML](https://www.conf42.com/Chaos_Engineering_2022_Soumen_Chatterjee_Nathalie_Rauschmayr_at_the_age_of_ai_and_ml) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
