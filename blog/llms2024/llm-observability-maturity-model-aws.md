# Watch the app around the LLM, not the LLM: a three-level maturity model

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/llm-observability-maturity-model-aws

In short: Indika Wimalasuriya (Virtusa) at Conf42 LLMs 2024 on a three-level observability maturity model for Bedrock apps, from CloudWatch basics to AIOps

Most teams shipping a generative AI feature are not going to instrument attention weights. They are going to call a model over an API and then wonder why the answers got worse last Tuesday. At Conf42 LLMs 2024, Indika Wimalasuriya, Senior Systems Engineering Manager at Virtusa, laid out an observability maturity model for exactly that team: applications built on Amazon Bedrock, observed from the outside in three levels, from basic CloudWatch metrics up to AIOps.

The talk is a framework rather than a war story. There is no production incident and no before-and-after number, but there is a well-organised checklist of what to log, what to measure and which AWS service does each job.

## Direct or indirect: which LLM observability do you need?

Wimalasuriya starts by splitting the field in two. Direct LLM observability looks inside the model: logging activations and attention weights during inference, probing the architecture, attention visualisation. That is the model builder's job. Indirect LLM observability watches the application that uses the model: inputs and outputs, latency, error rates, anomaly detection on outputs, human feedback loops.

His maturity model covers only the indirect kind, which is the one nearly every Bedrock customer actually has. His motivation is blunt: generative AI apps that work in a demo still have to survive production, and, as Wimalasuriya said at Conf42 LLMs 2024, "we don't want to make it ops problem".

## What should you measure in a Bedrock app?

The pillars section is the most reusable part of the talk. The LLM-specific metrics are inference latency (measured at each hop, from API Gateway through Lambda to the model), inference success rate, output quality (BLEU or ROUGE for text generation, or task-specific scores), prompt effectiveness, model drift, cost per inference, integration errors, and ethical checks for harmful, illegal or discriminatory output.

Then there are the prompt properties people forget to log: temperature, top-p, top-k, max tokens, stop tokens, repetition and presence penalties, batch size. His suggestion is to log them to CloudWatch Logs, publish custom metrics and alarm on them, so when output quality shifts you can see whether someone quietly changed the temperature.

RAG pipelines get their own list: query latency, success rate, resource use, cache hit rate, plus query logs that capture the input, the retrieved documents and the generated answer, and end-to-end tracing through retrieval, encoding and generation with AWS X-Ray.

## The three levels

Wimalasuriya is open about why he likes the format: "I am a big fan of maturity model because I think maturity models act as a north star." The levels:

- **Level 1, foundation:** basic LLM metrics in CloudWatch, prompt properties and events in CloudWatch Logs, X-Ray tracing, CloudWatch dashboards (or Amazon Managed Grafana), basic alarms, and AWS Cost Explorer, because LLM calls are not cheap.
- **Level 2, proactive:** advanced metrics such as output quality and prompt versioning, AWS Systems Manager for incident workflows, AWS Security Hub for compliance, forecasting of usage and cost, and CloudWatch metric and log anomaly detection.
- **Level 3, AIOps:** Amazon DevOps Guru for automated insights, Amazon CodeGuru for code profiling and review, Prometheus or OpenSearch for third-party tooling, and Systems Manager Automation plus Lambda for self-healing runbooks.

He stresses that it is a journey: you don't get to level three by skipping the dashboards.

## Tie it to something the business cares about

The closing section is about not running the model blindly. Progress gets measured in output quality, prompt quality, drift caught early, ethical risk and explainability, and in end-user SLOs that track customer experience. Best practices include structured logging with AWS Lambda Powertools, infrastructure as code for the observability stack, and metrics that map to a business objective. The pitfalls: bolting security and compliance on later, unmanaged observability costs, unclear ownership, and no data retention policy.

## Who should watch

SREs and platform engineers who have been handed a Bedrock-backed feature and need a checklist that goes past "we have logs". If you build models rather than call them, this is the wrong half of the field. If you already run OpenTelemetry everywhere, the AWS service mapping is still a useful translation table.

## Related Conf42 talks

- Suraj Muraleedharan on [operational excellence with Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational), the same platform seen from AWS's side, at the same event.
- Samuel Baruffi on [RAG on AWS](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) at Conf42 LLMs 2024.
- Srinivas Pagadala Sekar on [observability for LLMs on a PaaS](https://www.conf42.com/Kube_Native_2025_Srinivas_Pagadala_Sekar_observability_llms_paas) at Conf42 Kube Native 2025.

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Indika_Wimalasuriya_aws_observability_maturity)

[Watch the talk on YouTube](https://youtu.be/TeiLhP54hfU).

## Watch the talk

[LLMs in AWS: Observability Maturity from Foundation to AIOps](https://www.conf42.com/Large_Language_Models_LLMs_2024_Indika_Wimalasuriya_aws_observability_maturity) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
