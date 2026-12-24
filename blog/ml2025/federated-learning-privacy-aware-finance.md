# In finance, privacy-aware AI sends the model to the data

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/federated-learning-privacy-aware-finance

In short: Raghavender Puchhakayala of JPMorgan Chase explains federated learning and differential privacy for banking, wealth and insurance at Conf42 Machine Learning 2025.

Two banks want a better fraud model, and neither is allowed to show the other a single customer transaction. At Conf42 Machine Learning 2025, Raghavender Puchhakayala of JPMorgan Chase, a senior IEEE member who leads AI-driven analytics with more than a decade in banking data warehousing and BI, explains the toolkit that makes that possible: federated learning, differential privacy and secure multi-party computation. His thesis is that privacy and model performance don't have to be a trade-off in regulated finance.

It's a strategy-level talk aimed at people who build and approve analytics in banks, wealth managers and insurers. It explains the techniques clearly without getting into the maths.

## Why the old pipeline stops working

Puchhakayala traces analytics in finance from basic reporting to predictive and prescriptive models, and now to what he calls responsible AI. Regulations like GDPR and India's DPDP Act force institutions to be intentional about how data is used, customers want personalisation without giving up privacy, and models can no longer be black boxes. Copying every dataset into one lake is getting harder to defend.

## Three techniques, one toolkit

The core of the talk is a clean explanation of three methods.

**Federated learning** trains a model across many data sources without moving the data. In his words, "The model travels to the data, not vice versa." Sensitive records stay where they live.

**Differential privacy** adds mathematical guarantees that individuals can't be identified even in aggregate results, which is stronger than a procedural promise.

**Secure multi-party computation** lets departments or institutions compute together without revealing their inputs. That's the two-banks fraud model from the opening.

Together they cover both the technical and the compliance requirements, which is the combination regulated teams need.

## Where it lands in finance

In banking, he points to credit risk models trained across global branches, fraud detection that learns patterns across payment channels while staying within compliance boundaries, and anti-money-laundering monitoring with fewer false positives, so fewer legitimate transactions get flagged for review. In wealth management, federated training across client segments supports personalised portfolio advice without centralising anyone's life goals or risk tolerance. In insurance, which mixes health, property and behavioural data under rules like Solvency II, privacy-preserving models help with pricing and with catching false claims.

## The research behind it

He also references a paper he co-authored, accepted for publication by IEEE: an AI-driven scheduling framework for cloud ETL that uses LSTM networks to predict workloads and isolation forests to detect anomalies. Tested on AWS, Azure and Google Cloud with real workload traces, it cut cloud infrastructure cost by up to 40% with better autoscaling. The next phase of that research extends it with federated learning for compliance-heavy financial workloads.

## How to start

The obstacles are organisational as much as technical: inconsistent data quality, silos, legacy systems and strict compliance. His advice is to set up governance before writing any code, defining roles and escalation paths. The tooling has matured: major clouds support federated learning alongside confidential computing, and open-source differential privacy libraries come from Google, IBM and OpenMined.

The starting plan is concrete. Pilot one federated use case where privacy matters (fraud detection is his pick), staff it with analytics, legal and IT together, define success as regulatory alignment and risk reduction as well as accuracy, and build a centre of excellence to capture what you learn.

## Who should watch

Data and ML leads in banks and insurers, compliance-minded architects, and anyone who has had a promising model blocked by a data-sharing rule. Practitioners who've already shipped federated training won't find implementation detail here.

## Related Conf42 talks

- Pratik Thantharate of Paycor on [the privacy risks of data-hungry language models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry).
- Ravindra Rajasekhar Kavuru of Expedia Group on [compliance by construction for privacy-resilient credit apps](https://www.conf42.com/Large_Language_Models_LLMs_2026_Ravindra_Rajasekhar_Kavuru_privacy_compliance_credit).
- Swamy Biru of JPMorganChase on [securing AI-driven financial operations with RAG and agents](https://www.conf42.com/DevSecOps_2025_Swamy_Biru_finance_rag_ai).

[Watch Raghavender Puchhakayala's talk](https://www.conf42.com/Machine_Learning_2025_Raghavender_Puchhakayala_analytics_predictive_networks)

[Watch the talk on YouTube](https://youtu.be/BiB8Yk4zjW4).

## Watch the talk

[Privacy-Aware AI: Advancing Predictive Analytics in Financial Services](https://www.conf42.com/Machine_Learning_2025_Raghavender_Puchhakayala_analytics_predictive_networks) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
