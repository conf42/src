# Insurance AI takes the broken window, humans take the pile-up

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/insurance-ai-fast-lane-human-judgment

In short: Balakrishna Sudabathula of Delta Dental at Conf42 SRE 2025 on splitting insurance work between AI automation and human adjusters, case by case.

The useful question about AI in insurance is not whether it works but which claims it should be allowed to decide. At Conf42 Site Reliability Engineering (SRE) 2025, Balakrishna Sudabathula, Expert Software Engineer at Delta Dental Insurance, laid out a working split: let the models clear the routine, high-volume cases in minutes, and route anything messy, contested or emotional to a person.

It is a business-facing overview rather than an engineering deep cut, and it is honest about that. Sudabathula opens by saying insurance is something everyone experiences, and that his goal is to show how much technology runs behind the scenes.

## A triage rule, not a replacement plan

The clearest idea in the talk is a triage boundary. A customer files a claim for a broken window: the system verifies the details and approves it within minutes. A multi-vehicle accident with a liability dispute: the system flags it for human review, and an adjuster makes the call.

That is the same shape SREs use for automated remediation. Automate the well-understood, low-blast-radius cases. Escalate the rest with context attached. The difference is that the "incident" here is someone's car, house or health, so the escalation path is also where empathy lives.

Sudabathula is explicit that the human side is not a temporary gap. Complex negotiations, legal disputes and situations where a customer has just had a major accident need a person, and he expects that to stay true.

## Where the models earn their keep

He walks through four areas where AI does the heavy lifting:

- **Underwriting and quotes.** Reading medical reports and risk factors to produce a premium quote in minutes instead of days.
- **Usage-based pricing.** Telematics in cars and fitness trackers feeding behaviour into pricing, so safe drivers and active customers can be priced differently.
- **Real-time risk alerts.** Weather data driving proactive warnings to customers ahead of floods or storms, and smart home security devices lowering theft risk.
- **Claims and fraud.** OCR on uploaded documents to extract data, network analysis to map relationships between claimants and providers and spot fraud rings, and language analysis to catch a story that changes between forms.

The fraud section is the most technical. Mapping claimant-provider graphs is a good reminder that many AI wins in insurance are really graph and pattern problems with a model on top.

## Read the numbers as directional

The talk quotes several improvement figures for claims speed, fraud detection, efficiency and market growth, attributed to "many companies" or to market reports. No single deployment is named, so treat them as the industry's pitch rather than Delta Dental's results. The structure of the argument holds up without them.

## Who should watch

Engineers joining an insurance or healthcare-payer team who want the business map before they touch the claims pipeline. Product people deciding where to put the human-review threshold. If you were hoping for model architectures or an SRE incident story, this one stays at the strategy level; pair it with something more hands-on below.

## Related Conf42 talks

- [AI-Powered Dental Claims Processing: Automating Efficiency, Compliance, and Fraud Detection](https://www.conf42.com/Large_Language_Models_LLMs_2025_Pravesh_Nikhare_dental_claims_fraud) by Pravesh Nikhare stays in dental insurance and gets closer to the pipeline.
- [Leveraging AI and ML with JavaScript: Transforming Claims Processing](https://www.conf42.com/JavaScript_2024_Praveen_Kumar_50_ai_claimsprocessing) by Praveen Kumar covers claims automation in life and annuities.
- [Driving Digital Transformation in Insurance with SAP and Machine Learning](https://www.conf42.com/Machine_Learning_2025_Satish_Puram_insurance_leadership_transformation) by Satish Puram takes the leadership view of the same shift.

[Watch Balakrishna Sudabathula's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Balakrishna_Sudabathula_harnessing_ai_human)

[Watch the talk on YouTube](https://youtu.be/xCmqQ0vLvU4).

## Watch the talk

[Harnessing AI and Human Expertise to Drive Operational Excellence in Insurance](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Balakrishna_Sudabathula_harnessing_ai_human) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
