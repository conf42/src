# Your LLM feature can't be unit tested, so instrument it like prod

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/llm-features-need-observability-not-unit-tests

In short: Christine Yen (Honeycomb) at Conf42 Incident Management 2023 on running LLM features with tracing, rich metadata and SLOs instead of unit tests

An LLM is a black box behind an API, just like your payments provider, except it is not predictable, not reproducible and not explainable. At Conf42 Incident Management 2023, Christine Yen, CEO of Honeycomb, argued that this breaks unit tests, staging and early access programs at once, and that the tools that still work are the ones SREs already have: instrumentation, observability and SLOs.

Her evidence is Honeycomb's own Query Assistant, which turns plain-English questions into Honeycomb queries. It shipped in May 2023 after about six weeks of development, followed by eight weeks of iterating on it in production.

## Why does an LLM break the usual testing toolkit?

Yen lines up a normal REST API against an LLM on three properties. With a normal API you can scope the range of inputs; an LLM invites free-form natural language from users, so no test suite covers the long tail. A SaaS API is deterministic and ideally idempotent; an LLM drifts as the provider changes the model under you. A spec makes a normal API explainable; with an LLM, a small change to the prompt can produce a very different answer.

Retrieval augmented generation adds one more layer: your app pulls extra domain context into the prompt, which is one more moving part between what the user typed and what came back. Her conclusion is blunt. Staging won't tell you whether the feature behaves, and early access programs only delay the failures until a larger crowd of users does things nobody expected.

## Treat the LLM like a dependency you can't open

You can't put instrumentation inside MySQL or your payment provider either. What you can do is record everything around the call: who made the request, from where in the code, with which parameters, how long it took and what came back. For LLMs her list is user and team IDs, the full user input string, the extra product context added to the prompt, token usage, LLM latency, the full LLM response, parse and validation errors, and user feedback.

Honeycomb's trace for one Query Assistant request runs from the user's click through dynamic prompt building, the OpenAI call, response parsing and validation, and finally query execution. The OpenAI call is one small span near the bottom; everything above it is the app's own prompt-building work, and each of those spans is something that can go wrong. User feedback came from yes, no and not-sure buttons, so a single bad answer can be traced back to the input and the prompt that produced it.

She is also relaxed about what counts as an error. "Not every exception is exceptional. Not everything exceptional is captured as an exception," Christine Yen said at Conf42 Incident Management 2023. Early on you don't know which failures matter, so capture them openly and correlate them back to what the user was trying to do.

## An SLO at 75% is still an SLO

The SRE idea she zooms in on is the service level objective. The Query Assistant team set an SLO on the share of requests that complete without an error, and set the initial baseline at 75%, because it shipped as an experimental feature and the goal was to climb. At the time of the talk compliance was closer to 95%. The SLO gave them a baseline at release and a way to see whether each round of prompt changes moved the number, which matters when, in her words, you will break one thing while fixing another.

## Duolingo and Intercom found the slow part wasn't the model

Two Honeycomb customers back the approach. Duolingo, whose LLM features are mostly on mobile, cared about latency and found that total latency depended far more on the work they controlled, building the prompt and gathering context, than on the LLM call itself. Intercom, iterating on an LLM-backed chatbot, recorded time to first token, time to first usable token, model version and algorithm version on every interaction, traced with the rest of the application, so one lever pulled could be tied to one result seen.

## Who should watch

SREs and product engineers who were handed an LLM feature without an ML team behind them. The talk is about practice, not Honeycomb features; Yen says up front the techniques should transfer to any LLM and observability stack.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- Anurag Gupta on [using generative AI to fix out-dated runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at the same event.
- Paige Cruz on [why there is no place like production](https://www.conf42.com/Incident_Management_2023_Paige_Cruz_no_place_like_production), also at Conf42 Incident Management 2023.

[Watch Christine Yen's talk](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms)

[Watch the talk on YouTube](https://youtu.be/bAdIoLpL2Ek).

## Watch the talk

[Leveraging SRE and Observability Techniques for the Wild World of Building on LLMs](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
