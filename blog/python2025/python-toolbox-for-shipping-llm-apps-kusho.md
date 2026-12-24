# The Python toolbox Kusho AI uses to keep LLM apps from falling over

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/python-toolbox-for-shipping-llm-apps-kusho

In short: Sourabh Gawande of Kusho AI at Conf42 Python 2025 on Tenacity, Pydantic, server-sent events, RQ and promptfoo, plus how he picks a model provider.

An LLM call fails far more often than the REST APIs you're used to, so the first feature of any LLM app is surviving its own model. At Conf42 Python 2025, [Sourabh Gawande](https://www.conf42.com/Python_2025_Sourabh_Gawande_ai_applications_practical), co-founder and CTO of Kusho AI, shared the concrete Python stack his team settled on after about 18 months of building AI agents: Tenacity for retries, Pydantic for schemas, server-sent events for streaming, RQ for background jobs and promptfoo for evals, followed by a candid tour of model providers.

The speaker builds a commercial AI agent for API testing, but the talk is about plumbing, not the product. Most of the libraries are open source and none are his.

## Retries and timeouts from day one

Gawande's starting point is that LLMs are statistical machines producing token after token, so the same input won't always give the same output. In his experience a stable API fails around 0.1 percent of the time, while even mature LLMs land around one to five percent depending on the task, and chaining calls compounds the error rate. You can't wait for the models to fix that; the application has to.

So retries and timeouts go in from the first commit, not after the first outage. He recommends not writing them yourself. In Python his team uses Tenacity in production: a decorator on the function, with stop conditions such as three attempts, fixed or random waits, and timeout decorators. For JavaScript he names a similar npm library, and for LangChain users the retry output parser, which resends the prompt along with the failed output so the model knows what not to repeat.

## Validate every structured output

When you ask a model for JSON, XML, CSV or a list, sometimes a field goes missing, an extra one appears, or a bracket wanders off. His answer is a schema library. On Python that's Pydantic: describe the response as a class, validate the model's output against it, and retry on failure, since a couple of retries usually fixes it. On npm he suggests Yup.

Two refinements make this better than brute force. If the same failure keeps recurring, say single quotes instead of double quotes in JSON, put an explicit instruction in the prompt, because every retry turns a five-second call into fifteen or twenty. And although OpenAI's structured outputs can enforce a Pydantic class, he prefers validating in the application so switching to another provider doesn't lose the guarantee.

## Stream with SSE, queue with RQ

Users won't wait ten seconds staring at a spinner, and most LLM calls take five to ten seconds even for simple prompts. Streaming tokens as they arrive solves the perception problem. WebSockets work but need a separate implementation, and he argues Python isn't the most efficient place for them. Server-sent events reuse plain HTTP: in Flask or FastAPI it's roughly a generator and a couple of headers.

Streaming stops making sense when a job takes minutes, like generating a hundred essays at once, because the backend gets tied up and everyone else's requests suffer. Log the task, process it in the background and notify the user by email or Slack, since they've probably left the tab. Start with a cron job polling a pending-tasks table; when you need several workers, move to a task queue. His pick is RQ (Redis Queue), which he says takes about fifteen minutes to set up. Celery does the same job, but for Kusho it carried more than they needed.

## Evals are unit tests for prompts

Gawande treats evals like unit tests: run a prompt template against many inputs, assert on the outputs, compare models and costs, and wire it into CI so every build checks that the prompts still behave. His favourite tool is promptfoo, an open source CLI driven by YAML files, with a hosted version if you don't want to run it yourself.

## A provider tour with opinions

The closing section is a quick map of model APIs. OpenAI as the versatile, reliable default, with the GPT-4o versus 4o mini trade-off between accuracy and cost or latency. Anthropic's Claude as his choice for coding tasks. Groq for latency on hosted open models like Llama, Mixtral and Gemma. AWS Bedrock if sensitive data must stay inside your AWS account. Azure for OpenAI models with somewhat better latency in his tests, after some forms. GCP and DeepSeek as the ones he hadn't tried yet. Provider lists age fast, so treat this part as a snapshot of when the talk was given.

## Who should watch

Python developers shipping a first LLM feature into an existing product, who want named libraries rather than principles. If you've already seen his talk at Conf42 LLMs 2025, this one covers similar ground with the same Python-first picks.

## Related Conf42 talks

- [Practical tips for building AI applications using LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2025_Sourabh_Gawande_applications_practices_tradeoffs) by Sourabh Gawande at Conf42 LLMs 2025, the companion talk.
- [To build a production-ready distributed task queue system with celery](https://www.conf42.com/Python_2021_Vishrut_Kohli_productionready_distributed_task_queue_system_celery_django_queing) by Vishrut Kohli of Grofers at Conf42 Python 2021, for when you outgrow RQ.
- [The Retry Storm That Ate My Budget](https://www.conf42.com/AI_Agents_2026_Yamini_Rathamsetty_Karthik_Akula_cost_loops_tokens) by Yamini Rathamsetty and Karthik Akula at Conf42 AI Agents 2026, on what retries cost when agents loop.

[Watch Sourabh Gawande's talk](https://www.conf42.com/Python_2025_Sourabh_Gawande_ai_applications_practical) or the [YouTube recording](https://youtu.be/vI1-ATx7tls).

## Watch the talk

[Building AI Applications with LLMs: Practical Tips and Best Practices](https://www.conf42.com/Python_2025_Sourabh_Gawande_ai_applications_practical) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
