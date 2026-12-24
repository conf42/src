# A quick map of deep learning's three frontiers, from AlphaGo to anomaly detection

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/deep-learning-primer-rl-gans-vaes

In short: Chirag Gajiwala (Nutanix) at Conf42 Internet of Things (IoT) 2024 on deep reinforcement learning, GANs, VAEs and what they mean for security

Deep learning moved on three fronts at once: agents that learn by trial and error, models that generate data, and detectors that spot what doesn't fit. At Conf42 Internet of Things (IoT) 2024, Chirag Gajiwala, Member of Technical Staff at Nutanix, who works on AI/ML in cybersecurity, gives a fast primer on all three, deep reinforcement learning, GANs and VAEs, and on where they point for security teams.

It is an overview for people who know the acronyms and want the map: short, conceptual, and with no code or demo. The figures below come from the literature he cites, not from his own systems.

## What is deep reinforcement learning, in one paragraph?

An agent interacts with an environment, makes mistakes, and adjusts to maximise reward. Pair that with deep neural networks and it can handle huge state spaces. Gajiwala's milestones make the progress concrete: AlphaGo beating Lee Sedol in 2016, UC Berkeley's robotic grasping reaching a 43% success rate after 800 attempts in 2018, and Waymo's self-driving cars logging 35 billion simulated and 20 million real-world miles by 2023.

The technique he singles out is transfer learning: an agent reuses knowledge from one task on another, which cuts training time and the amount of data needed. That is how a driving model takes what it learnt in simulation onto real roads, how a robot generalises grasping across object shapes, and how game AI carries strategy from one game to the next. "So this is where reinforcement learning is a boon," Chirag Gajiwala said at Conf42 Internet of Things (IoT) 2024.

## GANs versus VAEs: which does what?

The clearest part of the talk separates the two generative families.

**GANs** pit a generator against a discriminator until the fakes are good enough to fool it. The applications he lists, with the cited figures:

- Image generation: StyleGAN2 producing photorealistic images at an FID of 2.84.
- Video synthesis: NVIDIA's vid2vid at 2048x1024 and 30 fps.
- Medical data augmentation: a 7% improvement in imaging classification accuracy.
- Drug discovery: generated drug-like molecules with a 39% success rate.

**VAEs** encode data into a latent space and reconstruct it, learning compact representations on the way. Their best uses are less flashy and more useful to an operator:

- Dimensionality reduction: gene data compressed by 98% while keeping 95% of the information.
- Anomaly detection: 96% accuracy in cybersecurity tasks at a 0.1% false positive rate.
- Music generation: coherent 16-bar melodies, with 75% of listeners satisfied.

The distinction he draws is worth keeping: GANs are for making realistic data, VAEs are for understanding the shape of normal data, which is exactly what you need to notice abnormal data.

## Where does this land in cybersecurity?

Gajiwala's own field gets the forward-looking treatment. AI for real-time threat detection and anomaly analysis, automated vulnerability assessment and patching, and fraud detection through pattern recognition. His view is that current tools miss a lot of threats, and that models built on GANs and VAEs will increasingly carry detection, threat modelling and risk identification, including DDoS detection. The flip side, noted on his slides: attackers use AI too, so adversarial AI is the challenge that comes with the territory.

## What comes next?

His trend list: graph neural networks for graph-shaped data such as social networks, recommendation systems (the Netflix and Amazon Prime kind) and drug discovery; multimodal models that handle text, images, audio and video together; AI on edge devices for IoT and autonomous systems, the one nod to the event's theme; and more focus on explainable, accountable AI.

## Who should watch

Engineers and managers who need a fast refresher on how RL, GANs and VAEs differ before a security or ML planning conversation. Practitioners already working with these models will find nothing new; there is no implementation detail or evaluation of a real system.

## Related Conf42 talks

- Chirag Gajiwala on [deep learning in Python for RL, generative models and security](https://www.conf42.com/Python_2025_Chirag_Gajiwala_ai_python_cybersecurity) at Conf42 Python 2025.
- Vijay Kumar Valaboju on [reinforcement learning for adaptive security assessments](https://www.conf42.com/DevSecOps_2024_Vijay_Kumar_Valaboju_reinforcement_learning_assessments).
- Chakradhar Sunkesula on [AI-driven multi-layered IoT defence](https://www.conf42.com/Internet_of_Things_IoT_2024_Chakradhar_Sunkesula_security_ai), from the same event.

[Watch Chirag Gajiwala's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Chirag_Gajiwala_ai_deep_cybersecurity)

[Watch the talk on YouTube](https://youtu.be/EodHWRSCbak).

## Watch the talk

[Pioneering AI Frontiers: Deep Learning's Transformative Impact on Reinforcement Learning, Generative Models, and Cybersecurity](https://www.conf42.com/Internet_of_Things_IoT_2024_Chirag_Gajiwala_ai_deep_cybersecurity) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
