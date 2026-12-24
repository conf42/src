# AI fraud detection needs a roadmap, not just a model

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-fraud-detection-roadmap-mastercard

In short: Vinod Upputuri of Mastercard at Conf42 Python 2025 on supervised, unsupervised and deep learning for fraud, real-time prevention and an implementation roadmap.

Fraudsters adapt faster than rule engines get updated, which is the whole argument for learning systems. At Conf42 Python 2025, [Vinod Upputuri](https://www.conf42.com/Python_2025_Vinod_Upputuri_fraud_ml_numpy), Senior Software Engineer at Mastercard with 11 years in financial services, gave an overview of AI-powered fraud detection: the three families of models, the prevention techniques that work in real time, and a four-step roadmap for rolling it out.

Expectation management first. The session title and abstract promise code with NumPy, PyTorch, Ray and asyncio, but the recording is a strategy overview with no code or library walkthrough. Watch it for the problem framing and the rollout plan; bring your own PyTorch.

## Three ways to learn what fraud looks like

Upputuri splits the models into three approaches. Supervised learning learns from labelled historical transactions, much like an email spam filter learns from flagged messages. Unsupervised learning finds anomalies that match no known pattern, such as an unusual device or location, and is what catches new schemes early. Deep learning processes thousands of data points per transaction in real time and, in his framing, stops fraud while it is happening rather than flagging it afterwards.

## Prevention happens in milliseconds

The real-time section has three techniques. Transaction analysis scores each payment as it arrives; his example is a New York cardholder whose card suddenly appears in London, flagged on location and amount. Behavioural biometrics builds a profile from how a person types, swipes and presses on a screen, a fingerprint that is hard to fake even with stolen credentials. Synthetic identity detection cross-references data across systems to spot identities stitched together from several real people, which traditional checks tend to miss.

He applies these to four use cases: transaction monitoring, account takeover protection, synthetic identity fraud in applications such as loans, and phishing detection, where natural language processing scans emails, messages and calls for suspicious patterns and links.

## A four-step rollout

The roadmap is the most reusable part:

1. **Define objectives** tied to the organisation's risk management strategy.
2. **Assess the data** before training, because poor or biased data produces poor or biased models; his example is discovering that behavioural signals were never collected.
3. **Select and train models**, trying supervised, unsupervised and deep learning, and favouring ones that adapt and can be explained.
4. **Deploy in phases with monitoring**, for instance online payments first, then other regions or transaction types once the model is tuned.

As he puts it, fraud detection is not a set-and-forget job.

## The hard parts

Upputuri is upfront about challenges. Biased training data can wrongly flag legitimate customers from particular demographics. Black-box models are hard to defend when a customer asks why their payment was declined, so explainable AI matters for regulators and customers alike. Regulation on data privacy and algorithmic fairness keeps moving, and static models decay as fraud tactics change.

The talk cites many headline percentages for accuracy, reduction in false positives and investigation speed. They are presented as industry figures, not Mastercard measurements, so treat them as context rather than benchmarks.

## Who should watch

Engineers and product people new to payments fraud who want the shape of the problem and a rollout plan to discuss with risk teams. Engineers looking for distributed ML pipeline code should pair it with a more hands-on session.

## Related Conf42 talks

- [AI-Powered Fraud Detection in Cloud-Native Digital Payments](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) by Sandeep Katuri at Conf42 Cloud Native 2025.
- [Real-Time Fraud Detection at Scale: An Advanced Architecture for Combating E-Commerce Review Manipulation](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection) by Satyanandam Kotha at Conf42 Machine Learning 2025.
- [AI-Powered Payment Systems: Balancing Security and Experience Through Intelligent Fraud Prevention](https://www.conf42.com/Large_Language_Models_LLMs_2025_Arpit_Mittal_payment_security_fraud) by Arpit Mittal at Conf42 LLMs 2025.

[Watch Vinod Upputuri's talk](https://www.conf42.com/Python_2025_Vinod_Upputuri_fraud_ml_numpy) or the [YouTube recording](https://youtu.be/iwGPzDzRVmE).

## Watch the talk

[Python-Powered Fraud Detection: High-Performance ML Systems with NumPy, PyTorch, and Ray](https://www.conf42.com/Python_2025_Vinod_Upputuri_fraud_ml_numpy) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
