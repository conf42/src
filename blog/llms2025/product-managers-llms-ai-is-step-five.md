# For product managers, AI is step five, not step one

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/product-managers-llms-ai-is-step-five

In short: Waqas Khan of Kwalee at Conf42 LLMs 2025 on using LLMs for market research, feedback analysis and feature prioritisation, after the problem is defined.

Waqas Khan, Lead Product at the games developer and publisher Kwalee, has a rule for product managers adopting LLMs: AI is not step one. In his Conf42 Large Language Models 2025 talk he places it at step five or six, after the problem is properly defined, and spends most of the session on where LLMs earn their keep once you get there: market research, customer feedback, feature prioritisation, A/B test interpretation and reporting.

Khan is upfront that he is still learning this himself and testing it inside his own company. That makes this a practitioner's field notes rather than a framework, and a short one at that.

## Data-driven means knowing which touchpoint moves the KPI

Before LLMs enter the picture, Khan defines data-driven product management in concrete terms. Pick the KPI a feature is meant to move (retention, conversion, engagement, revenue, orders), instrument the customer touchpoints that affect it, and use that data both for roadmap planning and after launch. LLMs, in his framing, are a way to bring much larger datasets to that loop, including a rough sense of how users might respond to a feature before it ships.

## Five places an LLM helps a PM

He walks through the use cases one by one. Market research and trend analysis: a PM working alone might map 50 competitors, while an LLM can scan competitor updates, industry reports and news. Customer feedback analysis: sentiment and recurring-issue detection across a user base far too large to read by hand. Feature prioritisation: putting data in front of the room when the CEO, COO and business analysts all have opinions about what ships next. A/B testing: automating interpretation of results, combined with historical data. Reporting: executive summaries and dashboards generated rather than assembled.

The feature prioritisation point is the most honest one in the talk. Every PM knows the loudest voice often wins; Khan's pitch is that data is the only thing that reliably outshouts a C-level hunch.

## Start with ChatGPT, not a custom model

On tooling he names OpenAI's GPT models, Google Bard, Claude and Hugging Face Transformers, and mentions custom LLM integration as the resource-heavy option. His advice is to start simple: try ChatGPT on prioritisation, see how it behaves with your data, and only then move on to predictive analysis and test interpretation.

## Garbage in, biased roadmap out

The challenges section is where the talk earns its place. Validate data quality and sources, or you are planning to fail. Make sure someone (an analyst, a data engineer, a data scientist) can explain what the data means, and let them cut the garbage before it reaches a stakeholder slide. Watch the cost; don't jump on the bandwagon if your current data already answers your questions. Have legal check where training data came from.

His best-practice list starts with problem definition, and his example sticks: "customers are not logging in" is an outcome, not a problem. He also insists AI should be treated as an assistant that suggests, not something that makes product decisions on its own.

## Who should watch

Product managers early in adopting LLMs who want a checklist of use cases and pitfalls. Engineers looking for implementation detail won't find architecture or code here; this is about the PM's workflow.

## Related Conf42 talks

- [A Product Manager's Take on the AI-fication in the World of Fintech](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification) by Adhikar Babu at Conf42 Machine Learning 2024.
- [LLM Agents as Co Pilots for Scalable Decision Systems in Production Environments](https://www.conf42.com/Large_Language_Models_LLMs_2026_Mazdul_Choudhury_copilots_decision_agents) by Mazdul Choudhury at Conf42 Large Language Models 2026.
- [Leveraging NLP for Enhanced Incident Management: Sentiment Analysis and Language Generation](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language) by Vishal Khadake at Conf42 Incident Management 2024.

[Watch Waqas Khan's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waqas_Khan_data_decision_development) or the [YouTube recording](https://youtu.be/UwBfp9W2u6c).

## Watch the talk

[Leveraging LLMs for Data-Driven Decision Making in Product Development](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waqas_Khan_data_decision_development) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
