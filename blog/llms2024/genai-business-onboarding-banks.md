# A bank onboarding chatbot that is mostly not a chatbot

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/genai-business-onboarding-banks

In short: Denis Skokov at Conf42 Large Language Models (LLMs) 2024 on shipping GenAI for bank business onboarding with scripted dialogue, OCR and LLM extraction

Opening a business bank account takes about seven days and costs the bank around £400 per customer, and most of that time is spent emailing for a contract that has not expired. At Conf42 Large Language Models (LLMs) 2024, Denis Skokov, chief product officer at a generative AI startup, explained how his team built an assistant that collects and checks onboarding documents for banks, and why the winning design keeps the LLM on a short leash.

It is a product and go-to-market talk with a clear architecture section: useful to anyone selling GenAI into a regulated, risk-averse customer.

## Where the seven days go

Skokov splits know-your-business (KYB) onboarding into six steps: verifying company data in registers, working out the ownership structure from documents, identity verification, sanctions and adverse-media checks, verifying business activity from contracts and invoices, and checking the source of funds from bank statements. Several of those already take minutes thanks to automation. The days hide in two places: back-and-forth clarification (managers go back to clients with questions about three times, and each round can take two days) and manual review of 20+ pages of documents, sometimes contracts of 50 or 100 pages. He puts the serviceable market for this kind of compliance software at $4.3 billion.

## Scripted dialogue, small LLM tasks

The product talks to the customer in a chat, collects documents, extracts their data, runs the checks and writes a compliance report listing discrepancies and the customer's explanations. The compliance officer reads the report and decides, in about ten minutes rather than seven days. The example report flags an invoice paying the client for a supply of pipes while its registered industry is consulting (the client's answer: they are pipe industry consultants) and an office rent that looks suspiciously low.

The interesting part is what the LLM is not allowed to do. An LLM left to run a structured conversation on its own is hard to control, so the dialogue is a hard-coded scenario. The LLM gets small, single tasks: answer this one question about invoice requirements from the knowledge base, or extract these fields from this text. OCR is a separate service, not the LLM, because the quality is higher. Register APIs supply data to compare against what was extracted. "It is mix of chat and hard coded logic," Denis Skokov said at Conf42 Large Language Models (LLMs) 2024, and quick buttons skip the chat entirely where typing adds nothing.

## Integration in a week, not a quarter

Banks have old, complicated architectures, and a proper API integration takes months. For proofs of concept the team embeds its chat in an iframe on the bank's authorised website and emails the finished report and documents to the compliance manager. Rolling that out takes about a week. For the longer term they integrate with the CRM and case-management systems banks already use, such as Salesforce, so the assistant becomes one more step in a flow the bank trusts.

## Answering the four objections

Skokov's table of bank concerns is the most reusable slide in the talk:

- **OpenAI trains on our data.** Not on the corporate API, where data ownership stays with the bank; they bring the policy documents to prove it.
- **Chatbots are unreliable.** True, which is why the dialogue is rigid and answers come only from a checked internal knowledge base. One banker liked the checks but asked for a form instead of a chat.
- **Extraction quality will be low.** Banks remember when reading a new document type meant training on thousands of samples. Show test results and let them try their own documents.
- **Integration is hard.** Offer the instant PoC integration, and plug into the big CRMs for the strategic version.

## The team it takes

Three roles he calls mission-critical. Data scientists, whose job has shifted towards prompt engineering and extraction but who still own dataset quality, labelling and testing. A QA engineer with prompt engineering experience, a role he had not heard of before this project, who tests LLM responses at volume and writes the tools to automate it. And a backend developer combined with DevOps, because a bank will judge the infrastructure as hard as the model.

## Who should watch

Founders and product managers selling LLM features to banks or other regulated buyers, and engineers designing LLM workflows where the model must not improvise. The architecture applies equally to lending, credit and legal due diligence, which he names as the next document-heavy processes.

## Related Conf42 talks

- Vladimir Pesterev on [extracting structured data from images with OCR and LLMs](https://www.conf42.com/Prompt_Engineering_2024_Vladimir_Pesterev_ocr_llm_data) at Conf42 Prompt Engineering 2024.
- Dmitry Kindrya on [whether LLMs revive or replace customer support](https://www.conf42.com/Large_Language_Models_LLMs_2024_Dmitry_Kindrya_customer_support_revolutionizing) at the same event.
- Abigail Haddad on [automated evaluation for RAG chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot), also at Conf42 Large Language Models (LLMs) 2024.

[Watch Denis Skokov's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Denis_Skokov_genai_banking_implementing)

[Watch the talk on YouTube](https://youtu.be/AIg1cvT9ahs).

## Watch the talk

[Implementing GenAI in a banking context: A hands-on approach](https://www.conf42.com/Large_Language_Models_LLMs_2024_Denis_Skokov_genai_banking_implementing) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
