# A healthcare chatbot has to show its reasoning to the doctor

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/devsecops2024/healthcare-chatbots-must-show-their-reasoning

In short: Abhishek Vajpayee (Metropolis Technologies) and Rathish Mohan (Lore | Contagious Health) at Conf42 DevSecOps 2024 on explainable healthcare chatbots

A chatbot that reminds a diabetic patient to check their blood sugar is useful; one that recommends a treatment nobody can audit is a liability. At Conf42 DevSecOps 2024, Abhishek Vajpayee, Senior Analytics Engineer and Product Owner at Metropolis Technologies, and Rathish Mohan, Senior Applied ML Scientist at Lore | Contagious Health, make the case that healthcare chatbots need explainable AI (XAI) built in, and sketch the data platform and ethical guardrails underneath.

It's a short overview talk, around ten minutes, that covers the whole stack at a high level. No benchmarks or production numbers; the value is in the map.

## What do chatbots actually fix in healthcare?

Rathish opens with access. Traditional care is bounded by office hours, staff shortages and geography; a chatbot is available around the clock, can triage symptoms and either guide patients or escalate. For chronic conditions it can monitor and remind, and his example is the glucose spike: the bot nudges the patient and makes sure the signal is captured for treatment.

Generative AI adds two things. It turns medical jargon into language a patient can follow, and it retains context, so you don't repeat your history to every new interface the way you repeat it to every new doctor. Over time, deep learning, reinforcement learning and knowledge graphs let the bot refine its answers and link medical data together.

## Why isn't a good answer enough?

This is the core of the talk. Rathish Mohan said at Conf42 DevSecOps 2024, "In healthcare, blind trust in AI isn't enough." Patients need to know they're talking to an AI and why a recommendation was made. Clinicians need to verify the logic before they act on it. Regulators and institutions need decision-making transparency, and an explanation layer gives you an audit trail of what the bot did and why, plus a way to spot bias or errors in its reasoning.

## Which XAI methods fit?

The speakers split the methods into two families:

- **Model-agnostic:** LIME approximates a single response with a simpler model, SHAP gives each input feature an importance value, and counterfactuals answer the what-if question of which input change would flip the output.
- **Model-specific:** decision trees and feature importance analysis, familiar to anyone with an ML background, plus layer-wise relevance propagation for convolutional and other neural networks.

The practical takeaway is that the explanation has to be something you can hand to the healthcare professional providing care, not just a chart for the data science team.

## What sits underneath the chatbot?

Abhishek covers the data engineering. Patient records, IoT devices such as wearables and medical knowledge graphs feed ETL pipelines into data lakes (structured and unstructured data: medical images, patient notes, device readings) and data warehouses for fast querying. Batch jobs handle daily updates for consistency, while real-time streaming lets the bot react to events such as an abnormal heart rate. That data trains the models, and the chatbot ships through mobile and web apps.

## Where are the ethical lines?

Secure storage and transmission, informed consent, training on diverse datasets to avoid unsafe biased recommendations, and keeping clinicians in charge. Abhishek put the last one plainly at Conf42 DevSecOps 2024: "AI should complement, not replace, human healthcare providers." The closing challenges are the unglamorous ones: technical reliability, operational training, clear privacy and consent rules, strict HIPAA compliance, and clinical validation before broad adoption.

## Who should watch

Engineers and product people starting on a healthcare chatbot who want a checklist of what the system needs beyond the model. If you already know LIME and SHAP, the data architecture and ethics sections are the parts to watch.

## Related Conf42 talks

- Shradha Kohli on [explainable AI and chatbot trust](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust), from the same event, with user-study numbers.
- Swapna Chimanchodkar on [clinical healthcare AI](https://www.conf42.com/DevOps_2026_Swapna_Chimanchodkar_clinical_healthcare_ai) at Conf42 DevOps 2026.
- Santhosh Kumar Rai on [data engineering for precision healthcare](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision) at Conf42 Cloud Native 2025.

[Watch Abhishek Vajpayee and Rathish Mohan's talk](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency)

[Watch the talk on YouTube](https://youtu.be/sJePgiU7ecI).

## Watch the talk

[Enhancing Healthcare Chatbot Transparency with Explainable AI (XAI): Addressing Security and Ethical Challenges](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
