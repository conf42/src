# Securing enterprise AI is mostly zero trust you should already have

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/ai-security-zero-trust-runtime-checklist

In short: Chintan Udeshi of Palo Alto Networks lays out AI threats and controls at Conf42 Machine Learning 2025, from model poisoning to runtime protection.

Log4j sat in production software for more than seven years before anyone noticed it, and Chintan Udeshi uses that fact to explain why AI security can't stop at patching. At Conf42 Machine Learning 2025, Udeshi, Principal Product Manager at Palo Alto Networks working on AI, container and runtime security, walks through the new threats AI brings and argues that most of the defence is the zero trust discipline enterprises should already practise, applied to models and their data.

It's a vendor-neutral talk: he works at a security company but doesn't pitch a product. It reads as a structured checklist for teams about to put AI into critical systems.

## Why the stakes went up

Udeshi cites a PwC report in which around 86% of executives expected AI to become mainstream technology in 2025, with 60% of organisations planning to put it into mission-critical infrastructure. Put a model into the core and its exposure grows with it. He also brings field notes from the RSA Conference in San Francisco, where many companies he spoke to had already shipped customer-facing chatbots and virtual assistants.

## The new attack surface

He sorts AI threats into two tiers. The first tier is the obvious one: poisoned training data that corrupts the system's integrity, privacy failures (picture a chatbot handing out a customer's Social Security number), AI-generated misinformation and deepfakes at scale, and regulatory exposure that varies by industry and region.

The second tier is where it gets uncomfortable. Realistic impersonations aimed at executives. Phishing personalised for every recipient, then lateral movement once inside. Model poisoning, which bends outputs rather than data. And adversarial probing, where attackers feed varied inputs to map what a model reveals and then reverse-engineer its weaknesses. Your model's error messages are now part of your attack surface.

## The controls, layer by layer

The defensive half is methodical. Protect the model itself against DDoS, prompt injection and data leakage, and secure traffic between application and model. Encrypt data at rest so a stolen database is useless. Use role-based access control to shrink who can touch what.

Then zero trust. Udeshi contrasts it with the old perimeter model, where anything from inside the network was trusted: with data spread across data centres and public clouds, every request gets authenticated, MFA is the default, and every user and service gets least privilege. Micro-segmentation stops malware from spreading laterally when one part is compromised. Runtime protection watches live traffic for anomalies, because some vulnerabilities, Log4j-style, are unknown until they aren't. His concrete monitoring example: if all your offices are in the US, an access attempt from another continent should be flagged.

## Security from day one, regulation all the way through

On the lifecycle he is blunt: security is usually an afterthought in architecture, and it shouldn't be. Write security requirements up front, enforce secure coding standards and strict access control, run penetration and stress tests, schedule vulnerability assessments and attack simulations, and keep tested backups and a recovery plan.

The compliance tour covers HIPAA for healthcare, FIPS for finance, FedRAMP, GDPR's consent, data minimisation and explanations for automated decisions, and the EU AI Act's risk categories and prohibited practices. He ends on ethics: balanced training data, documented controls, data minimisation and humans who can override the model.

## Who should watch

Engineering leads and architects about to put AI into a regulated or mission-critical path, and security people who need a shared vocabulary with ML teams. Seasoned AppSec engineers will know the controls; the threat taxonomy is the part to borrow.

## Related Conf42 talks

- Manuel Heinkel of AWS with [a practical guide to securing generative AI applications](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security).
- Jorrik Kiijnsma of Sopra Steria on [prompt injection attacks in LLM-powered web apps](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jorrik_Kiijnsma_attacks_risks_security).
- Sudheer Obbu of JPMorgan Chase on [zero trust MLOps for AI pipelines](https://www.conf42.com/MLOps_2025_Sudheer_Obbu_zero_trust_mlops).

[Watch Chintan Udeshi's talk](https://www.conf42.com/Machine_Learning_2025_Chintan_Udeshi_security_enterprise_innovation)

[Watch the talk on YouTube](https://youtu.be/JUVZXO9swIY).

## Watch the talk

[Beyond the Hype: Implementing Robust AI Security for Enterprise Innovation](https://www.conf42.com/Machine_Learning_2025_Chintan_Udeshi_security_enterprise_innovation) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
