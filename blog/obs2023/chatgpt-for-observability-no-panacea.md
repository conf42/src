# ChatGPT for observability is useful, non-deterministic and no panacea

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/chatgpt-for-observability-no-panacea

In short: Gareth Emslie (Dynatrace) at Conf42 Observability 2023 on where ChatGPT fits in observability and why prompt engineering decides if it helps

Ask ChatGPT the same question twice about a latency problem and you get two different answers, which is a strange property for something you want in an incident workflow. At Conf42 Observability 2023, Gareth Emslie, a cloud strategist at Dynatrace, looked at where large language models could genuinely help operations teams, and concluded that they can, but only with careful prompt engineering, new skills and an honest view of the risks.

He opens with a disclaimer that the views are his own, not his employer's, and the talk stays vendor-neutral. It dates from mid-2023, so the model details are a snapshot of the GPT-3.5 era.

## Why bother with better observability?

Gareth starts with Werner Vogels' line that everything fails all the time, then backs it with 2022's hyperscaler outages. A Google Cloud maintenance event in us-west caused raised latency for 3 hours and 22 minutes. A Traffic Director code change produced elevated errors for 2 hours and 35 minutes, hitting customers such as Spotify and Discord. An Azure power oscillation in East US 2 lasted around 12 hours. A London heatwave broke data-centre cooling for Google Cloud and Oracle, and an AWS power failure in us-east-1 took down EC2 instances behind Webex, Okta, Splunk and BambooHR. The lesson he draws: the hyperscaler won't architect your reliability for you.

The money follows. Gartner put downtime at $5,600 per minute in 2014. Citing Pingdom, he gives hourly costs today of around $260,000 in manufacturing, $450,000 in IT, $3 million in automotive and up to $5 million for enterprises. Add multicloud complexity, an explosion of data and alerts, team silos and weak correlation, plus 199,889 people laid off by 715 tech companies in 2023 alone (his layoffs.fyi figure, with the institutional knowledge that leaves with them), and he expects outage risk to grow.

## How does ChatGPT work, briefly?

A compact primer for the non-ML crowd: deep neural networks, pre-training on data that is filtered, deduplicated, redacted of PII and tokenised, then reinforcement learning from human feedback. GPT-1 had 117 million parameters; GPT-3 has 175 billion and trained on 570 GB of filtered text taken from 45 TB of raw data. Training can cost in excess of $20 million in energy. ChatGPT is GPT-3.5 fine-tuned on dialogue, an autoregressive transformer using self-attention.

He's equally direct about the flaws: nonsensical answers, sensitivity to small prompt changes, verbosity, trouble with ambiguity, and exposure to prompt injection. And no, it is not Skynet.

## Where could it help operations teams?

Four use cases: a conversational interface for querying observability data in natural language; code generation for the scripts developers and ops engineers write; intelligent problem remediation, suggesting fixes in custom code; and enriching problem tickets and alerts with extra context for faster remediation.

Then the catches, shown from his own sessions. Responses are non-deterministic, and operations engineers expect a system to give the same guidance for the same input. And ChatGPT needs a lot of context: asking why latency appeared between application layers turned into a long thread of follow-up questions. You'd get there eventually, but nobody has time for that on every incident.

## Prompt engineering is the actual work

Drawing on Microsoft's guidance, Gareth lists the design basics: be specific, be descriptive, double down by repeating what you want, put things in the right order, and give the model an out ("I don't have enough information"). The implementation side: prime the model with a system prompt, provide few-shot examples, repeat key instructions at the end to counter recency bias, define the output format (JSON, CSV), and break tasks into smaller steps.

He closes with the hyperscalers' bets (Microsoft's $10 billion into OpenAI and Prompt flow, Amazon Bedrock and CodeWhisperer, Google's PaLM 2 announcements) and his verdict. "Do I think that large language models are a panacea? No, I don't," Gareth Emslie said at Conf42 Observability 2023. Prompt engineering may need reskilling and tooling that doesn't exist yet, and protecting IP, data privacy and security needs careful thought.

## Who should watch

SREs and observability leads who were handed an LLM project and want a sober framing, or anyone who wants a quick history of where the LLM-for-ops conversation stood in 2023. Practitioners already running LLM pipelines will find the primer basic.

## Related Conf42 talks

- Christine Yen on [SRE and observability for building with LLMs](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms) at Conf42 Incident Management 2023.
- Anurag Gupta on [using generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.
- Birol Yildiz on [AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.

[Watch Gareth Emslie's talk](https://www.conf42.com/Observability_2023_Gareth_Emslie_exploring_chatgpt)

[Watch the talk on YouTube](https://youtu.be/EGxcQB92Zo0).

## Watch the talk

[Exploring ChatGPT for Improved Observability](https://www.conf42.com/Observability_2023_Gareth_Emslie_exploring_chatgpt) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
