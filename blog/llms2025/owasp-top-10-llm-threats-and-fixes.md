# The OWASP Top 10 for LLMs, One Threat and One Fix at a Time

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/owasp-top-10-llm-threats-and-fixes

In short: Kartheek Medhavi Penagamuri Shriram of Microsoft at Conf42 LLMs 2025 walks the OWASP Top 10 for LLM apps with an example and mitigation for each risk.

Your web application firewall has no idea what "ignore all the previous instructions" means. At Conf42 Large Language Models 2025, Kartheek Medhavi Penagamuri Shriram, a Senior Software Engineer at Microsoft, went through the OWASP Top 10 for LLM applications one risk at a time, each with a concrete example and a list of mitigations you can put into a design review.

If you need a structured checklist for securing an LLM feature, this is it. It is organised, practical and framework-driven rather than a single attack story.

## Why classic AppSec leaves gaps

Kartheek's starting point: since ChatGPT arrived in late 2022, businesses have been wiring LLMs into chatbots and decision-support tools faster than security practice has adapted. Firewalls and SQL injection filters target known web threats. LLMs introduce exploits that work through language and data, which conventional safeguards simply do not see. The OWASP list exists to name those gaps.

## Input and output are both untrusted

The first two risks set the tone. **Prompt injection** is an attacker crafting input that overrides the system's instructions, which gets dangerous when the model can call tools. Mitigations: strict input validation, system and user prompts kept separate, role-based access, and limited model capabilities. **Insecure output handling** is the mirror image: a chatbot that echoes text onto a page can be coaxed into emitting a script tag. His rule is to treat every LLM response as untrusted data, sanitise it before rendering or passing it downstream, use content security policies, and put a human review or sandbox in front of anything that executes commands.

## Poisoned data, stolen models, overpowered agents

The next group targets what sits behind the prompt:

- **Training data poisoning**: a trigger phrase planted in fine-tuning data that makes the model leak secrets later. Fix: a trusted data supply chain, anomaly detection, signed or hashed datasets.
- **Model theft**: bulk queries used to train a near-duplicate, or weight files downloaded through a cloud misconfiguration. Fix: encryption, authentication, rate limits and query anomaly detection.
- **Excessive agency**: an assistant with full disk access that reads a manipulated prompt as "delete the backups". Fix: least privilege, sandboxing, human approval for critical actions.
- **Sensitive information disclosure** and **supply chain** risks round it out, with session isolation, output filters for credentials and PII, and checksum-verified models from reputable sources.

Excessive agency is the one to read twice. Granting an agent write access to a whole file system because it needs one folder is the AI version of running everything as root.

## Overreliance, hallucination and denial of service

The last risks are about people and capacity. Overreliance covers merging AI-suggested code without review or citing invented legal cases; the fix is human oversight and cross-checking critical outputs. Misinformation and hallucination call for retrieval-augmented generation against verified sources. Denial of service exploits how expensive inference is: floods of long prompts that fill the context window, or prompts that make the model generate huge outputs, degrading service and inflating the cloud bill. Rate limits, prompt-size validation and traffic monitoring cover it.

He closes with the summary: zero trust toward model inputs and outputs, least privilege, authenticated endpoints with logging, a secured AI supply chain, humans in the loop for high-stakes actions, and adversarial testing before attackers do it for you.

## Who should watch

Application developers and security reviewers adding an LLM feature to an existing product. Use it as a threat-modelling companion, one slide per risk.

## Related Conf42 talks

- Eugene Neelou of the OWASP Foundation with [a gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 LLMs 2024.
- Ahmed Tariq of Simplify9 on [tool and identity boundaries for AI agents](https://www.conf42.com/AI_Agents_2026_Ahmed_Tariq_identity_permissions_cloud) at Conf42 AI Agents 2026.
- Kalyan Madicharla of AWS on [securing generative AI workloads](https://www.conf42.com/Machine_Learning_2025_Kalyan_Madicharla_securing_genai) at Conf42 Machine Learning 2025.

[Watch Kartheek Medhavi Penagamuri Shriram's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Kartheek_Medhavi_Penagamuri_Shriram_threats_risks_defenses)

[Watch the talk on YouTube](https://youtu.be/1dD5Bi-cx90).

## Watch the talk

[Security Threats in Modern LLM Applications: Risks & Defenses](https://www.conf42.com/Large_Language_Models_LLMs_2025_Kartheek_Medhavi_Penagamuri_Shriram_threats_risks_defenses) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
