# Machine learning 101 starts with the business problem, not the model

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/ml-101-start-with-business-problem

In short: Rich Niemiec (Viscosity North America) at Conf42 DevSecOps 2023 on picking ML algorithms by business problem, from decision trees to RAG on Oracle

Most ML projects fail at the first question, not the last: nobody wrote down what they were trying to solve. Rich Niemiec, Chief Innovation Officer at Viscosity North America, spent his Conf42 DevSecOps 2023 talk on exactly that order of operations: business problem first, then the function, then the algorithm. The algorithms, explained in plain English, turn out to be the easy part.

Be clear about scope: this is a 101, and his abstract says outright that it is not for the experts. It is also a database person's tour, heavy on Oracle, with Twilight Zone episodes as the running gag.

## Problem, function, algorithm

His recipe for supervised learning is a three-step funnel. Name a specific business problem: not making more money, but finding which customers look like your best ones. Pick the function: classification, clustering, anomaly detection, regression, attribute importance, association rules, time series. Only then choose among the algorithms for that function. Train on about 60% of the data, test and score on the other 40%, compare algorithms, then run the winner against the big data.

The slides push for precise problem statements. Targeting the best customers is poorly defined; customers who spent $500 or more in the most recent 18 months is something a model can work with.

## A plain-English tour of the algorithms

This is the bulk of the talk and the most useful part for newcomers:

- **Decision trees**: a lawyer deciding whether to take a case, weighing the win, the loss and the costs. Niemiec uses one to predict who will buy a sports-logo credit card.
- **Random forest**: many decision trees, which smooths out the curvy line and keeps the model from fitting too closely.
- **Neural networks**: show it 1,000 cats and 1,000 dogs; the math under it is decades old, and backpropagation does the tuning. With deep learning, the model finds the features itself.
- **Anomaly detection**: what sits outside the sphere. Subtle-anomaly models are used in nuclear power plants, airliners and Oracle's Exadata hardware.
- **Clustering**: k-means by distance, and Oracle's O-Cluster by density.
- **Principal component analysis**: of 80 reasons a customer buys, maybe 20 matter. His aside on eigen (Dutch or German for your very own, so you go looking for your Eigen customer) is the best mnemonic in the talk.
- **Association rules**: the a priori algorithm and the classic bread, diapers and milk market basket.

His point is not that you should implement these. It is that the code is short. Attribute importance for "who buys insurance" is a few lines of SQL against a table, and Oracle's AutoML tried every classification algorithm and generated a Python notebook in about four minutes for work that took him days.

## The DBA is most of the ML job

One claim stands out for this audience. Data science is about 20% of an ML project, Niemiec argued; the rest is finding the right data, cleansing it and checking it for bias, which is DBA and developer work. "So we're moving from predictive to prescriptive right now," Rich Niemiec said at Conf42 DevSecOps 2023: the CFO doesn't want last quarter's numbers, but what to do to hit next quarter's.

## From transformers to RAG

The last third covers generative AI. He traces it to the "Attention Is All You Need" transformer paper from Google Brain and one of its authors, Aidan Gomez, who went on to start Cohere. Oracle partnered with Cohere instead of building its own LLM, and added a vector database so you can query by image or document alongside JSON, graph, spatial and relational data. On hallucinations, the answer he shows is retrieval augmented generation over a company's own protected data.

There is a handful of figures along the way: ChatGPT reached 100 million users in two months, against 70 months for Uber, 30 for Instagram and nine for TikTok. APEX, Oracle's low-code tool, has around 2 million apps with about 3,000 built a day, according to him, and now generates SQL from plain English prompts.

## Who should watch?

Developers and DBAs who want the vocabulary of ML before their first project, and managers who need to tell classification from clustering in a meeting. If you already ship models, skip it; if you run Oracle, there is a lot here for you.

## Related Conf42 talks

- Tomas Fernandez on [technical writing in the age of AI](https://www.conf42.com/DevSecOps_2023_Tomas_Fernandez_technical_writing_ai_career_path), also at Conf42 DevSecOps 2023.
- Anmol Agarwal's [beginner's guide to adversarial ML](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial) at Conf42 Machine Learning 2024.
- Eugene Neelou on [MLSecOps for Software 2.0](https://www.conf42.com/DevSecOps_2022_Eugene_Neelou_ai_introducing_mlsecops_for_software_20) at Conf42 DevSecOps 2022.

[Watch Rich Niemiec's talk](https://www.conf42.com/DevSecOps_2023_Rich_Niemiec_ai_machine_learning_101)

[Watch the talk on YouTube](https://youtu.be/AbEoMu7piQ4).

## Watch the talk

[Understand & Where to use AI & Machine Learning 101](https://www.conf42.com/DevSecOps_2023_Rich_Niemiec_ai_machine_learning_101) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
