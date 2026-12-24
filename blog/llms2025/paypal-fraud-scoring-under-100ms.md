# PayPal's Fraud Scoring Has to Decide in Under 100 Milliseconds

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/paypal-fraud-scoring-under-100ms

In short: Arpit Mittal, Staff Software Engineer at PayPal, at Conf42 LLMs 2025 on AI fraud prevention, risk scoring and personalisation in payment platforms.

A payments platform has two customers it must never confuse: the one buying shoes at 2am and the one pretending to be them. At Conf42 Large Language Models 2025, Arpit Mittal, a Staff Software Engineer at PayPal with 14 years in payments, described how AI-driven fraud prevention and personalisation try to stop the second without annoying the first.

This is a business-outcomes talk. It is full of percentages and case studies and light on model internals, so watch it for the problem framing and the shape of the system, not for feature engineering recipes.

## Security that customers never notice

Arpit opened with the ordinary features that make payments hard to secure: password resets via OTP and email, saved card details that autofill on the next purchase, crypto and gift cards as funding instruments, buy now pay later, coupons. Every one of them collects data that has to be encrypted and stored in PCI-compliant form. The tension he kept returning to is that customers want strong protection and zero friction at the same time.

## Risk scoring on 200 data points, in real time

The fraud section describes a dynamic risk-scoring engine that looks at behaviour and flags deviations: a transaction from an unusual location at an unusual time, a large international payment that does not match history, an account with bad records. According to the talk, the engine analyses more than a billion transactions a day, evaluates over 200 data points per transaction, and makes its decision in under 100 milliseconds. Arpit reported a 76% reduction in fraudulent transactions alongside 92% fewer false positives.

That last pairing is the interesting one. Cutting fraud is easy if you are willing to decline everyone; cutting false positives at the same time is what moves revenue.

## The case studies

Two case studies carry the middle of the talk. A North American e-commerce retailer facing a monthly rise in fraud deployed scoring that used behaviour patterns, device fingerprinting and geolocation, with Arpit reporting an 82% drop in fraud and 95% fewer false positives within three months. A travel booking platform used the personalisation engine (booking history, price sensitivity, seasonal preferences) to cut cart abandonment and raise conversion. He also described support chatbots handling around 200,000 daily interactions in 12 languages and resolving most queries without a human.

## Where payments go next

The closing section is speculative and fun: biometric payments replacing plastic cards, smart-home devices that reorder groceries and pay automatically, in-car payment at the fuel pump, purchases made through voice assistants. Each of those removes a human confirmation step, which is exactly why the risk-scoring part of the talk matters more, not less.

## Who should watch

Product and platform engineers in fintech or e-commerce who need the vocabulary of fraud prevention (risk scores, false positives, chargebacks, friction) and a sense of what the trade-offs look like at PayPal scale. Fraud ML specialists will want more depth; the related talks below go further into the modelling.

## Related Conf42 talks

- Surendra Lakkaraju of Amazon on [real-time risk scoring with machine learning and Bayesian networks](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication) at Conf42 Cloud Native 2025.
- Pavel Zapolskii of Exness on [building a reliable anti-fraud system with machine learning](https://www.conf42.com/Prompt_Engineering_2024_Pavel_Zapolskii_machinelearning_antifraud_systems) at Conf42 Prompt Engineering 2024.

[Watch Arpit Mittal's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Arpit_Mittal_payment_security_fraud)

[Watch the talk on YouTube](https://youtu.be/NnLfDPa3coc).

## Watch the talk

[AI-Powered Payment Systems: Balancing Security and Experience Through Intelligent Fraud Prevention](https://www.conf42.com/Large_Language_Models_LLMs_2025_Arpit_Mittal_payment_security_fraud) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
