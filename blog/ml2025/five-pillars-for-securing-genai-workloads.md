# Five pillars for securing enterprise generative AI workloads

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/five-pillars-for-securing-genai-workloads

In short: Kalyan Madicharla (AWS) at Conf42 Machine Learning 2025 on a five-pillar security framework for GenAI, from IAM and prompt injection to the EU AI Act.

Your existing cloud security framework was written before anyone could talk your application into leaking its system prompt. At Conf42 Machine Learning 2025, [Kalyan Madicharla](https://www.conf42.com/Machine_Learning_2025_Kalyan_Madicharla_securing_genai), Senior Technical Account Manager at AWS, presents a five-pillar framework for generative AI workloads: infrastructure security, data protection, application security, responsible AI and regulatory compliance.

It's a short, dense talk that works as a checklist you can hold your own GenAI rollout against. Kalyan frames the pillars as interdependent layers, not separate boxes to tick.

## Why the old framework isn't enough

The opening is the market argument: generative AI growing from 13.8 billion in 2023 to a projected 118 billion by 2032, with new security, privacy and ethical risks that existing cloud frameworks don't fully cover. Each pillar, he says, maps to problems seen in real field deployments, from access control breaches to AI outputs nobody was watching.

## Pillar 1: infrastructure, starting with identity

Identity and access management is the number one attack vector, and he cites 67% of organizations reporting unauthorized AI access attempts. So: least privilege and multi-factor authentication first. Encrypt every model endpoint and internal API end to end with TLS 1.3 or higher, consider HSM-backed key storage, and use infrastructure as code with embedded guardrails to prevent drift. Run automated security posture assessments quarterly. Defense in depth, not a perimeter.

## Pillar 2: data is both fuel and liability

Classify training and inference data by sensitivity, and minimize what the model can reach. Protect intellectual property with watermarking, provenance tracking and legal frameworks for AI-generated output. For personal data, lean on synthetic data, federated learning and differential privacy.

## Pillar 3: inputs and outputs are a new attack surface

This is the section most teams underinvest in. GenAI apps aren't traditional apps, and prompt injection lets users steer model behaviour with crafted input. Kalyan's answer is input sanitization and contextual validation on the way in, and output scanning on the way out: real-time toxicity detection, context filtering and safety classifiers. He cites an MIT Technology Review study finding 72% of GenAI adopters have already had at least one unsafe output incident.

## Pillars 4 and 5: ethics and regulators

Responsible AI means clear usage policies with risk categories per use case, routine red teaming, and automated bias detection paired with human review. Prompt security gets its own threat modeling: instruction leakage, boundary enforcement, controlled prompt chaining and context filtering.

On regulation, the EU AI Act treats GenAI in critical sectors as high risk, demanding explainability, risk controls and human oversight, while in the US the FDA, FTC and NIST each offer sector-specific guidance. The practical ask is an audit trail for every GenAI interaction (input, output, user identity and system response) in tamper-evident storage.

## Making it real

The implementation steps are concrete. Run a GenAI-specific security assessment that maps your models, APIs, data sets and endpoints. Write policies with business, legal and technical owners together. Secure APIs with OAuth 2.0 plus PKCE, which protects against token interception in client-side and mobile scenarios. Add rate limiting and usage monitoring to catch abuse.

Looking ahead, he expects adversarial prompts, data poisoning, prompt injection chaining, model inversion and evasion attacks, which push security from static controls towards real-time prompt inspection and output monitoring.

## Who should watch

Security architects, platform engineers and cloud teams who have just been told the company is "doing GenAI" and need a structure for the conversation. It's a framework talk without a demo, so pair it with something hands-on.

## Related Conf42 talks

- [Manvitha Potluri on why single-layer LLM guardrails fail](https://www.conf42.com/Prompt_Engineering_2026_Manvitha_Potluri_injection_guardrails_bedrock) tests hundreds of prompt injection attacks against the input and output pillar.
- [Blaize Stewart on hacking RAG systems](https://www.conf42.com/AI_Agents_2026_Blaize_Stewart_rag_security_injection) shows what the attacker side looks like.
- [Eugene Neelou's gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) is a good primer before this one.

[Watch Kalyan Madicharla's talk](https://www.conf42.com/Machine_Learning_2025_Kalyan_Madicharla_securing_genai) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/LiYrJbxf-Rk).

## Watch the talk

[Securing Generative AI Workloads: A Framework for Safe and Scalable Enterprise Implementation](https://www.conf42.com/Machine_Learning_2025_Kalyan_Madicharla_securing_genai) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
