# GPT reads your Azure AD logs so the analyst doesn't have to

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/gpt-turns-raw-logs-into-sentences

In short: Clay Langston (oak9) at Conf42 Site Reliability Engineering 2023 on few-shot prompts, regex drafts and a Kibana plugin that summarises raw log events with GPT

A raw Azure AD event that says a user was disabled is technically readable, if you have spent a few years staring at Azure logs. At Conf42 Site Reliability Engineering 2023, Clay Langston, Security Engineer at oak9, showed how to hand that event to GPT and get back a sentence an analyst understands at a glance, and how to wire the trick into Kibana so it happens on every log.

It is a short, practical talk recorded in spring 2023, in the GPT-3.5 and GPT-4 era, and the advice on prompts, parameters and privacy has aged better than the model list.

## What is an LLM actually good at in a log pipeline?

Langston starts by lowering expectations. A large language model generates likely strings that follow an input string. "It's important to note that these are not magic, they are not self aware," he said at Conf42 Site Reliability Engineering 2023. Likely is not the same as accurate, so he puts LLMs in workflows where a human reviews the output, and he is blunt that better prompts give dramatically better results.

Then comes the claim the whole talk hangs on: "Where GPT really shines is summarizing large amounts of data into something human readable." Field extraction and regex writing are useful side quests; summarisation is where the model earns its tokens.

## Why does one example beat a long instruction?

The prompt section is a clean demo of single-shot versus few-shot. Asked for a list of characters from Dune as usernames (first initial plus surname), the model returns something that only loosely matches. Add one worked example, Paul Atreides becomes patreides, and the list snaps into the right format.

He applies the same move to logs. Give GPT a raw log event plus a handful of fields and values you want extracted, and it fills in the rest of the fields. Ask it to write regexes for each field and the results are mixed, but, in his words, a great jumping-off point for building your own extractions. Nobody should paste those regexes into production unread; everybody should enjoy not writing the first draft.

For volume, he points at OpenAI fine-tuning: a tuned model is "many shot", trained on more examples than fit in a prompt. That gives higher quality results and cuts cost, because you stop paying for the same examples inside every prompt.

## How do you get it into Kibana?

Kibana plugins are written in TypeScript, and Elastic publishes a template plugin on GitHub (elastic/template-kibana-plugin), so Langston built on that and added the OpenAI API calls. The plugin takes the original log event, asks GPT for a description and stores it next to the event. The Azure AD example came back naming the directory service the log came from, converting the timestamp into something readable, and saying who the acting user was, who the target was and how the operation ended.

Two caveats come with the plugin. The token limit counts what you send plus what comes back, so a fat raw event may not fit: trim it to what is necessary. And raw events carry client IDs and usernames you may not want to ship to a third party: find and replace sensitive data before the call.

## Which knobs matter?

He walks through the OpenAI parameters, most of which have equivalents in other LLM APIs:

- **Temperature** (0 to 2): keep it low where determinism matters, such as field extraction and regexes; raise it for human-readable summaries.
- **Top P**: restricts answers to the most probable slice, 0.1 being the top 10%. Tune either Top P or temperature, not both.
- **Frequency and presence penalties**: less repetition, more new topics.
- **Model**: at recording time he recommended GPT-3.5 Turbo for bulk log work because it is capable and cheap, GPT-4 for summaries that need real sophistication, and the 32K-context GPT-4 for very large log files.

## What about the data you are sending?

The closing section is the one security engineers will nod along to. OpenAI said API content was not used to train new models, but it did not say logs or other properties of the requests were not retained. Sending keys, secrets, client IDs or usernames to a third party is always a risk. If that is a deal breaker, his suggestion is Stability AI's open source models running on your own hardware.

## Who should watch

SREs and SOC analysts who live in ELK and want a weekend project that makes raw events readable, and anyone writing their first log-summarisation prompt. Skip it if you want benchmarks or a production rollout story; this is a well-scoped how-to, not a case study.

## Related Conf42 talks

- Gareth Emslie [exploring ChatGPT](https://www.conf42.com/Observability_2023_Gareth_Emslie_exploring_chatgpt) at Conf42 Observability 2023.
- Chloe Caron on [using LLMs to detect anomalies](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies) at Conf42 LLMs 2024.
- Arfan Sharif on [log management skills](https://www.conf42.com/DevSecOps_2022_Arfan_Sharif_log_eat_log_world_crucial_log_management_skills) at Conf42 DevSecOps 2022.

[Watch Clay Langston's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Clay_Langston_gpt_monitoring_logging_systems)

[Watch the talk on YouTube](https://youtu.be/agNoLB67PxI).

## Watch the talk

[GPT: Revolutionizing Monitoring and Logging Systems](https://www.conf42.com/Site_Reliability_Engineering_2023_Clay_Langston_gpt_monitoring_logging_systems) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
