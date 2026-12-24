# An LLM can write your PromQL if your metrics are documented

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/chat-with-prometheus-llm-writes-promql

In short: Nomba's David Asamu at Conf42 SRE 2025 on PromChat, an open-source tool that turns plain questions into PromQL and answers back in natural language.

Mid-incident, nobody wants to remember whether that metric is a counter or a histogram. At Conf42 Site Reliability Engineering 2025, David Asamu, Tech Lead Manager of the SRE team at Nomba, showed an open-source project that lets you ask Prometheus questions in plain English: an LLM agent reads the metric metadata, writes the PromQL, runs it, and explains the result. His headline finding is that off-the-shelf models can already write PromQL with no fine-tuning, and that the real bottleneck is how well your metrics are documented.

This is a builder's talk, with architecture, real queries from the backend logs, and a candid look at where it failed.

## The loop, end to end

The flow starts and ends in natural language. A question arrives from a web app or a Slack app, hits a REST backend, and goes to an AI agent. The agent sends the question to the LLM along with metadata from the Prometheus metadata API, which lists every metric, its type and its help text, effectively the schema of your monitoring data. Via function calling, the LLM uses two tools: one to fetch metadata and one to run a query. The result goes back through the LLM to be phrased as an answer.

Asamu's motivation came from the chat-with-your-database projects in the data world. Why not metrics? The payoffs he lists: lower cognitive load during incidents, fewer bespoke Grafana dashboards for every new question, and a gentler PromQL learning curve.

## Two data sources, one surprise

He demoed against two Prometheus instances. The first scraped node exporter on his own Mac, answering questions about CPU, disk, memory and, yes, battery percentage. The second was the public demo Prometheus from PromLabs, whose demo service exposes custom metrics including one that reports whether today is a holiday.

Asking whether today is a holiday produced a query on the holiday gauge, got back 1, and the model used the help text to know that 1 means yes. Asking how many items had shipped today was the better trick: the model wrote an increase over one day on the shipped-items counter, got three series back (one per demo service instance), and correctly summed them into one total.

## When the cheap model got it wrong

The third question, whether the demo API was slower than usual, came back empty. The query was valid PromQL; it just didn't answer the question. On Gemini 1.5 Flash, the model misread intent. Switching to the Gemini 2.0 Flash Thinking model produced a rate-based query over the histogram, and the answer identified one API path with far more 500s and much higher latency than the rest. That's an incident lead you'd want in seconds.

## What he learned

- **No fine-tuning needed.** The only prompt change was one-shot prompting with an example, so the model returned bare PromQL instead of wrapping it in extra characters that Prometheus rejected.
- **Bigger thinking models write better complex queries;** lighter ones handle the simple cases.
- **Documentation is the ceiling.** Without help text saying what 1 and 0 mean for the holiday metric, the model couldn't interpret the answer. Labels are the bigger gap, because the metadata API rarely describes them, which is exactly what you need for filtering.
- **Phrasing changes results.** Leave out the time window and the model picks one; ask with an explicit window and the answers become consistent.

Next on his list: visualisations alongside text answers, sources beyond Prometheus, and memory so the system learns from user corrections. The code is open source on GitHub and there is a hosted web version running on his personal API key, so expect rate limits.

## Who should watch

SREs curious about LLM copilots for observability, and anyone who maintains Prometheus exporters, because this talk is the best argument yet for writing proper HELP strings.

## Related Conf42 talks

- Roman Khavronenko on [how to measure PromQL and MetricsQL expression complexity](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql).
- Samuel Arogbonlo on [exposing log metrics to Prometheus with best practices](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus).
- Vladimir Beskorovainyi on [agentic text-to-SQL in production](https://www.conf42.com/AI_Agents_2026_Vladimir_Beskorovainyi_sql_orchestration_scale).

[Watch David Asamu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_David_Asamu_ai_sre_prometheus_nl)

[Watch the talk on YouTube](https://youtu.be/DuWBp5KbfYM).

## Watch the talk

[AI in SRE: Unlocking Prometheus Insights with Natural Language](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_David_Asamu_ai_sre_prometheus_nl) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
