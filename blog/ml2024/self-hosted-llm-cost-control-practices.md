# Self-hosting an LLM means the model is a fifth of the work

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/self-hosted-llm-cost-control-practices

In short: Joshua Arvin Lat (NuWorks Interactive Labs) and Sophie Soliven (edamama) at Conf42 Machine Learning 2024 on running self-hosted LLMs without surprises

Calling a paid LLM API takes a credit card and a hello world; running your own open-source model takes a server bill from day one and everything around it. At Conf42 Machine Learning 2024, Joshua Arvin Lat, CTO of NuWorks Interactive Labs and an AWS Machine Learning Hero, and Sophie Soliven, Director of Operations at edamama, compared the two paths and listed the practices that keep a self-hosted LLM setup affordable and safe: right-sized environments, a mostly serverless shell around the model, security from the attacker's chair, debugging, monitoring, setup versioning, async deployment and gradual automation.

Soliven opens with the concepts (AI, ML, deep learning, generative AI; narrow, general and super intelligence) and hands over to Lat for the practices. It's an overview with an AWS SageMaker flavour, not a hands-on demo.

## API or self-hosted?

They compare three dimensions. **Barrier to entry**: the API wins easily, less code, no infrastructure. **Infrastructure cost**: simple prompts make APIs look cheap, but complex queries, longer token lengths and repeated attempts add up quietly, and once you're locked in, migrating gets hard. Self-hosting is a higher but fixed cost, and unlike small ML models, LLMs generally don't get a serverless option on the cloud platforms, so you pay the hourly rate of a very large server. **Flexibility and control**: self-hosting wins: fine-tune, change the flow, swap in a model the paid APIs don't offer yet.

## How do you keep the bill sane?

Split the environments. The always-on data science environment (SageMaker Studio or a notebook instance, in their reference setup) should be a small instance type, because it runs all day. Training runs on large instances billed per second, deleted when the job ends, so a 30-second job costs 30 seconds. Inference endpoints often need smaller instances than training. Picking instance types per task is the cost strategy.

Then remember that the model isn't the application. In Lat's words, the deployed model is "probably one fourth or one fifth or even one 6th of the overall application": you still need a front end, a back end and a database. When you're in a rush, wrap the non-serverless model endpoint in serverless pieces. Their reference architecture is about 70% managed and serverless: an S3 static website front end, API Gateway invoking an AWS Lambda function, which passes inputs to the SageMaker inference endpoint. The cloud provider takes the sysadmin work, and the team spends its time on the model.

## What can go wrong when you own the whole stack?

Security first, and from the attacker's point of view. "No amount of best practices can really replace an actual attacker," Joshua Arvin Lat said at Conf42 Machine Learning 2024. Self-hosting puts prompt injection and data poisoning in your lap: if an attacker alters the storage bucket feeding an automated tuning pipeline, the next model version carries the poison without the attacker ever touching the endpoint.

The rest of the list:

- **Debugger**: with distributed training and parallel experiments, use a dedicated debugger with breakpoints and alerts, so you find the problem early instead of five or six hours into a failed training job.
- **Model monitoring**: capture requests and responses, or you can't judge whether answers are acceptable. You can't analyse data you never collected.
- **Setup versioning**: the whole system changes, not one component. Version one has no RAG; version two adds a vector database and maybe a weaker model. Are those even comparable?
- **Deployment options**: some models answer in half a second, some take several minutes. With no serverless and no guarantee of a 30-second answer, asynchronous, event-driven invocation is often the right deployment type.
- **Automation**: not everything in one go. Start with small scripts for data processing and cleaning, then turn the steps that won't change into formal processing jobs.

## Who should watch

Teams deciding whether to move off a paid LLM API, and ML engineers on AWS planning a first self-hosted deployment. If you already run LLM endpoints in production, the setup-versioning point is the one most likely to make you rethink your experiment tracking.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [building an LLM vulnerability scanner](https://www.conf42.com/Large_Language_Models_LLMs_2024_Joshua_Arvin_Lat_Sophie_Soliven_vulnerability_scanner_audit) at Conf42 LLMs 2024, the talk they point to for the security side.
- Michal Mikolajczak on [the costs and trends of shipping generative AI](https://www.conf42.com/Machine_Learning_2024_Michal_Mikolajczak_unveiling_tomorrow_generative) at Conf42 Machine Learning 2024.
- Joshua Arvin Lat and Sophie Soliven on [automation strategies](https://www.conf42.com/Incident_Management_2023_Joshua_Arvin_Lat_Sophie_Soliven_automation_strategies) at Conf42 Incident Management 2023.

[Watch Joshua Arvin Lat and Sophie Soliven's talk](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source)

[Watch the talk on YouTube](https://youtu.be/_8TFfBBHiY4).

## Watch the talk

[Self-Hosted Open Source LLMs: Best Practices and Strategies](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
