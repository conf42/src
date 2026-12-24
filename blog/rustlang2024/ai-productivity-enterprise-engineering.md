# What AI actually bought enterprise engineering: five numbers

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/ai-productivity-enterprise-engineering

In short: Vinay Puri (Amazon) at Conf42 Rustlang 2024 on AI in enterprise engineering: 35% less manual data entry cost, 25% better forecasts, and the hurdles to expect.

How much does AI really move the needle in an enterprise engineering organisation? At Conf42 Rustlang 2024, Vinay Puri of Amazon gives a short, survey-style answer built on a handful of case-study figures: 35% less manual data entry cost, a 25% better forecast, half the processing time on routine tasks. It is a general AI talk, not a Rust talk, so go in expecting a map of the territory rather than a close look at one system.

The case studies are anonymous ("a company", "a retailer"), and the numbers are the speaker's own, so treat them as illustrations of scale, not benchmarks. One more honest note: the abstract advertises 40% lower operational costs and 30% better decision accuracy, while the talk itself quotes different figures. This post sticks to what he said on the recording.

## Where AI pays off first: the boring repetitive work

His starting claim is that AI has gone from theory to routine tooling: "AI has transitioned from a theoretical concept to practically pretty much indispensable tool in an enterprise engineering". The first application he picks is automation of repetitive work such as data entry, scheduling and report generation, using machine learning models and robotic process automation (RPA) that mimic what a person does in a piece of software.

His example is invoice processing. The case study he describes combined a convolutional neural network for image recognition with NLP to turn the image into text data, and, in his words, "had demonstrated thirty-five percent in reduction in manual data entry cost after implementing AI-driven solution."

## Forecasting and personalisation

For decision-making he walks through the predictive analytics toolbox: regression analysis, time series forecasting and classification. His headline figure here: "Companies that implemented a predictive analytics solution that utilize a recurrent neural network for time series forecasting, leading to a twenty-five percent improvement in forecast accuracy."

He is also, by his own description, a big proponent of personalised customer experience. The mechanism he names is the recommendation engine, built on collaborative filtering and content-based filtering, and he describes a retailer that combined collaborative filtering with deep learning models in a hybrid system.

Two more case studies close the section. One company cut processing time for routine tasks by fifty percent with an AI-powered enterprise resource planning system that optimised workflows and allocated resources. Another saw a thirty-five percent improvement in overall operational efficiency by applying AI to the supply chain: inventory levels, demand prediction and real-time logistics.

## The hurdles he lists, and the fixes he pairs with them

This is the part most useful to an engineering lead, because each problem comes with a named technique:

- **Bias.** Fairness-aware machine learning such as adversarial debiasing, plus explainable AI so decisions can be inspected.
- **Data privacy.** A data governance framework with encryption (he names AES 256), anonymisation and access controls, and secure multi-party computation so you can compute on encrypted data.
- **Skills.** Continuous learning programmes, including hands-on training with frameworks like PyTorch and TensorFlow.
- **Change management.** Structured transition plans that anticipate disruption and support the people affected.

He ties privacy to regulation in Europe and the United States, without going into specifics.

## What he expects by 2030

The outlook is modest in number and bold in adjectives. He projects AI-driven productivity growth "by as much as two percent per year" through 2030, with deep learning, reinforcement learning and quantum computing as the areas to watch, and he suggests quantum AI could process complex data sets at unprecedented speeds. Treat the quantum part as speculation: it is the least supported claim of the talk.

## Who should watch

Watch it if you are building the business case for an automation or forecasting project and want a checklist of what to budget for beyond the model: governance, training and change management. It is also a reasonable first talk for someone who needs the vocabulary (RPA, CNN, RNN, collaborative filtering) in one place.

Skip it if you want architecture, evaluation methods or code. There are no demos, no named products and no Rust.

Related Conf42 talks at the same event: [Enhancing Gen-AI with Rust: Leveraging Safety and Performance for Scalable AI Systems](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) by Karan Khanna of Coupang, and [Navigating Generative AI and Its Risks: Leveraging Rust for Secure Content Creation](https://www.conf42.com/Rustlang_2024_Raj_Kollimarla_generative_secure_creation_ai) by Raj Kollimarla of Block.

[Watch Vinay Puri's talk](https://www.conf42.com/Rustlang_2024_Vinay_Puri_ai_enhancements_productivity_enterprise) from [Conf42 Rustlang 2024](https://www.conf42.com/rustlang2024).

[Watch the talk on YouTube](https://youtu.be/Zm-UQU7kV4s).

## Watch the talk

[AI-Driven Productivity Enhancements in Enterprise Engineering: Transformative Impacts and Future Outlook](https://www.conf42.com/Rustlang_2024_Vinay_Puri_ai_enhancements_productivity_enterprise) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
