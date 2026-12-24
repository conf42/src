# LLMs that read hospital chargemasters so patients don't have to

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/healthcare-price-estimates-llm-parsed-chargemasters

In short: Deepak Talasila (Google) at Conf42 Kube Native 2024 on an AI platform that turns chargemasters and claims into personal US healthcare cost estimates

You can compare the price of a USB cable across ten shops in a minute, but not the price of a knee scan across two hospitals. At Conf42 Kube Native 2024, Deepak Talasila, Staff Software Engineer at Google, presented an AI platform for US healthcare cost transparency: large language models parse hospital chargemasters, insurance claims and user-reported bills into a pricing database, and machine learning models turn that into personal cost estimates, provider comparisons and help negotiating the bill.

Scope note: despite the Kube-native framing in the title, the talk is about the product and its data pipeline, not about Kubernetes. Expect the problem, the architecture in words and the results, not manifests.

## Why is a medical bill such a surprise?

Deepak's framing is that US healthcare pricing is opaque to everyone, doctors included. The same procedure costs different amounts at different providers, in different zip codes, and depending on what insurance decides to cover. He tells the story of a friend who, without good insurance as a student, put off treating a leg injury until he had a job, and the delay made the injury and the eventual costs worse. Delayed or avoided care is the expensive side effect of not knowing the price.

## How does the platform build a price?

There are three steps. Data collection pulls from hospital chargemasters, insurance claims and costs that users report themselves. Models are trained on that data with features such as regional variation, provider-specific pricing and the user's insurance coverage. Real-time estimation then answers a specific question for a specific person in seconds, with validation and user feedback feeding back into the data.

The enabling piece is the LLM stage. Pricing data lives in long, inconsistent documents, and Deepak credits the last two to three years of language models for making it tractable.

"This would not have been possible to do with with the previous with the previous textual understanding," Deepak Talasila said at Conf42 Kube Native 2024.

## How accurate is accurate enough?

This is the most honest part of the talk. Estimates come with a stated variance of plus or minus 50% for common procedures and plus or minus 30% for complex ones. Deepak acknowledges the range looks wide, and argues it is still a large step up from having no number at all. For freshness, models weight recent data more heavily, so a 2024 estimate leans on 2023 and 2024 prices rather than 2016 ones, while older data still helps the model generalise.

## What did users get out of it?

Beyond estimates, the platform compares prices and quality ratings across providers and generates negotiation support: letters with billing and comparison data attached. Deepak reports that users of the negotiation feature saw an 18% reduction in their medical bills, and a 20% reduction in avoided or delayed care among users once they could budget for treatment.

## Privacy and fairness, by leaving data out

The privacy design is mostly subtraction. Deepak describes encryption and secure computation, differential privacy, federated learning, and not keeping individual data after training. On fairness, the model deliberately takes no personal identifying features, so two people with the same condition, area and coverage get the same estimate.

Next on the list: integration with electronic health records and predictive health spending models, for example estimating what a person with diabetes should expect to spend in one, five and ten years.

## Who should watch

Engineers working on healthcare data, anyone building LLM-based document extraction into a structured database, and product people who want a worked example of where an estimate with honest error bars is still worth shipping.

## Related Conf42 talks

- Shiva Kumar Chinnam on [Kubernetes for healthcare claims processing](https://www.conf42.com/Kube_Native_2024_Shiva_Kumar_Chinnam_healthcare_kubernetes_data_processing), also at Conf42 Kube Native 2024.
- Ram Meka on [AI in dialysis care](https://www.conf42.com/Kube_Native_2024_Ram_Meka_artificial_intelligence_dialysis_healthcare), same event.
- Suman Neela on [payor claims integration](https://www.conf42.com/Golang_2025_Suman_Neela_payor_claims_integration) at Conf42 Golang 2025.

[Watch Deepak Talasila's talk](https://www.conf42.com/Kube_Native_2024_Deepak_Talasila_ai_platforms_cost_transparency)

[Watch the talk on YouTube](https://youtu.be/XOqpQIsbwvM).

## Watch the talk

[Revolutionizing U.S. Healthcare with AI-Driven Platforms: A Kube-Native Approach to Cost Transparency and Affordability](https://www.conf42.com/Kube_Native_2024_Deepak_Talasila_ai_platforms_cost_transparency) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
