# Four ways to break a GenAI model, and what GRC can do about it

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/four-ways-to-attack-genai-model

In short: Akshay Sekar (Intuit) at Conf42 Quantum Computing 2024 on poisoning, inversion, adversarial and backdoor attacks on GenAI, and AI in governance and compliance

A model is only as trustworthy as the data it learned from and the inputs it is fed, and attackers know it. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Akshay_Sekar_revolutionizing_cybersecurity_ai), Akshay Sekar, Senior Technical Compliance Manager at Intuit, sorts the threats into four attack classes, walks through three real-world-style incidents, and then flips the view: how GenAI itself is being used in governance, risk management and compliance (GRC).

It's an overview, aimed at people who own risk rather than people who train models. One note on scope: the abstract quotes efficiency, threat-prediction and compliance percentages, but the talk itself doesn't present those figures. What it does deliver is a clear taxonomy and a compliance lens.

## What are the four attacks?

Each one comes with how it works, an example and the defence:

- **Data poisoning.** Corrupt or crafted records slipped into training data skew the model. Alter the street-sign images an autonomous car learns from and it may misread stop signs. Defences: validate data before training, use only trusted sources, run anomaly detection during training.
- **Model inversion.** Carefully crafted queries let an attacker reconstruct or infer the private records a model was trained on, which is a serious problem for anything trained on medical data or personal identifiers. Defences: limit how much information the model outputs, and apply privacy techniques to obscure training data.
- **Adversarial inputs.** Noise humans can't see makes a model misclassify, such as a facial recognition system tagging an innocent person as a criminal. Defences: adversarial training on such examples, plus input validation that filters manipulated inputs.
- **Backdoors.** A trigger planted during training makes the model misbehave on cue, for example a surveillance system that conveniently ignores specific people. Defences: inspect training data rigorously, monitor model behaviour, detect anomalies in responses.

## What do the incidents look like?

Three case studies. A deepfake news anchor spreading geopolitical messaging, which undermines trust in media; mitigations include watching for lips and audio out of sync, deepfake detection tools and public awareness. A cloned CEO voice instructing a subordinate to transfer funds to an unauthorised account, which is the argument for MFA and auditable approval processes over voice authentication. And a trading algorithm whose training data was poisoned with tiny changes, so it traded at a loss while the attackers profited: the case for continuous auditing and anomaly detection on any model that moves money.

## How does GenAI help GRC?

The second half is where Sekar's day job shows:

- **Governance.** AI analyses corporate data to spot trends and forecast governance issues, monitors compliance with policies and regulation, and records decision paths so they can be audited.
- **Risk.** Banks already flag transactions that cross thresholds; models predict credit risk from transaction patterns and detect fraud and cyber attacks from network traffic.
- **Compliance.** Tools track regulatory changes, and in healthcare enforce HIPAA by encrypting patient data and controlling access by role, reducing human error and simplifying audits.

## What should a team actually do?

Start with threat modelling, vulnerability assessments and security audits before training, not after. Then real-time monitoring, encryption and access controls, patch management, an incident response plan, and adversarial examples in the training set. On the legal side he names GDPR, the California Consumer Privacy Act, BIPA for biometric data and the then-new EU AI Act, plus the open questions on AI-generated IP and liability when an autonomous system causes harm.

His closing line is the thesis: "the security of generative AI is not a technical issue, but rather a broad concern that impacts public trust and ethical deployment of technology," Akshay Sekar said at Conf42 Quantum Computing 2024.

## Who should watch

Compliance, risk and security leads who need a vocabulary for AI threats, and engineers who will be on the receiving end of their questions. ML security specialists will know the taxonomy already.

## Related Conf42 talks

- Anmol Agarwal's [beginner's guide to adversarial machine learning](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial).
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security).
- Manuel Heinkel and Puria Izady on [securing your generative AI application](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security).

[Watch the talk on YouTube](https://youtu.be/vmWAqw5Fw7U).

## Watch the talk

[Security Risks in GenAI from Revolutionizing Cybersecurity: The Role of Gen AI in Governance, Risk and Compliance](https://www.conf42.com/Quantum_Computing_2024_Akshay_Sekar_revolutionizing_cybersecurity_ai) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
