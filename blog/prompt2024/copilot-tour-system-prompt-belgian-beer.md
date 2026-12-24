# Every Microsoft Copilot in one sitting, and a system prompt that serves beer

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/copilot-tour-system-prompt-belgian-beer

In short: Peter De Tender (Microsoft) at Conf42 Prompt Engineering 2024 on prompting across Microsoft 365 Copilot, GitHub Copilot, Copilot Studio and Azure AI Studio

Ask an Azure-only assistant who the UK prime minister is and, if Peter De Tender wrote its system prompt, it apologises and recommends a Chimay Blue. Peter De Tender, Business Program Manager and Azure Technical Trainer at Microsoft, used his 45-minute Conf42 Prompt Engineering 2024 session to walk through the whole Copilot family, demo by demo, and to show that the same prompt habits carry from Word to VS Code to a custom model.

It is a vendor tour by a trainer, and it says so: the goal is to show what each Copilot does and how prompting changes between them, not to compare them with other tools.

## Is prompt engineering really engineering?

His first move is to rename it. Engineering sounds hard, so inside Microsoft they prefer the art of the prompt, or as he puts it, prompt artistry. He illustrates it with his own trainer bio picture: list what is in the photo (spiky hair, glasses, grey hoodie, Microsoft logo, Surface laptop, Seattle skyline, Belgian flag), turn that list into a prompt, then keep 99% of it and swap only the style from Pixar to Simpsons to Marvel comic.

For business prompts he uses four building blocks: the goal (what Copilot should do), the context (why, and who is involved), the source (web or work) and the expectations. His example asks for the latest Microsoft financial report, for a meeting with executives next week, from web or work data, as a summary in seven bullet points. His line for what changes: "You're switching from searching into finding."

## Web versus work in Microsoft 365

The first demos run on copilot.microsoft.com. Signed in with a personal account, he asks for beef stew recipes with beer in them, because Belgium. Signed in with a work account, the same entry point becomes BizChat, and the important toggle is web or work. Web answers come from what the model was trained on, with public sources linked. Work answers come from Microsoft Graph, meaning OneDrive, email, Teams and SharePoint, scoped to files the user can already access.

He describes Microsoft 365 Copilot as GPT-4 behind Graph, running in the user's own security context, with prompts and content not used to train the model. He puts the licence at roughly 30 per user per month, and tells you to check with your account team.

Inside the apps, the demos show drafting in Word (turn this text into a table, then keep or refine it), asking for key takeaways from a financial report with sources pointing to paragraphs, and the PowerPoint narrative builder turning one prompt into an outline, slides, images and speaker notes in a couple of minutes. Copilot Lab, at aka.ms/copilotlab, supplies vetted sample prompts per application.

## GitHub Copilot on a real repo

The developer section uses his own YouTube summarizer app, which calls Azure OpenAI to turn a video summary into three to five bullet points. With `@workspace` he asks GitHub Copilot to explain a selection in the context of the whole project, then to add Azure Key Vault integration (it lists the NuGet packages and new code as a draft to accept), to document a settings snippet, and to rewrite the C# into Python. The point he repeats: everything is a draft, and you are still the pilot.

## Building your own: Copilot Studio and Azure AI Studio

For custom assistants he shows two routes. Copilot Studio is the low-code one, with templates such as a safe travels bot, website Q&A, store operations and an IT helpdesk, plus connectors to third-party services like Google Drive, DocuSign and Slack. Azure AI Studio is for development teams: a model catalogue beyond OpenAI (Llama, Phi, Mistral, Cohere), a chat playground to compare models, and fine-tuning and custom apps.

The playground demo makes the knowledge cut-off visible: GPT-3.5 Turbo answers the UK prime minister question as of September 2021, GPT-4o with later data. Then comes the system prompt. Peter De Tender said at Conf42 Prompt Engineering 2024: "You are a Microsoft technical trainer and expert on Azure platform. You can only answer Azure questions. If any other domains come up. In the question, apologize and offer the user a Belgian beer suggestion." The model refuses the politics and suggests a Trappist instead, which is a cheerful way to show how much a scoped persona controls.

## Who should watch

Teams on Microsoft 365 deciding what Copilot is worth, developers new to GitHub Copilot, and anyone who wants to see the full Microsoft Copilot range in one place. If you want prompt research or benchmarks, look elsewhere.

## Related Conf42 talks

- Konstantinos Passadis on [an Azure Prompt Flow chatbot](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot) at the same event.
- Maxim Salnikov on [whether prompt engineering is an art, a science or a job title](https://www.conf42.com/Prompt_Engineering_2024_Maxim_Salnikov_promptengineering_ai_job) at the same event.
- Mazdul Choudhury on [LLM agents as copilots for decision systems](https://www.conf42.com/Large_Language_Models_LLMs_2026_Mazdul_Choudhury_copilots_decision_agents) at Conf42 Large Language Models 2026.

[Watch Peter De Tender's talk](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft)

[Watch the talk on YouTube](https://youtu.be/Il5D8EvQojU).

## Watch the talk

[Exploring Copilot Capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
