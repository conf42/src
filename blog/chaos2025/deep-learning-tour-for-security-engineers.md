# A deep learning field guide with a cybersecurity lens

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/deep-learning-tour-for-security-engineers

In short: Chirag Gajiwala of Nutanix at Conf42 Chaos Engineering 2025 tours reinforcement learning, transformers, TimeGPT, VAEs and graph neural networks for threat detection.

Security teams keep hearing that AI will find the attacker before the SIEM does. At Conf42 Chaos Engineering 2025, Chirag Gajiwala, member of technical staff at Nutanix with more than eight years in data engineering, machine learning and cybersecurity, gave a guided tour of the deep learning families behind that promise and where each one fits in security work.

Know what you're getting: despite the chaos engineering framing in the title, the recording is a survey of model architectures, not a talk about failure injection. It works best as a primer for an engineer who wants to understand the vocabulary before evaluating AI-powered security tools.

## Reward, attention, convolution

Gajiwala starts with **reinforcement learning**: reward-based learning where a system improves by trial and error, unlike supervised or unsupervised models. Then the **transformer**, explained through its encoder-decoder structure and multi-head attention using translation as the example. His point on why transformers won is practical: they work in parallel, so they use GPUs efficiently and scale faster than CNNs or RNNs.

**Convolutional neural networks** get a walk through their building blocks (convolution, pooling to reduce dimensionality, fully connected layers, activation functions) with image tasks and obstacle detection for self-driving as the use cases. **Recurrent networks**, he notes, show up more in anomaly and pattern detection, which is where security comes in.

## Time series in a few lines

The most hands-on moment is TimeGPT from Nixtla, a pretrained transformer for time series forecasting. He shows how little code it takes: create the client with an API key, load a data frame from a URL or CSV, call forecast. For anyone who has hand-tuned a forecasting model for capacity planning or log volumes, that brevity is the pitch.

## Anomaly detection is where security fits

Generative models get a security angle. Variational autoencoders are, in his framing, especially useful for anomaly detection in cybersecurity, and he pairs them with RNNs for spotting unusual patterns. The advice is grounded: start with the tools you already run, a SIEM and the rest, and layer these models on top.

The same goes for AI-based threat detection in general. Attackers are starting to use AI to plan attacks such as DDoS, so detection needs to keep up, and AI can improve accuracy and cut false positives. But you have to train the model on your security data and compare its results against existing tools, he names Splunk and Exabeam, before trusting it. **Graph neural networks**, which model relationships between entities, are the family he expects to matter most for security monitoring over the next five to ten years.

## Work with compliance before you deploy

He returns twice to ethics and governance, which is the part security teams will appreciate. Before putting a model near production, work with your compliance team, make sure it isn't taking customer data or changing anything in your environment, and check it against your data governance framework. Multimodal AI and edge AI, running on local devices for speed and privacy, round out his look ahead, along with applications in drug discovery and personalised medicine.

## Who should watch

Security engineers and SREs who want a one-session overview of deep learning architectures before they evaluate AI-driven detection, and data engineers moving into security analytics. If you're after chaos experiments with AI in the loop, or already work with these models daily, this one is a refresher.

## Related Conf42 talks

- [Leveraging Reinforcement Learning for Adaptive, AI-Driven Security Assessments in DevSecOps](https://www.conf42.com/DevSecOps_2024_Vijay_Kumar_Valaboju_reinforcement_learning_assessments) by Vijay Kumar Valaboju at Conf42 DevSecOps 2024.
- [Securing the Cloud: Multi-Layered Protection and Advanced Threat Detection for Modern Enterprises](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered) by Venukumar Chirlawar at Conf42 Kube Native 2024.
- [Convolutional Neural Networks in Action](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks) by Milecia McGregor at Conf42 Machine Learning 2021.

[Watch Chirag Gajiwala's talk](https://www.conf42.com/Chaos_Engineering_2025_Chirag_Gajiwala_resilience_models_security)

[Watch the talk on YouTube](https://youtu.be/jnGKSVE97nU).

## Watch the talk

[Chaos Engineering Meets AI: Exploring Resilience, Generative Models, and Security in a Rapidly Evolving Landscape](https://www.conf42.com/Chaos_Engineering_2025_Chirag_Gajiwala_resilience_models_security) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
