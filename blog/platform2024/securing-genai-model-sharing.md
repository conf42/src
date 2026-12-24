# Before you share a GenAI model, assume someone will poison or invert it

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/securing-genai-model-sharing

In short: Akshay Sekar Chandrasekaran (Intuit) at Conf42 Platform Engineering 2024 on securing GenAI model sharing and deployment, from zero trust to TEEs

A model trained on poisoned data will cheerfully tell you one plus one is four, and a model that leaks its training data can put a patient's health record on the internet for good. At Conf42 Platform Engineering 2024, Akshay Sekar Chandrasekaran, Senior Technical Compliance Manager at Intuit, lays out a security checklist for sharing and deploying GenAI models inside a company: the two attacks to plan for, zero trust and API hygiene, signed models, trusted execution environments and automated scanning in the pipeline.

One note before you press play: the talk page carries the title and abstract of a talk on GenAI for governance, risk and compliance. The recorded session is a different angle on the same subject, titled Secure AI Model Sharing and Deployment, and it is about securing the models themselves rather than using them for GRC. The abstract's percentages do not appear in it.

## Which attacks should you plan for?

He picks two and gives each a risk, a detection method and a mitigation.

**Data poisoning.** Someone tampers with the training data and the outputs drift. Detect it with data validation and provenance checks before training, and by examining outputs for hallucinations and bias. Mitigate by regularly retraining on cleansed, validated data so any early tampering gets diluted.

**Model inversion.** An attacker uses a model's outputs to infer sensitive details from its training data: personal or healthcare information, which in the US means a HIPAA violation, reputational damage and fines. Detect and limit it with privacy controls and output scrubbing that add randomness, and policies applied before and after training. Mitigate with strict access controls and an audit trail of who built the model and who fed it suspicious input. The stakes are permanent, he points out: once the data is out, nobody can scrub it off the internet again.

## Zero trust, applied to models

The security principles start with zero trust, never trust, always verify, even for a request coming from inside the corporate network. For GenAI he breaks it into three:

- **Continuous verification** of data inputs, because input and output interact in near real time.
- **Fewer insider threats** through need-to-know access, so nobody can quietly corrupt training data or walk off with model configurations.
- **Adaptability** to changing cloud environments, for instance logging every access through an API gateway and keeping the logs for compliance.

Most teams build on vendor APIs (he names OpenAI, Anthropic and Hugging Face), so API security gets its own list: OAuth2 or OpenID for identity, fine-grained authorisation, privileged access management or just-in-time access that expires on its own, rate limiting and a CDN such as Cloudflare or AWS against denial of service, TLS in transit, and gateways adding IP allow-listing and forensic logging.

## Computing on data you can't see

Two techniques carry the privacy-heavy cases. Homomorphic encryption lets a model compute on ciphertext, with results that decrypt to what the plaintext computation would have produced, so a model can train on an encrypted dataset, or on data pooled from several sources, without anyone touching the raw records. Trusted execution environments isolate sensitive processing inside the processor, out of reach of the main operating system and even of administrators. His everyday example is the phone, where sensitive assistant and messaging data is processed in such an enclave.

For deployment he adds digital signatures to prove a model has not been altered, secure key management and version control, real-time anomaly detection on model behaviour, and automated response with feedback loops. In operations: vulnerability scanning of models and data pipelines in CI/CD, behavioural analytics and code analysis, and security assessments run continuously so bugs are fixed before a model ships.

## The healthcare case study

It all comes together in a HIPAA-bound healthcare company training a diagnostic model on anonymised patient images: homomorphic encryption so the model processes encrypted images directly, a signature check of the model before each use, and a TEE so the confidential data exists only inside the computation. His forward look covers post-quantum cryptography from standards bodies such as NIST and GenAI-driven predictive security models.

The conclusion is the one security teams always want heard: build it in at the start of the product lifecycle, as part of "a proactive approach where security is not an afterthought, but a foundational component of all AI initiatives," Akshay Sekar Chandrasekaran said at Conf42 Platform Engineering 2024.

## Who should watch

Platform and security engineers being asked to host or share internal models, who want a structured checklist to compare their setup against. It is a survey of controls, without a demo or tool walkthrough.

## Related Conf42 talks

- Manuel Heinkel and Puria Izady on [a practical guide to securing generative AI applications](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security) at Conf42 Large Language Models 2024.
- Kalyan Madicharla on [securing generative AI workloads in the enterprise](https://www.conf42.com/Machine_Learning_2025_Kalyan_Madicharla_securing_genai) at Conf42 Machine Learning 2025.
- Moritz Eckert on [confidential computing with Go](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native) at Conf42 Golang 2021.

[Watch Akshay Sekar Chandrasekaran's talk](https://www.conf42.com/Platform_Engineering_2024_Akshay_Sekar_Chandrasekaran_cybersecurity_governance_genai)

[Watch the talk on YouTube](https://youtu.be/UQTo4VgF1qo).

## Watch the talk

[Transforming Cybersecurity Governance with GenAI: New Paradigms in Risk and Compliance](https://www.conf42.com/Platform_Engineering_2024_Akshay_Sekar_Chandrasekaran_cybersecurity_governance_genai) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
