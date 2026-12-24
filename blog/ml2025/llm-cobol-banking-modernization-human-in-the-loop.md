# LLMs for COBOL migration, with humans reviewing every step

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/llm-cobol-banking-modernization-human-in-the-loop

In short: Sandeep Gourneni (Hitachi Digital Services) at Conf42 Machine Learning 2025 on a four-stage LLM framework for moving banking COBOL to microservices.

Banks that still run on COBOL spend most of their IT budget keeping it alive. At Conf42 Machine Learning 2025, Sandeep Gourneni, a technical program manager at Hitachi Digital Services with more than 17 years in banking transformation, presents a framework that uses large language models to translate legacy code while domain experts, engineers and compliance officers review the result. His opening numbers set the stakes: "Legacy maintenance is consuming up to 65% of IT budgets in most financial institutions."

## Why modernising keeps failing

Sandeep calls it the modernization paradox. Traditional transformation programmes, he says, have an 85% failure rate, average more than 24 months, and in his experience run budgets three to five times over. He describes one project that began with an 18-month plan and took over four years. Meanwhile the pool of COBOL developers is shrinking while demand for digital services grows. Rip-and-replace and manual conversion, he argues, cannot scale for systems with zero tolerance for errors.

## A four-stage pipeline, not a prompt

The architecture is deliberately plain. Legacy code ingestion handles COBOL parsing and domain mapping. LLM translation applies banking-specialised model processing. Verification checks behaviour equivalence through testing. Human review adds expert validation and refinement.

Three technical choices carry it:

- **Extended context windows**, so a model can process an entire banking module at once and keep the relationships between functions.
- **Financial-domain fine-tuning**, so the model understands accounting principles, transaction processing and regulatory requirements.
- **Multi-language output**, translating between COBOL, Java, Python and other modern languages while keeping the semantics.

## Humans are a system, not a safety net

The part worth stealing is the oversight design. Reviews are role-based: engineers, compliance officers and domain experts validate different aspects of the transformation. Automated compliance flagging surfaces potential regulatory issues for a person to decide. Performance verification compares behaviour through side-by-side runtime. And a feedback loop feeds human corrections back into the model. "This isn't about replacing human expertise, it's about amplifying it," Sandeep said at Conf42 Machine Learning 2025.

## The case study and the claimed results

His case study is a major bank's transaction system processing 3 million daily transactions from 10 million lines of 30-year-old COBOL, moved through assessment, preparation, translation and migration to containerised microservices. The results he reports from earlier implementations are 80% less human effort on code translation, 60% faster testing and verification, 75% fewer regression defects and a 35% lower total cost of ownership. He cites one regional bank projecting savings of over $12 million over five years. These are the speaker's figures from his own engagements; the talk does not show the measurement method, so treat them as claims to test in your own pilot.

The adoption roadmap has four phases: assessment and preparation, a pilot on non-critical modules, scaled implementation, then continuous improvement.

## Who should watch

Tech leaders and architects in financial services weighing an AI-assisted COBOL migration, who want a blueprint of stages, review roles and rollout order. It is a slide-driven overview rather than a code walkthrough: you will not get prompts, evaluation harnesses or details of how behavioural equivalence is tested. Engineers wanting that depth should pair it with the talks below.

## Related Conf42 talks

- [Transforming Legacy Banking Systems through Machine Learning - A Real-World Platform Modernization Story](https://www.conf42.com/Machine_Learning_2025_Srinivas_Allam_transforming_banking) by Srinivas Allam at Conf42 Machine Learning 2025.
- [Modernizing Legacy Systems: Achieving Innovation and Stability for Future-Ready Enterprises](https://www.conf42.com/Machine_Learning_2025_Sasidhar_Reddy_Somula_systems_legacy_modernizing) by Sasidhar Reddy Somula at Conf42 Machine Learning 2025.
- [Bridging Legacy and Modern: Architectural Patterns for Oracle SOA Suite Integration with Cloud-Native Spring Boot Services](https://www.conf42.com/Machine_Learning_2025_Vasipally_Nagireddy_legacy_modern) by Vasipally Nagireddy at Conf42 Machine Learning 2025.

[Watch Sandeep Gourneni's talk](https://www.conf42.com/Machine_Learning_2025_Sandeep_Gourneni_banking_optimization) from [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025).

[Watch the talk on YouTube](https://youtu.be/7hxVn0xdtkQ).

## Watch the talk

[LLM-Powered Banking Modernization: A Human-Centric Approach to Legacy Code Transformation](https://www.conf42.com/Machine_Learning_2025_Sandeep_Gourneni_banking_optimization) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
