# An enterprise AI tour, and why the loan model ran in shadow mode

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/enterprise-ai-tour-shadow-mode-loans

In short: Balakrishna Sudabathula of Delta Dental Ins. maps enterprise AI at Conf42 Machine Learning 2025, from pipelines and decision support to chatbots and risks.

The most useful story in this talk is about a model that never went live on schedule. At Conf42 Machine Learning 2025, Balakrishna Sudabathula, Expert Software Engineer at Delta Dental Ins., walks through how enterprises wire AI into daily operations, and his best example is a lender that tested a loan-approval model in shadow mode, found it scoring recent immigrants lower, paused it and fixed it before launch. That is the whole argument for decision support with a human in the loop, told in one anecdote.

This is a broad, beginner-friendly tour rather than a build log. If you want one map of where AI shows up in a company (HR, finance, operations, support) and the plumbing it needs, it does that job in about half an hour.

## AI needs a body, not just a brain

Sudabathula compares an AI system to a car: the model is not much use without an engine, fuel and a driver. His reference architecture has five parts. Data ingestion pulls from websites, sensors and forms. Processing modules find patterns and make predictions. An analytics layer turns results into scores and charts. Integration pushes those results into apps and dashboards. Presentation is where a person sees the warning, recommendation or report.

His bank example runs every transaction through that chain: the fraud model flags something odd and an analyst gets the alert straight away. Nothing exotic, which is the point. Most enterprise AI value sits in the boring connective tissue.

## From helper to decision partner

The middle of the talk covers what he calls decision intelligence. In a hospital, a system reads symptoms, test results and history and suggests diagnoses, while doctors still make the call. In retail, it tells managers what is running low and when to restock. A good decision system, in his framing, combines four inputs: rules you must follow, historical and live data, the models, and feedback from humans.

The HR and finance examples are where the time savings show up. He describes one company cutting its hiring cycle from 30 days to eight with AI resume screening that also checks for bias, and a bank whose compliance-document review went from three weeks for a team to two days.

## Real time is an integration problem

Sudabathula lists four integration patterns: real-time streaming with tools like Kafka, event-driven systems that react when a user logs in, streaming analytics that work on data as it arrives, and hybrid setups where some models score live while others retrain overnight. The aviation example sticks: engine data checked mid-flight so the ground team hears about an anomaly before the plane lands.

He also breaks a support chatbot into its layers (interface, natural language understanding, a dialogue manager that remembers context, backend connections to real systems, and logging and security), with a telecom bot in four languages handling 68% of customer requests without a human.

## The risks are the usual suspects, done properly

The challenges list is familiar but honest: personal data under GDPR and HIPAA, model drift as the world changes, scaling from 10 users to 10,000, biased training data, and knowing when a human must make the final call. The infrastructure answer is equally standard: Airflow and Kubeflow pipelines, CI/CD for models, edge models (a drone that spots pipeline cracks on the device itself), feature stores and human review.

He closes on AutoML and explainable AI, with a bank using SHAP to show customers why a credit application was approved or denied. Explaining the "no" is cheaper than handling the complaint.

## Who should watch

Engineers and managers new to enterprise AI who want the whole picture on one page, and anyone writing an internal pitch who needs a clean architecture diagram plus examples. If you already run feature stores and shadow deployments in production, you'll know most of this; skip to the risks section for a tidy checklist.

## Related Conf42 talks

- Waqas Khan of Kwalee on [using LLMs for data-driven product decisions](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waqas_Khan_data_decision_development).
- Mazdul Choudhury of Walmart on [LLM agents as co-pilots for decision systems in production](https://www.conf42.com/Large_Language_Models_LLMs_2026_Mazdul_Choudhury_copilots_decision_agents).
- Saideepak Kandibanda of DISH Network on [explainable and federated AI in DevOps](https://www.conf42.com/DevOps_2026_Saideepak_Kandibanda_trust_explainability_regulation).

[Watch Balakrishna Sudabathula's talk](https://www.conf42.com/Machine_Learning_2025_Balakrishna_Sudabathula_automation_operations_decision)

[Watch the talk on YouTube](https://youtu.be/pALyUpBuoy0).

## Watch the talk

[AI-Driven Transformation: Revolutionizing Operations with Intelligent Automation & Decision Support](https://www.conf42.com/Machine_Learning_2025_Balakrishna_Sudabathula_automation_operations_decision) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
