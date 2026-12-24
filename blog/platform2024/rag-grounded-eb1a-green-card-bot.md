# Three specialists, one RAG bot for the EB-1A green card maze

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/rag-grounded-eb1a-green-card-bot

In short: Ankit Virmani at Conf42 Platform Engineering 2024 on grounding an EB-1A guidance chatbot with RAG, and halving its response time with backoff

Anyone who has tried to research the US EB-1A extraordinary ability green card knows the problem: the information is everywhere, some of it right, most of it a time sink. At Conf42 Platform Engineering 2024, Ankit Virmani, an ethical AI and data engineering specialist, teamed up with mobile developer [Namaswi Chandarana](https://www.linkedin.com/in/namaswi-chandarana/) and UX designer [Tina Gada](https://www.linkedin.com/in/tina-gada/) to show how they built the EB1A Xpert bot, an iOS chatbot grounded with retrieval augmented generation (RAG). The takeaway: the hard parts were hallucinations and rate limits, and both had boring, effective fixes.

It is a three-person, three-discipline talk: AI backend, mobile client and user experience, each presenter covering their slice.

## Why not just ask a general-purpose LLM?

Because it made things up. Virmani describes early testing where answers to EB-1A questions were simply wrong, which is not what you want from a tool people use to plan an immigration case. The fix was grounding. The team scouted good-quality documentation on the various aspects of EB-1A, fed it into a retrieval system, and built the classic four-box flow: the user asks, the retrieval system fetches the relevant passages, those passages augment the prompt, and the LLM answers from them.

"the model is not using its own intelligence, but it's using the intelligence from the retrieved information that we have given to the model using a document," Ankit Virmani said at Conf42 Platform Engineering 2024. That is the whole point of RAG in a domain where accuracy matters more than eloquence: you choose the corpus, so you can predict what kind of answers come back.

The team deliberately stayed neutral on which LLM sits behind it. Chandarana says they experimented with several and picked a popular one on ease of integration, response quality and accuracy.

## What does the stack look like?

The client is native iOS: Swift, SwiftUI and The Composable Architecture (TCA). The server is Node.js, handling authentication, receiving chat requests, doing prompt engineering so the RAG output comes back in the format the app expects, polling the model while it works, then cleaning up the response before it goes to the phone.

The most useful engineering detail is about rate limits. Requests to the model kept failing because the API tier had per-minute token limits, and repeated requests blew through them. Chandarana's fix was the one every SRE will nod at: "we added an exponential backoff to our backend," Namaswi Chandarana said at Conf42 Platform Engineering 2024. Response times dropped from 10-15 seconds to around five to seven, and the error rate went down with them. She is candid that two to three seconds is the real target and they are not there yet.

## Can UX make a slow model feel faster?

Gada's part covers what a designer does when the backend has a five-second floor. She started with user interviews with prospective applicants, did competitive analysis of ChatGPT and custom GPT apps to borrow familiar UI patterns, and worked with development on how to show response time in the interface. First-time users land on a dashboard of the questions research said people ask most; answers come back as a summary plus bulleted next steps. She also built the brand guidelines and design system from scratch, with colour contrast and accessibility checked throughout.

## What is still missing?

The team lists its own gaps: no in-app way for users to give detailed feedback, iOS only for now (Android and web are planned), and US-only release even though applicants can be anywhere. Next on the list are auto-generated action items, voice input, and reminders tied to those to-dos.

## Who should watch

Small teams building a domain-specific RAG chatbot on a mobile client, especially if you are about to hit your first token-per-minute wall. It is an overview of approach rather than a code walkthrough; the presenters say outright they kept the specific model and tooling out of it.

## Related Conf42 talks

- Zain Hasan on [building chatbots with retrieval augmented generation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 Large Language Models 2024.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations).
- Samuel Baruffi on [serverless apps with Amazon Bedrock](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock) at the same event.

[Watch Ankit Virmani's talk](https://www.conf42.com/Platform_Engineering_2024_Ankit_Virmani_Namaswi_Chandarana__Tina_Gada_conversational_personalized_ai)

[Watch the talk on YouTube](https://youtu.be/xjrKGmYO2Qk).

## Watch the talk

[Intelligent Conversational System for Personalized EB-1A Guidance and Self-Discovery Using AI](https://www.conf42.com/Platform_Engineering_2024_Ankit_Virmani_Namaswi_Chandarana__Tina_Gada_conversational_personalized_ai) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
