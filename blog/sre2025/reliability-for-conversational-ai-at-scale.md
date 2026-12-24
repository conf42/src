# Keeping conversational AI under 300 ms when the model is a black box

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/reliability-for-conversational-ai-at-scale

In short: Raghu Chukkala of Verizon at Conf42 SRE 2025 on SRE for contact center AI with four-layer observability, automated remediation and AI-aware chaos tests.

A chatbot that fails is not a 500 page somebody retries later: it is an annoyed customer, live, on the phone or in the chat window. At Conf42 Site Reliability Engineering (SRE) 2025, Raghu Chukkala, Lead AI Chatbot Engineer and Architect at Verizon, walked through how his team runs Contact Center AI (CCAI) at a 99.99% uptime target and a 300 millisecond response ceiling, and why classic monitoring was not enough to get there.

The headline number in the talk is a 73% cut in mean time to recovery through automation. The more useful part is how they got it.

## Your dashboards do not understand your model

Raghu's starting point is that traditional monitoring was never built for AI systems. The transformer-based NLP models behind intent recognition and response generation are black boxes: you cannot inspect their internal state the way you inspect a microservice. Traffic is irregular, with spikes from product launches, seasonal sales or a random social media moment, so threshold-based alerting misfires. And a single conversation can touch CRMs, speech engines, databases and third-party APIs, so a small backend failure ripples through the whole AI stack.

His answer is a four-layer observability model:

- **Business impact**: conversation completion rate and customer satisfaction.
- **Model performance**: intent accuracy, fallback rate, entity extraction quality.
- **System performance**: latency, error rate, throughput.
- **Infrastructure**: CPU, memory, disk, saturation.

The point of stacking them is correlation. A rise in fallback responses can then be traced to its cause, whether that is model drift, a slow backend or a starved node.

## Failure modes that only AI systems have

The section on recurring failure patterns is the one to bookmark. Intent classification degrades gradually, for example when a new product name or new slang appears and accuracy slides over time. Small backend delays compound through the AI pipeline into latency cascades. A single edge-case query can eat enough memory or CPU to hurt every other session. And one external API going down can take out the entire conversational flow.

Naming these patterns matters because each one becomes something to detect, alert on and test for.

## Chaos engineering, aimed at the AI layer

Raghu's chaos experiments target the model, not just the infrastructure: corrupted conversation memory, misclassified intents in sequence, model components failing from memory overflow. The loop is the familiar one (hypothesis, targeted experiment with safety controls, analysis, hardening), pointed at the failure modes above.

Remediation is automated the same way: ML-based anomaly detection, automatic triage into known classes like intent degradation or resource starvation, then actions such as scaling, rerouting, throttling or restarting a service, with each incident feeding back into future detection. Under extreme load the team trades model weight for speed, switching to lighter models or temporarily reducing precision, alongside predictive autoscaling, token-based routing and conversation sharding across clusters.

## Ship models like you ship risky code

New models go through shadow testing (running beside production without serving users), then a canary slice of traffic, then a gradual ramp with automated rollback, then full rollout. Raghu also ties SLOs to cost: tracking latency, throughput, utilisation and intent accuracy lets the team right-size GPU capacity off-peak, and he reports 30 to 40% cost savings from aligning SLOs with real user needs.

## Who should watch

SREs inheriting an AI-powered product, especially chat or voice, and ML engineers who have never had to think about MTTR. If you already run LLM features in production, the failure-pattern list and the layered metrics are the takeaways.

## Related Conf42 talks

- [Scaling Conversational AI in Production](https://www.conf42.com/MLOps_2025_Manoj_Kumar_Vunnava_scaling_conversational_ai) by Manoj Kumar Vunnava covers the contact center problem from the MLOps side.
- [SRE 2.0: Amplifying Reliability with GenAI](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Indika_Wimalasuriya_amplifying_genai_reliability) by Indika Wimalasuriya flips the direction: AI helping SREs.
- [Building Trust in Conversational AI](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust) by Shradha Kohli looks at explainability for chatbots.

[Watch Raghu Chukkala's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Raghu_Chukkala_scaling_conversational_ai)

[Watch the talk on YouTube](https://youtu.be/qPUBmtFfFTk).

## Watch the talk

[Scaling Conversational AI: SRE Challenges and Solutions for High-Availability CCAI Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Raghu_Chukkala_scaling_conversational_ai) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
