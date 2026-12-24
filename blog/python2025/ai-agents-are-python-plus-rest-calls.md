# AI agents are plain Python plus one very magical REST call

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-agents-are-python-plus-rest-calls

In short: At Conf42 Python 2025, Craig West builds AI agents from scratch with requests and OpenAI to show they are ordinary Python around one LLM endpoint.

Craig West, a self-described backend Pythonista from Brighton, spent his Conf42 Python 2025 talk taking the mystery out of AI agents. His claim: an agent is everyday Python wrapped around a single POST request, and once you see that, the rest is design patterns you already know. In his words, "AI agents are Python code with REST API calls to an LLM, admittedly a very magical REST API."

The talk is a code walkthrough rather than a framework pitch. Craig deliberately avoids agent libraries, because there are hundreds of them, and builds each pattern by hand from a public repo of numbered example files.

## Start with requests, not a framework

The first file calls the OpenAI chat completions endpoint with nothing but the `requests` library: a model (GPT-4o mini), an API key in the headers, a payload with a system prompt, the user message and a temperature. The response is a JSON string you drill through via `choices`, `message` and `content`.

The detail he wants you to notice is that there is only ever one endpoint. You never get a `/rate-joke` or `/route-ticket` route from the provider. Every different behaviour comes from what you send.

## The prompt is the route you write on the client

That leads to his central metaphor: agentic code is the same mouse turned 180 degrees. Instead of building endpoints on a server, you write them on the client in plain English and ship them with each request.

The second example asks for a joke for Pythonistas, plus a rating, plus a next-step field: publish if the rating clears 8.5, retry otherwise. A one-shot JSON example in the prompt keeps the output parseable. What happens next is ordinary Python. You read the `next` field and hand control to whatever your app uses, whether that is pub/sub, an actor model or a finite state machine. The LLM decided the branch; your code took it. That is the autonomy part of agentic AI, within bounds you set.

## Memory is just the history you resend

The FAQ example builds a small Gradio chatbot for a shoe store, with shop facts appended to the system prompt as a stand-in for retrieved data. The lesson is about state: every request is stateless, so the app passes the full conversation history back each time. That one list of messages is the agent's entire memory.

## Tools, reflection and ReAct are loops you can read

From there the patterns stack up. A tool prompt describes a calculator and a joke tool in Markdown, and the model answers with the function name and arguments to call. Your machine runs the function, not the LLM, and you feed the result back.

Reflection chains requests: generate code, ask for a critique as an experienced Pythonista, then ask for a final summary, appending each answer to the history. The planning example runs a reason-and-act loop over two small functions: it looks up a product price, calculates the total with VAT and returns the answer (360 for the laptop, 240 for the TV once the 200 base price gets VAT added). Craig steps through the loop by hand in a notebook first, then shows the same thing as a Python loop.

His wrap-up is the useful part. Look for where the AI actually lives in all of this and it is one function, the call to the LLM. Everything else is string parsing and control flow.

## Who should watch

Python developers who have used ChatGPT but find agent frameworks opaque will get the most out of this. If you already write your own tool-calling loops, it is a refresher. Craig himself says you need not grasp every line on the first viewing; the high-level shape is what matters.

## Related Conf42 talks

- [Darya Petrashka on building a HuggingFace agent](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent), the framework version of some of the same ideas.
- [Michael Haim: Orchestrating AI Agents with Pattern Matching](https://www.conf42.com/AI_Agents_2026_Michael_Haim_orchestration_patterns_determinism), for when the control flow around the LLM needs to be deterministic.
- [Elizabeth Fuentes Leone: Reduce AI Agents Costs and Mistakes with Semantic Tool Selection](https://www.conf42.com/AI_Agents_2026_Elizabeth_Fuentes_Leone_tools_semantic_cost), the next problem once your tool list grows past two.

[Watch Craig West's talk](https://www.conf42.com/Python_2025_Craig_West_agentic_ai_django)

[Watch the talk on YouTube](https://youtu.be/BaWTWtKP7nE).

## Watch the talk

[Implementing Agentic AI Solutions in Python from scratch](https://www.conf42.com/Python_2025_Craig_West_agentic_ai_django) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
