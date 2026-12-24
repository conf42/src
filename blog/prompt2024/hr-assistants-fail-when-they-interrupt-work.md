# An HR assistant that interrupts the workflow won't get used

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/hr-assistants-fail-when-they-interrupt-work

In short: Marina Goplacheva (Sberbank) at Conf42 Prompt Engineering 2024 on designing conversational AI for HR, from micro UIs to how human the bot should seem.

Employees don't live in HR systems, so an HR assistant that makes them open one is dead on arrival. At Conf42 Prompt Engineering 2024, [Marina Goplacheva](https://www.conf42.com/Prompt_Engineering_2024_Marina_Goplacheva_hrtech_conversationalai_intelligent), product owner for conversational AI in Sberbank's HR transformation department, shared lessons from building chat and voice assistants for HR since 2019, including the skill that failed precisely because it asked people to step out of their day to use it.

This is a product and design talk rather than a prompting one, and it's better for it.

## Why does conversational AI suit HR so well?

Because HR and employees don't share a vocabulary. People don't know what a service is called or which app it lives in; letting them ask in their own words removes that gap. In a big enterprise with a sprawl of tools, one conversational entry point (the "interfaceless UI") replaces several. It also skips much of the change management that comes with rolling out a new HR platform, since it can sit on top of existing systems without re-engineering them, and it can live in the messaging apps people already use.

She has designed skills for nearly every HR area, from onboarding and leave to compensation and performance management. Oracle, Workday, SAP SuccessFactors and ADP have since moved the same way.

## What do teams get wrong when they build one?

They let the technology outrun the design. If the design isn't up to the level of the technology, that alone blocks adoption. She points to a knowledge and cultural gap between UX designers and ML engineers, and argues designers now need a much better grasp of what happens in the back end. Design also has to account for how human conversation actually works, and for models degrading over time.

User research still matters. Designing voice skills for an internal assistant, she found herself structuring voice flows like a UI's logic tree, while users who talked to Amazon Alexa at home spoke to the skill as if it were a person. Two mental models, two very different products.

For personalisation at scale, fix the data, and not only its quality: build a layer of codified descriptions and dictionaries of employee data, because the LLM has to query that context. For complex decision-making, consider putting human experts into the development process to see what the ideal process looks like.

## How human should the assistant be?

Less than you'd think. Back in 2019 she spent hours a week debating how to make interfaces sound like people. Then the usage data from the internal assistant showed employees using it for utilitarian goals, with wording to match: it was a tool. "And frankly, I don't think people should make emotional connections with things," Marina Goplacheva said at Conf42 Prompt Engineering 2024. Heavy anthropomorphism mostly sets expectations the product can't meet.

## Does it have to be pure natural language?

No. Her team got good results embedding micro UIs inside conversational skills, mixing natural language with small graphical components. Some HR tasks are simply better in a content-rich interface, and a hybrid lets you have both.

## Why did that one skill fail?

It solved a real, tedious task employees disliked. But using it meant interrupting their workflow to open the assistant on another device, and that interruption wasn't worth it to them. Nobody used it. The context in which the interaction happens shapes whether it feels useful at all, especially for blue-collar workers who spend little time in any system.

Her last point is that AI doesn't need to run end to end. In a regulated domain like HR, payroll issues may need direct controls and more rigid technology outside the AI components. Align the assistant with a business objective, and weigh your HR data, tech stack and risk tolerance before building.

## Who should watch

Product managers and designers building internal assistants, in HR or any enterprise domain. No code or architecture here; the value is in the failure story and the anthropomorphism argument.

## Related Conf42 talks

- [Shradha Kohli](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust) on trust in conversational AI at Conf42 DevSecOps 2024.
- [Manoj Kumar Vunnava](https://www.conf42.com/MLOps_2025_Manoj_Kumar_Vunnava_scaling_conversational_ai) on scaling conversational AI at Conf42 MLOps 2025.
- [Konstantinos Passadis](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot) of EPAM on building a chatbot with Azure AI Prompt Flow, from the same event.

[Watch the talk on YouTube](https://youtu.be/k0efl-XnOE0).

## Watch the talk

[Unlocking the Future of HR Tech: How to Build Intelligent Conversational AI Experiences](https://www.conf42.com/Prompt_Engineering_2024_Marina_Goplacheva_hrtech_conversationalai_intelligent) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
