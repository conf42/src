# Payment fraud AI now has to beat adversarial AI too

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/ai-payment-fraud-adversarial-quantum

In short: Sandeep Katuri at Conf42 Cloud Native 2025 on AI fraud detection for digital payments, biometrics, federated learning, adversarial attacks and post-quantum crypto.

What happens when fraudsters train their own models to look normal to yours? Sandeep Katuri, a Lead React Developer, spent his Conf42 Cloud Native 2025 talk on AI-powered fraud detection in cloud-native digital payments, and the most interesting part comes late: defending against adversarial AI and preparing payment encryption for quantum computers.

This is a broad survey talk. It strings together market figures, techniques and anonymised case studies rather than one system in depth, so treat it as a tour of the field.

## The scale problem

Sandeep frames it with two projections he cites: digital payments passing 15 trillion dollars by 2027, and online fraud reaching 48 billion dollars a year by 2025. Contactless payments, e-wallets and blockchain-based systems grow the volume; fraud grows with it.

Static rules cannot keep up, he argues, because fraudsters study them. AI models trained on transaction history, deep learning that keeps learning new patterns, and anomaly detection over behavioural data are his answer, with real-time monitoring that lets legitimate payments through and stops the rest in milliseconds.

## Biometrics without the friction

The real-time section pairs monitoring with multi-factor biometric authentication: facial recognition, fingerprints and behavioural analysis combined. The design goal he stresses is that verification finishes fast enough that the paying customer barely notices, so security does not cost conversions.

## Privacy-preserving collaboration

Two ideas from the blockchain section are worth knowing even if you never touch a chain. Zero-knowledge proofs let a transaction be verified without revealing sensitive details. Federated learning trains models across distributed networks while data stays local, which lets financial institutions learn from each other's fraud patterns without sharing customer records.

The case studies that follow (a "leading bank", "Fintech B", "Company X") report double-digit drops in chargebacks and faster processing. They are unnamed, so they are illustrations, not benchmarks you can check.

## The attacker has a model too

Here is the sharp bit. Adversarial AI manipulates transaction data, such as purchase patterns or timestamps, so a fraudulent transaction looks normal to the detection model. Sandeep likens it to a blind spot in the system's vision. The defence is adversarial training: expose the model to simulated attacks during training so it builds resistance, which he compares to a vaccine. Explainable AI joins the list too, so each fraud decision is traceable for regulators.

## Encryption with an expiry date

The last threat is quantum computing, which could render today's encryption obsolete. He points to post-quantum approaches that financial institutions are exploring, including lattice-based, code-based and multivariate cryptography, and argues for adopting quantum-resistant methods before the threat becomes real. For payment data that must stay confidential for years, that timing argument holds up.

## Who should watch

Developers and product people new to payments security who want a map of what the fraud stack involves, from models to biometrics to cryptography. Fraud data scientists will find the adversarial and federated sections the most relevant and the rest familiar.

## Related Conf42 talks

- [Sandeep Katuri's follow-up on AI and LLMs for digital payment security](https://www.conf42.com/Large_Language_Models_LLMs_2025_Sandeep_Katuri_security_payment_fraud) revisits the topic with language models.
- [Arpit Mittal on balancing security and experience in AI payment systems](https://www.conf42.com/Large_Language_Models_LLMs_2025_Arpit_Mittal_payment_security_fraud) digs into the friction trade-off.
- [Ndubuisi Obirije on AI against social-engineering payment fraud](https://www.conf42.com/Incident_Management_2024_Ndubuisi_Obirije_30_ai_fraudulent_payments) covers the scams that start with a person, not a packet.

[Watch Sandeep's talk](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security)

[Watch the talk on YouTube](https://youtu.be/BSBjjMKi9OE).

## Watch the talk

[AI-Powered Fraud Detection in Cloud-Native Digital Payments: Real-Time Security and Future Innovations](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
