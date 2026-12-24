# A Field Guide to LLM Attacks and the Open Tools That Test Them

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/llm-attack-taxonomy-and-audit-tools

In short: Jose Manuel Ortega at Conf42 LLMs 2025 maps LLM attack classes, from prompt injection to membership inference, and demos TextAttack on a sentiment model.

A sentiment model that reads "I love this film" as positive can be flipped to negative by swapping a couple of words for synonyms, while the review still means the same thing. That demo closes the talk Jose Manuel Ortega, a freelance backend developer and long-time Conf42 speaker, gave at Conf42 Large Language Models 2025: a developer's map of how LLMs get attacked and which open tools let you test your own.

It is a broad survey. Expect a short refresher on transformers, a taxonomy of attacks with paper references, and a tour of tools, rather than a single deep exploit.

## From transformers to the OWASP list

Jose starts with the basics: self-attention from the 2017 paper *Attention Is All You Need*, encoders and decoders, pre-training then fine-tuning. That groundwork matters later, because several attacks target a specific stage, poisoning the fine-tuning data rather than the prompt. He then anchors the security discussion in the OWASP Top 10 for LLM applications, published in response to how fast these models spread into production.

## Six attack classes worth naming

The middle of the talk is a taxonomy. Prompt injection comes first, direct (jailbreaking, with the "Do Anything Now" prompt studies as the reference) and indirect, where hidden instructions arrive inside a web page or a document the model is asked to summarise. He also cited research showing GPT-4 can be steered through ciphered or encoded messages that slip past monitoring. Then the classic adversarial ML catalogue:

- **Evasion**: small changes to inputs at inference time that cause misclassification.
- **Poisoning**: malicious samples injected into training or fine-tuning data.
- **Model inversion**: reconstructing sensitive training data from predictions.
- **Model extraction**: replicating a proprietary model by querying it at scale.
- **Membership inference**: using confidence levels to guess whether a record was in the training set.

He also separates white-box attacks, where the attacker knows architecture and parameters, from black-box ones that only watch inputs and outputs. Most attacks on hosted LLMs are the second kind, which is worth remembering when someone says the weights are private, so you are safe.

## The toolbox

The tools section is the reason to bookmark the video. Jose covers automated jailbreak generators such as PAIR (Prompt Automatic Iterative Refinement) and a tree-search approach that explores attack variants, Fairness Indicators for evaluating fairness across data and models, and two guard models from Hugging Face: a small classifier trained on a large dataset of injection and jailbreak prompts, and Meta's Llama Guard, which labels content as safe or unsafe across 14 categories.

## The TextAttack demo

The finale uses TextAttack against a pretrained BERT sentiment model trained on the IMDB review dataset. A synonym-swap attack rewrites a positive review, the meaning stays positive, and the model's prediction flips to negative. The fix uses the same library: augment the training set with the adversarial samples and retrain, so the model learns to resist that perturbation.

## Who should watch

Developers and security engineers who want the vocabulary of LLM and ML attacks in one session, with pointers to papers and open tools. Red teamers who already live in this material will find it a useful reading list rather than new ground.

## Related Conf42 talks

- Anmol Agarwal of Nokia with [a beginner's guide to adversarial machine learning](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial) at Conf42 Machine Learning 2024.
- Joshua Arvin Lat and Sophie Soliven on [building your own LLM vulnerability scanner](https://www.conf42.com/Large_Language_Models_LLMs_2024_Joshua_Arvin_Lat_Sophie_Soliven_vulnerability_scanner_audit) at Conf42 LLMs 2024.

[Watch Jose Manuel Ortega's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jose_Manuel_Ortega_security_auditing_tools)

[Watch the talk on YouTube](https://youtu.be/TA7vN_AvIuM).

## Watch the talk

[Security and auditing tools in Large Language Models (LLM)](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jose_Manuel_Ortega_security_auditing_tools) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
