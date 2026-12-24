# The LLM never calls your API; it tells you to

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/llm-tells-you-to-call-api

In short: Ricardo Covo (Centrilogic) at Conf42 Machine Learning 2024 on wiring existing web APIs into Azure OpenAI chat with function calling, in C#

Years of REST endpoints become a natural language interface the moment you describe them to a model as tools. That's the pitch Ricardo Covo, Principal Consultant in the app dev and modernization practice at Centrilogic, makes at [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Ricardo_Covo_unlocking_llm_potential), and he proves it with a timesheet API, a Blazor chat app and a GPT-3.5 Turbo deployment on Azure OpenAI, live in Visual Studio with breakpoints.

It is a demo-heavy, C#-first walkthrough of chat completion with tools, aimed at developers who have APIs and want to know what the plumbing actually looks like.

## What does the model actually see?

Covo starts with the basics, and they are worth hearing said plainly. A chat is a list of messages with roles: system (the set-up), user, assistant, and tool. The service has no memory of its own, so every request carries the whole conversation. His warm-up demo sets a system prompt of a helpful assistant obsessed with cookies, and the bot dutifully steers a plain hello toward cookies, which is the clearest possible demonstration that the system message is in charge.

## Who executes the function?

You do. This is the bit most newcomers get backwards. You send the model tool definitions (a name, a description, a JSON schema for parameters) alongside the messages. When the model decides a tool is needed, the response's finish reason flips from stop to tool calls, with an ID for each call. Your code runs the function, sends the result back tagged with that ID, and only then does the model write a human answer.

"The service is not going to call your APIs or your functions on its own. It's going to tell you to call it, and then you perform the actual function calling," Ricardo Covo said at Conf42 Machine Learning 2024. That also means the execution path is yours to choose: an inline method, a DLL, or an HTTP call to a web API, which is where his demo ends up.

## How smart is the argument filling?

Smart enough to be useful. His timesheet API, running in Azure Container Apps (scaled to zero, so the first call is slow and he says so), has two endpoints: GET projects and POST hours. He defines a get-projects tool with no parameters and an add-hours tool requiring hours, description and entry date.

Ask which projects are available and the model calls get-projects, which returns Phoenix, Griffin and Kraken. Then ask it to add 2 hours to Project Phoenix for today and the model fills in project ID 1 from the earlier result in the conversation, invents a placeholder description, and picks today's date. An hour on Kraken for yesterday correctly resolves to project 3 and yesterday's date.

There is a catch he flags: the model only knows today's date if you put it in the system prompt. Leave it out and he says you get a weird 2022-ish date.

## What happens when the API says no?

His API rejects a second entry for the same day. The error goes back to the model as the tool result, and the model apologises politely in natural language. His takeaway is practical: the model can only explain an error as well as your API describes it, so a vague 400 gets you a vague apology.

## What did he learn the hard way?

Four lessons close the talk:

- APIs and SDKs were changing very quickly, and SDK and model versions make a difference when something mysteriously doesn't work.
- Tool descriptions are prompts, and they cost tokens on every call. "Optimizing system prompts and function definition is crucial, and also it will save you money," he said.
- As a C# developer he found the .NET SDK solid, but admits "it does seem like Python is a first class citizen on all of this". Learn to read Python, at least.
- Azure OpenAI Assistants, then in preview, move the system prompt and tool definitions server-side under an assistant ID, so you stop resending them with every call. He bets that is where this is heading.

## Who should watch

.NET developers and API owners who have used ChatGPT but never seen the tool-call round trip in a debugger. If you already ship agents, it's a refresher; if you're about to, the breakpoint-by-breakpoint flow is the clearest 30-minute explanation of function calling you'll find.

## Related Conf42 talks

- Konstantinos Passadis on [building a chatbot with Azure Prompt Flow](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot) at Conf42 Prompt Engineering 2024.
- Shadi Elyafi on [MCP for B2B workflows](https://www.conf42.com/Golang_2026_Shadi_Elyafi_mcp_b2b_workflow) at Conf42 Golang 2026, where the tool idea grew a protocol.
- Elizabeth Fuentes Leone on [semantic tool selection to cut token costs](https://www.conf42.com/AI_Agents_2026_Elizabeth_Fuentes_Leone_tools_semantic_cost) at Conf42 AI Agents 2026.

[Watch the talk on YouTube](https://youtu.be/tLHli0K594g).

## Watch the talk

[Unlocking LLM Potential: A Journey with APIs](https://www.conf42.com/Machine_Learning_2024_Ricardo_Covo_unlocking_llm_potential) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
