# A baby-on-board sticker turns a fish into a dog, 90% of the time

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/fish-becomes-dog-adversarial-ml

In short: Anmol Agarwal (Nokia) at Conf42 Machine Learning 2024 on the five attacks every ML team should know, and three open-source tools that fight back

Paste a small "baby on board" square into the corner of half the fish photos in your training set, and your image classifier will start calling fish dogs. At Conf42 Machine Learning 2024, Anmol Agarwal, Senior Security Researcher at Nokia, walked through exactly that backdoor attack with the open-source Adversarial Robustness Toolbox, and it worked 90% of the time. The point: machine learning is software, it has an attack surface, and both training and inference are on it.

The talk is billed as a beginner's guide, and it is one: a tour of the main attack families with real incidents attached, then mitigations, then three open-source tools. If adversarial ML is a phrase you nod along to without being able to name the attacks, this is your 30 minutes.

## What can an attacker actually do to a model?

Agarwal splits the attacks across the two phases of model development, learning and inference, and covers five of them:

- **Poisoning**: tamper with the training data or labels. Against availability (flip cat and dog labels until the model is useless) or against integrity (plant a backdoor, like the stop sign with a yellow square that the model learns to read as a speed limit).
- **Property inference**: learn things about the training set the model never used as features, because it stores more than it needs to.
- **Membership inference**: query the model to work out whether a given sample was in training. Harmless with dog breeds, ugly with hospital records.
- **Model extraction**: hammer a victim model with queries, nonsense passages included, and train a copy that behaves the same. Both an IP and a privacy problem.
- **Evasion**: feed the deployed model an adversarial example, such as the classic panda with a sprinkle of noise that the model reads as a gibbon.

## The incidents are the memorable part

Each attack comes with a story. Microsoft's Tay chatbot, built to chat with 18 to 24 year olds and learning from Twitter, was taken offline within 24 hours after users fed it offensive tweets: poisoning in the wild. PoisonGPT used rank-one model editing (ROME) to change one answer in an open-source model, so it claims Yuri Gagarin walked on the moon while behaving perfectly on every other prompt. Meta's Llama leaked on 4chan about a week after it was announced, which serves to illustrate extraction, with the fair caveat that some people argue open models help safety research.

The evasion examples are the ones you'll repeat at lunch. A University of Maryland and Facebook AI sweater that makes its wearer invisible to an object detector. The 2019 Tesla Autopilot research, where an adversarial image that looks like a clear day gets a high rain score and switches the wipers on, and noise on lane markings makes the car lose the left lane. And a satellite object detector that is about 94% sure of a car until stickers and tape go on the roof.

## So how do you defend a model?

The mitigations are mostly security hygiene applied to ML: secure by design, confidentiality, integrity and availability for the data, least privilege for people and for the third parties calling your APIs. On the ML side, outlier detection to catch poisoned points, storing only the data you need to blunt property inference, and anonymisation, which healthcare already does. GenAI folks get pointed at the OWASP Top 10 for LLMs, where training data poisoning and prompt injection map straight onto the attacks above.

"There are many open source tools that exist to help defend against adversarial machine learning attacks," Anmol Agarwal said at Conf42 Machine Learning 2024, and the last third of the talk shows three:

- **Adversarial Robustness Toolbox (ART)**: a Python library covering evasion, poisoning, inference and extraction. The demo poisons 50 training images with the baby-on-board trigger, loads a Hugging Face model in PyTorch and gets the 90% attack success rate.
- **ModelScan** from Protect AI: scans saved models for serialization attacks and reports unsafe operators by severity before you load anything.
- **MITRE ATLAS**: the ATT&CK-style matrix for ML, with tactics from reconnaissance to model access. The walkthrough covers the Cylance malware detection case study, where researchers reverse-engineered the model and hand-crafted malware it scored as benign.

## Who should watch

Engineers shipping models who have never threat-modelled one, and security people who want the ML vocabulary. If you already run red-team exercises against your models, you'll know the material; the ART demo is still a handy reference.

## Related Conf42 talks

- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 LLMs 2024.
- Pavel Solikov on [security and adversarial attacks](https://www.conf42.com/Machine_Learning_2026_Pavel_Solikov_security_adversarial_attacks) at Conf42 Machine Learning 2026.
- Eugene Neelou [introducing MLSecOps](https://www.conf42.com/DevSecOps_2022_Eugene_Neelou_ai_introducing_mlsecops_for_software_20) at Conf42 DevSecOps 2022.

[Watch Anmol Agarwal's talk](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial)

[Watch the talk on YouTube](https://youtu.be/QTqH2_Y9Kow).

## Watch the talk

[A Beginner's Guide to Adversarial Machine Learning](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
