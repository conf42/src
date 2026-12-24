# Why most AI models never reach production in finance

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/ai-income-verification-loan-documents

In short: Jitender Jain, ex-Capital One, at Conf42 LLMs 2025 on AI in financial services and a six-step document pipeline for loan income verification.

Jitender Jain, a former Principal Software Engineer at Capital One with 17 years in financial technology, opened with a striking statistic in his Conf42 Large Language Models 2025 talk: by the industry figures he cites, only about one in five AI models actually gets deployed to production. His reading is that the blockers are mostly not about model quality. Resistance from decision makers and integration with existing systems account for more of the failures than weak performance does.

From there the talk covers where AI pays off in financial services, a case study on automating income verification for loans, and the practices that get projects past the pilot stage. Jain notes the opinions are his own, not his employer's.

## Leadership buy-in beats model accuracy

The breakdown he shows splits the reasons models stall into three groups: decision makers resisting changes to existing operations, technical integration problems, and model performance that isn't strong enough. The lesson he draws is that polished demos don't survive contact with an organisation unless leadership is on board and the integration work is planned.

## Where AI earns its place in banking

Jain walks through a set of use cases. Object detection, with YOLO models for autonomous vehicles and shelf monitoring in retail, serves as the cross-industry example. In financial services, document processing is the big one: loan applications with complex forms and supporting materials, invoices and receipts, and KYC document verification across formats and legal frameworks. Then fraud detection through anomaly detection and real-time transaction monitoring, which should improve security while cutting false positives. Customer service bots and automated fraud alerts, personalisation from dynamic pricing to loan terms tailored to individual risk profiles, and investment management round out the list.

## The case study: income verification

Income verification is the foundation of responsible lending: for the lender it is risk management and compliance, for the customer it determines what they can borrow and on what terms. The manual process causes three problems Jain keeps returning to: errors when humans misread documents, delays that frustrate customers and push up abandonment, and inefficiency that costs institutions heavily.

The objective is to automate verification with AI-augmented document processing without removing humans entirely. The pipeline has six stages: capture the documents, classify the document type, extract the information, enrich the extracted data, review and validate with a human where needed, and pass verified data to downstream consumers. Humans handle exceptions and complex cases; the machine handles the repetitive reading.

It's the kind of pipeline that sounds obvious once drawn, which is usually a sign someone has built it more than once.

## Four practices for getting past the pilot

His best practices are pragmatic. Identify problems where AI clearly adds value: repetitive tasks, decision support, large data volumes. Plan and budget for data, infrastructure, talent and ongoing model maintenance, with security, compliance and ethics included from the start. Choose the model to fit the job; some problems need a decision tree, not deep learning. And use the ML SDKs and APIs from AWS, Google and Microsoft instead of building everything in-house.

He ends on the considerations that never go away in finance: data privacy, ethics, regulation, and organisational change, which he calls often harder than the technology.

## Who should watch

Engineers and technical leads in banks and fintechs planning an AI document-processing project, and anyone who needs to explain to leadership why a good model isn't enough. It is an overview with one worked example, not a code walkthrough.

## Related Conf42 talks

- [Transforming Borrower Engagement with a Mobile-First Loan Application Platform](https://www.conf42.com/Cloud_Native_2025_Ravi_Chandra_Chinta_loans_engagement_mobilefirst) by Ravi Chandra Chinta at Conf42 Cloud Native 2025.
- [Designing Compliant Digital Onboarding: Cloud-Native Architectures for Trustworthy, Audit-Ready Financial Services](https://www.conf42.com/Cloud_Native_2026_Manasa_Uppula_data_streaming_realtime) by Manasa Uppula at Conf42 Cloud Native 2026.
- [Cloud-Native Enterprise Architecture for Financial Risk Governance](https://www.conf42.com/Kube_Native_2025_Sreenivasulu_Gajula_fraud_governance_finance) by Sreenivasulu Gajula at Conf42 Kube Native 2025.

[Watch Jitender Jain's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jitender_Jain_strategic_asset_advantage) or the [YouTube recording](https://youtu.be/wPoS3mWD6fo).

## Watch the talk

[AI as a Strategic Asset: Building Competitive Advantage in Financial Services and Enterprises](https://www.conf42.com/Large_Language_Models_LLMs_2025_Jitender_Jain_strategic_asset_advantage) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
