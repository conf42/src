# AI in insurance, from underwriting to fraud, and the legacy in between

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/ai-across-insurance-underwriting-claims-fraud

In short: Bhaskara Beeraka of American Family Insurance at Conf42 Cloud Native 2025 surveys AI in underwriting, claims and fraud, and the legacy data hurdles.

Insurance runs on paperwork, risk models and a lot of old systems, which makes it a natural target for machine learning and a hard place to deploy it. At Conf42 Cloud Native 2025, [Bhaskara Beeraka](https://www.conf42.com/Cloud_Native_2025_Bhaskara_Beeraka_insurance_innovation_insights), Senior Developer at American Family Insurance, gave a survey of AI across the insurance value chain (underwriting, claims, fraud and analytics) and of the data and integration problems that stand in the way.

Scope note up front: this is a slide-driven overview, around thirteen minutes, heavy on headline percentages and light on how they were measured. Treat it as a map of where AI lands in an insurer, not as a case study.

## Underwriting: more signals per application

Beeraka's first stop is underwriting, which he calls one of the key modules of any insurer. The pitch is that machine learning models, he mentions neural networks and gradient boosting, can weigh a far wider set of inputs per application than a human underwriter: structured and unstructured data, medical records, credit histories, IoT sensor data. Natural language processing pulls the relevant fields out of documents, and parallel processing evaluates several applications at once. The outcome he describes is faster policy issuance, fewer human errors and more precise pricing.

## Claims: settlement time is the metric customers feel

For claims, the headline he gives is average settlement time falling from 30 days to 4.5 days with predictive analytics that check a claim against policy terms, history and risk factors. Computer vision does the damage assessment from photos and video, with assessment time quoted as dropping from 48 hours to 2.4 hours. He ties faster settlement and real-time status updates to customer satisfaction and renewals, which is the business case any claims team will recognise.

## Fraud: throughput and false positives

On fraud detection he describes a parallel-processing architecture analysing around 125,000 transactions per second with neural networks that adapt to new fraud tactics, and stresses the number that matters most to customers: false positives, quoted at 0.05%. The design idea underneath, feature engineering plus ensemble learning to keep legitimate transactions flowing, is sound regardless of the exact figure.

The talk doesn't say which of these numbers come from American Family Insurance, from vendors or from industry studies, so keep the shapes and check the figures before quoting them in your own deck.

## The hard part is the data and the mainframe

The more transferable section is the challenges. Legacy systems create data silos that keep customer information spread across departments, poor data quality and inconsistent formats lead models to misclassify risk, and security requirements demand strong encryption and access control because breaches in insurance are expensive.

His integration recipe is pragmatic: modern APIs as a secure gateway between traditional systems and AI applications, microservices to break integrations into components you can update independently, and middleware as a translator between legacy databases and new platforms. For processing he names Apache Spark for in-memory computation, Kafka for streaming between systems and Hadoop.

## Explainability is a regulatory requirement, not a nice-to-have

He closes on explainable AI: turning model decisions into step-by-step reasoning that customers and regulators can read, with audit trails documenting every factor behind an automated underwriting or claims decision. In a regulated industry this is the part that decides whether a model ships at all, and he links clear, jargon-free explanations to fewer disputes.

## Who should watch

Engineers and architects new to insurance who want a tour of where AI shows up, and teams preparing an internal case for modernising claims or fraud. ML practitioners looking for model details, evaluation methods or a production post-mortem won't find them here.

## Related Conf42 talks

- [AI-Driven Insurance Operations: MLOps Strategies](https://www.conf42.com/MLOps_2025_Sameer_Joshi_ai_driven_insurance) by Sameer Joshi at Conf42 MLOps 2025.
- [AI-Powered Dental Claims Processing: Automating Efficiency, Compliance, and Fraud Detection](https://www.conf42.com/Large_Language_Models_LLMs_2025_Pravesh_Nikhare_dental_claims_fraud) by Pravesh Nikhare at Conf42 Large Language Models 2025.
- [AI-Driven Fraud Detection & Personalization in Scalable Go Fintech Systems](https://www.conf42.com/Golang_2026_Sridhar_Muthineni_driven_fraud_detection) by Sridhar Muthineni at Conf42 Golang 2026.

[Watch Bhaskara Beeraka's talk](https://www.conf42.com/Cloud_Native_2025_Bhaskara_Beeraka_insurance_innovation_insights) or the [YouTube recording](https://youtu.be/O02Rexb5DDY).

## Watch the talk

[Transforming Insurance Through AI: Advanced Applications, Data-Driven Insights, and Technical Challenges](https://www.conf42.com/Cloud_Native_2025_Bhaskara_Beeraka_insurance_innovation_insights) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
