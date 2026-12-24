# Generative AI does the chores; data scientists still make the calls

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/ibm-data-scientists-on-genai-at-work

In short: IBM's Omer Ali Omer and Syeda Narmeen at Conf42 LLMs 2025 on synthetic personas, augmented images and contract clauses, and where humans stayed in charge.

Will generative AI replace data scientists? At Conf42 Large Language Models 2025, Omer Ali Omer, a platform engineer, and Syeda Narmeen, a data scientist, both in IBM's client engineering team, answered with four client projects rather than a forecast. In each one, the model took over a tedious step and a person still had to pick the model, check the output or overrule the suggestion.

## From predicting to generating

Omer opens with the workflow shift. The classic data science lifecycle runs business understanding, data mining and cleaning, feature engineering, predictive modelling, visualisation, all centred on structured data. The generative version keeps business understanding but frames problems as generation. Prompt engineering takes the slot of feature engineering, context and embeddings replace labelled datasets, fine-tuning adapts models to a domain, and evaluation means judging generated content for coherence, correctness and ethics.

He doesn't wave away the anxiety. Models now produce in minutes insights that took days, companies swap custom classifiers and sentiment models for general ones, and data cleaning and feature engineering keep getting automated. That's the case for worry, stated fairly, before Narmeen makes the case against it.

## Four projects, four places a human mattered

**Synthetic focus groups.** A finance client's marketing team struggled to recruit focus groups and had to rerun each strategy with several groups. The team used an IBM Granite model fed with real customer data to generate customer personas (the sample is a 28-year-old single mother working as a teaching assistant). Data scientists chose the model and then validated that the personas resembled real customers, so the client could test bolder strategies against simulated groups.

**Not enough images.** A heavy-machinery client wanted to use site lifts more efficiently and keep personnel safe, but the site photos weren't enough to train on. The team augmented them in IBM Maximo Visual Inspection, with data scientists choosing which augmentations made sense, then combined the new images with sensor data to simulate scenarios, flag risks and find a more efficient way to run the lifts.

**Learning a domain fast.** On a telecom project predicting cell tower congestion, Narmeen used a model to explain unfamiliar terms (QoS among them), summarise the client's congestion formula and do first-pass analysis. When it suggested a KPI, successful handshakes, that the supplied data couldn't support, she overruled it. The model got her to competent quickly; it didn't get to decide.

**Contract clauses.** A company wanted generated clauses on top of its contract templates, adding or dropping items such as an indemnity clause per client. The first outputs were too wordy and added information nobody asked for, and the fix was data scientists iterating on prompts across the project. Anyone who has asked a model for "a short clause" knows the feeling.

## What's next, and what to do about it

Omer closes on three trends: multimodal models for specific use cases (watsonx hosting models that read text and images, used on medical reports), reinforcement learning as a feedback loop for generative models, and open-source AI widening access. The call to action is plain: work with the tools, and keep investing in your own skills.

## Who should watch

Data scientists and team leads wondering what the job looks like with a model in the loop. It's a practitioner's overview with concrete project stories, not a technical deep cut; engineers after architecture details will want something else.

## Related Conf42 talks

- [Tips and tricks for data science projects with Python](https://www.conf42.com/Python_2023_Jose_Manuel_Ortega_tips_tricks_data_science_projects) by Jose Manuel Ortega at Conf42 Python 2023.
- [Designing Data Science Careers Through A/B Testing and Experimentation Mastery](https://www.conf42.com/Prompt_Engineering_2025_Bhavana_Reddy_Chadagonda_science_testing_experimentation) by Bhavana Reddy Chadagonda at Conf42 Prompt Engineering 2025.
- [Reading is the New Writing: Why the AI Era Demands Absolute Mastery of the Basics](https://www.conf42.com/Large_Language_Models_LLMs_2026_Petras_Bazdaras_reading_new_writing) by Petras Bazdaras at Conf42 LLMs 2026.

[Watch Omer Ali Omer and Syeda Narmeen's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Omer_Ali_Omer_Syeda_Narmeen_science_evolution_practical)

[Watch the talk on YouTube](https://youtu.be/aDRS_2oIj9A).

## Watch the talk

[Beyond Hype: The Practical Evolution of Data Science with Generative AI](https://www.conf42.com/Large_Language_Models_LLMs_2025_Omer_Ali_Omer_Syeda_Narmeen_science_evolution_practical) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
