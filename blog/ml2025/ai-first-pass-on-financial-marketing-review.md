# AI takes first pass on financial marketing review, humans finish

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/ai-first-pass-on-financial-marketing-review

In short: Vijayakumar Jayaseelan (Cognizant) at Conf42 Machine Learning 2025 on a dual-persona AI and human workflow for financial marketing compliance.

In a bank, a marketing email can spend longer with compliance than it took to write. At Conf42 Machine Learning 2025, [Vijayakumar Jayaseelan](https://www.conf42.com/Machine_Learning_2025_Vijayakumar_Jayaseelan_marketing_compliance_financial), Senior Manager and Principal Architect at Cognizant, argues for a split workflow where AI does the first compliance pass on marketing content and human reviewers make the final call.

Be warned: this is a numbers talk. Almost every slide is a statistic drawn from industry analyses and annual reports, and the delivery moves fast. The architecture is light; the argument is the business case.

## The bottleneck is the review queue

Financial marketing is regulated content. Every brochure, landing page and campaign email has to pass a review that checks claims, disclosures and wording against the rules. That review is slow, manual and expensive, and it scales with headcount.

The abstract frames the payoff in three numbers: review times cut by 73%, regulatory violations down 67%, and content production up 42%. In the talk, the most concrete version of the first one is the time to review a complex marketing piece, dropping from 32 hours to 8.5 hours.

## Two personas: an approver and a refiner

The idea worth taking away is what Vijayakumar calls the dual-persona approach. Instead of one AI system that either approves or rejects, the workflow has two roles:

- An **approver** agent assesses the initial content and flags compliance issues.
- A **refiner** stage, with human oversight, reworks the content and takes the final decision.

The machine handles volume and the routine checks. People focus on the complex scenarios where judgement and context matter. In his figures, AI handles roughly 73% of initial processing while human reviewers, doing final verification, keep accuracy high.

It's the same pattern that shows up in code review bots and fraud triage: let the model clear the obvious cases so humans spend their attention where it's actually needed.

## What the AI layer does

Three capabilities carry the system in the talk:

- **Natural language processing** that reads content and identifies likely violations. He cites 93% accuracy in identifying compliance issues against 76% for traditional manual review, with a lower false positive rate.
- **Intelligent version control** for every draft of every piece, with an audit trail regulators can follow.
- **Throughput** to run many compliance checks concurrently, with fast responses for standard checks.

The audit trail point is easy to skip and shouldn't be. In a regulated industry, being right is not enough; you have to show how you were right, for every version.

## The business case, as presented

The back half of the talk stacks up cost and ROI figures attributed to industry research: reductions in compliance operating costs, regulatory penalties, revision cycles and time to market, implementation costs recovered within months, and RegTech market growth forecasts. Treat these as the industry's own scorecard rather than results from a single deployment; the talk doesn't walk through one system end to end.

## Who should watch

Architects and product owners in financial services who are pitching AI-assisted compliance internally and want a vocabulary for the human-in-the-loop design, plus the stats their stakeholders will ask about. Engineers looking for model choices, prompts or a reference stack should pair it with something more hands-on.

## Related Conf42 talks

- [Pratik Patel on prompt engineering for AML](https://www.conf42.com/Prompt_Engineering_2026_Pratik_Patel_aml_compliance_workflows) gets into how you make compliance workflows reliable at the prompt level.
- [Sravan Yella on ethical AI in marketing](https://www.conf42.com/Incident_Management_2024_Sravan_Yella_45_ethical_marketing_innovation) covers the integrity side of AI-generated campaigns.
- [Naveen Gowda on AI-driven financial reconciliation](https://www.conf42.com/Large_Language_Models_LLMs_2025_Naveen_Gowda_financial_reconciliation_compliance) is another human-AI collaboration story from finance back offices.

[Watch Vijayakumar Jayaseelan's talk](https://www.conf42.com/Machine_Learning_2025_Vijayakumar_Jayaseelan_marketing_compliance_financial) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/c2hs517cJjI).

## Watch the talk

[Leveraging AI in Financial Marketing Compliance: Boosting Content Creation and Risk Management](https://www.conf42.com/Machine_Learning_2025_Vijayakumar_Jayaseelan_marketing_compliance_financial) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
