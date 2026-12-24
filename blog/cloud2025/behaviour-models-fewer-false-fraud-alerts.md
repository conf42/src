# Fraud detection gets better by flagging fewer innocent customers

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/behaviour-models-fewer-false-fraud-alerts

In short: Sandeep Jarugula of U.S. Bank at Conf42 Cloud Native 2025 on AI fraud detection with predictive analytics, behaviour models and real-time risk scoring.

A fraud system that blocks half your legitimate customers is not secure, it is just rude. Sandeep Jarugula, Senior Software Engineer Team Lead at U.S. Bank, used his talk at Conf42 Cloud Native 2025 to explain how AI-driven fraud detection in cloud-native financial systems combines predictive analytics with behaviour-based models, and why cutting false positives matters as much as catching fraud.

It is a short overview talk, about 15 minutes, aimed at people who want the shape of a modern fraud pipeline rather than model code. The numbers in it are industry figures Sandeep presents, not U.S. Bank internals.

## False positives are the hidden cost

The figure that frames the talk: traditional rule-based systems, in Sandeep's comparison, can generate up to 50% false positives, while AI-powered detection brings that under 10%. Every false alert is an analyst's time and a customer whose card stopped working at the till. Fewer of them means security teams spend their hours on genuine threats.

Predictive analytics does the first pass. Models analyse huge transaction volumes, score each transaction in milliseconds, and keep learning as fraud patterns change. That last part is the real difference from static rules: fraudsters read the rulebook too, eventually.

## Your customer's habits are the baseline

The second half of the pipeline is behavioural. The system builds historical profiles of how each user transacts and compares live activity against them, in real time. Sandeep's examples of anomalies are the kind any bank would recognise: an unusual international wire transfer, a sudden change of transaction location, or abnormal purchasing across several platforms.

Since, as he puts it, most fraud starts as irregular behaviour, catching the deviation early is how losses get prevented rather than refunded. He cites institutions such as JPMorgan, Mastercard and Goldman Sachs as heavy investors in this kind of system.

## The pipeline, in three moves

Sandeep breaks anomaly detection into three steps: establish a baseline, monitor in real time, and generate alerts. Risk management gets its own three: analyse the transaction, score the risk, take automated action. The point of real-time scoring is that the protective action (hold, step-up verification, block) happens before the money leaves.

None of this works without the boring parts, and he names them: data governance, model validation and continuous monitoring. A fraud model that nobody validates is a liability with a confidence score.

## Who should watch

Engineers joining a payments or fraud team who want a quick vocabulary of the moving parts: predictive models, behavioural baselines, risk scoring, automated response. If you already build fraud models, expect a refresher rather than new technique; there is no architecture diagram of a specific stack or discussion of feature engineering.

## Related Conf42 talks

- [Venkateswarlu Boggavarapu on graph databases for financial fraud detection](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) adds the relationship angle that per-user baselines miss.
- [Pavel Zapolskii on building a reliable anti-fraud system with machine learning](https://www.conf42.com/Prompt_Engineering_2024_Pavel_Zapolskii_machinelearning_antifraud_systems) is more hands-on about the modelling.
- [Sasidhar Reddy Somula on real-time fraud prevention at scale with SRE and ML](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sasidhar_Reddy_Somula_real_time_fraud) covers keeping such a system up.

[Watch Sandeep's talk](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security)

[Watch the talk on YouTube](https://youtu.be/QD0bcXGgsFw).

## Watch the talk

[AI-Powered Fraud Detection in Cloud-Native Financial Systems: Enhancing Security with Predictive and Behavioral Analytics](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
