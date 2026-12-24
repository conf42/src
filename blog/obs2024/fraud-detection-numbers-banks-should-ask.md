# AI fraud detection in banking - the numbers, and the questions to ask

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/fraud-detection-numbers-banks-should-ask

In short: Giriprasad Manoharan (Atyeti) at Conf42 Observability 2024 on AI and data engineering for bank fraud detection - up to 90% accuracy, 25% fewer false positives

Rule-based fraud systems in banks catch too little and flag too much. At Conf42 Observability 2024, Giriprasad Manoharan, Senior Data Engineer at Atyeti, makes the case that real-time data pipelines plus careful feature engineering let AI models do better on both counts, citing detection accuracy of up to 90% and up to 25% fewer false positives.

Set expectations first: this is a five-minute overview, a run through the headline results and principles rather than an architecture or a code walkthrough. It is worth a watch for the framing and the numbers, as long as you bring your own follow-up questions, and we suggest a few below.

## Why do traditional systems fall short?

The starting point is the baseline. According to the talk, traditional fraud detection catches only 50-70% of fraud, while around 30% of what it flags turns out to be legitimate. Both numbers hurt. Missed fraud is direct loss; false positives are blocked cards, angry customers and analysts burning hours on cases that were never fraud. Giriprasad's point is that these limits strain resources and erode customer trust at the same time.

## Where does data engineering come in?

His argument is that the model is only as good as the pipeline in front of it. Two pieces carry the load:

- **Real-time pipelines** that process and analyze large transactional datasets as they arrive, rather than in overnight batches.
- **Feature engineering** that reduces dimensionality and turns raw transactions into a cleaner, more informative input, which he credits for detection accuracy reaching up to 90%.

On top of that, optimized models cut false positives by up to 25% while keeping detection sensitivity high, and case studies from financial institutions show fraud occurrences down by up to 40% along with operational efficiency gains.

## Why does interpretability matter more in a bank?

This is the most practical point in the talk. Giriprasad said at Conf42 Observability 2024 that models "need to be interpretable and scalable, particularly in dynamic banking environments". Regulators expect to see why a transaction was blocked, and transaction volumes only grow, so a model that is accurate but opaque, or accurate but can't scale, doesn't ship.

He also links fraud detection to customer trust: a system that catches more and bothers fewer honest customers is a security feature customers notice.

## What the talk leaves for you to ask

Because the format is short, the figures arrive without methodology, and that is where a practitioner should dig. Before trusting any vendor or paper with similar numbers, it is worth asking:

- Is the 25% a relative cut in false positives (30% becoming about 22.5%) or a drop of 25 points?
- Is "accuracy" measured on a balanced set? Fraud is rare, so accuracy on raw transaction data can look excellent while recall stays poor; precision and recall tell you more.
- Which features did the work, and how fresh do they need to be for real-time scoring?
- How is explainability delivered to analysts and regulators, per decision or per model?

None of these are criticisms of the talk; they are what turns a headline into something you can benchmark against.

## Who should watch

Data engineers moving into fraud or risk teams who want the shape of the problem in one sitting, and engineering managers who need the business case for a feature pipeline. If you want model architectures and evaluation detail, look elsewhere.

## Related Conf42 talks

- Siva Prakash on [financial anomaly detection with graphs](https://www.conf42.com/Observability_2025_Siva_Prakash_financial_anomaly_graph) at Conf42 Observability 2025.
- Subrahmanyam Mamidi on [security and trust in banking](https://www.conf42.com/Observability_2025_Subrahmanyam_Mamidi_security_trust_banking).
- Diliprao Boinapally on [cloud-native financial risk systems](https://www.conf42.com/Observability_2025_Diliprao_Boinapally_financial_risk_cloudnative).

[Watch Giriprasad Manoharan's talk](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection)

[Watch the talk on YouTube](https://youtu.be/xd_P5BsHwGk).

## Watch the talk

[Enhancing Banking Security: Leveraging AI and Data Engineering for Effective Fraud Detection and Prevention](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
