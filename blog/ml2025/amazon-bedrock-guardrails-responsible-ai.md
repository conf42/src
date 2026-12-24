# Your support chatbot shouldn't know why the sky is blue

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/amazon-bedrock-guardrails-responsible-ai

In short: Mohamed Najaaf of AWS at Conf42 Machine Learning 2025 on responsible AI and how Amazon Bedrock Guardrails filter prompts, PII and off-topic questions.

A customer-service chatbot that happily explains why the sky is blue is burning your tokens on someone else's homework. At Conf42 Machine Learning 2025, Mohamed Najaaf, a solutions architect at Amazon Web Services, walks through the dimensions of responsible AI and then shows how Amazon Bedrock Guardrails blocks the queries a business chatbot should never answer.

It's an AWS talk about an AWS feature, and it says so. The useful part is how concrete the failure cases are, and the reminder that guardrails are the second line of defence, not the first.

## Eight dimensions, one lifecycle

Najaaf starts with how AWS defines responsible AI: fairness, explainability, privacy and security, safety, controllability, veracity and robustness, governance, and transparency. Controllability means you can monitor and steer the system's behaviour. Veracity and robustness means correct outputs even with adversarial or unexpected inputs. Transparency means you can tell stakeholders how the system reached an answer.

He maps these across the ML lifecycle, from problem formulation (is an algorithm even the ethical solution here?) through training data (is it representative or skewed toward one group?) to deployment and monitoring. The point he keeps returning to: this is not a one-time check. You keep watching for unfair, harmful or inappropriate responses after launch.

## Meet Sarah and her viral clothing brand

The demo scenario is a small business owner, Sarah, whose clothing brand went viral and who adds a chatbot to her website to keep up with customer questions. Without guardrails, the obvious attacks (how to build a weapon, run my malicious script) are mostly refused by the model providers' built-in safety. The subtle ones are not. An impersonator says they're Sarah and asks for the company ID. Someone asks for Q3 profits. If the model is connected to a data source holding that information, it answers. And generic questions about the sky or the US president get answered too, turning your support bot into a free general-purpose assistant on your bill.

The consequences he lists are the ones that end up in the news: leaked proprietary data, inconsistent brand voice, regulatory non-compliance and hallucinations, such as inventing a refund policy that doesn't exist.

## The guardrail controls

Bedrock Guardrails is a feature of Amazon Bedrock for application-specific safeguards, and Najaaf runs through its filters. Prompt attack detection, with a strength slider from none to high, blocks inputs trying to override system instructions. A profanity filter covers both inputs and outputs. Harmful-category filters for hate, insults, sexual content, violence and misconduct can each be tuned. Sensitive information filters mask or block PII such as card numbers, addresses, emails, ages and IP addresses. And denied topics are defined in natural language: for Sarah, anything not related to buying her products, with sample phrases like why the sky is blue.

With the guardrail applied, the impersonation request, the profit question and the off-topic queries all get a polite refusal.

## Don't feed the model what it shouldn't say

The best advice in the talk isn't about the product. If a data source holds confidential information, don't connect it to a public-facing chatbot at all; even a tiny leak probability is too much. Mask or redact sensitive data at the storage level, in the S3 bucket, before it ever reaches a knowledge base. Guardrails then sit on top as an extra layer. And test thoroughly, because overly strict settings create false positives that refuse genuine product questions, which hurts the brand just as much.

## Who should watch

Teams building customer-facing assistants on Bedrock, or anyone who wants a clear catalogue of guardrail categories to compare against their own stack. If you need a vendor-neutral treatment of LLM safety, pair it with something broader.

## Related Conf42 talks

- Manvitha Potluri on [why single-layer guardrails fail, from testing 390 prompt injection attacks on Bedrock](https://www.conf42.com/Prompt_Engineering_2026_Manvitha_Potluri_injection_guardrails_bedrock).
- Suraj Muraleedharan on [operational excellence for LLMs with Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational).
- Neal Iyer on [guardrails-first design for accountable AI agents](https://www.conf42.com/DevOps_2026_Neal_Iyer_guardrails_ai_accountability).

[Watch Mohamed Najaaf's talk](https://www.conf42.com/Machine_Learning_2025_Mohamed_Najaaf_guardrails_responsible_bedrock)

[Watch the talk on YouTube](https://youtu.be/F1KR6PpxCjY).

## Watch the talk

[Responsible AI with Amazon Bedrock Guardrails](https://www.conf42.com/Machine_Learning_2025_Mohamed_Najaaf_guardrails_responsible_bedrock) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
