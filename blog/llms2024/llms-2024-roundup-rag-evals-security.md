# Conf42 LLMs 2024: RAG grows up, evals get real, and Base64 beats the guardrails

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/llms-2024-roundup-rag-evals-security

In short: The Conf42 Large Language Models (LLMs) 2024 roundup - 28 talks on RAG, hallucinations, evals, LLM security, self-hosting, interpretability and LLMs at work.

[Conf42 Large Language Models (LLMs) 2024](https://www.conf42.com/llms2024) went out on April 11 with 28 talks, at the point where most teams had built their first chatbot and were finding out what it got wrong. The demos were over; the questions were about retrieval that holds up past a toy corpus, how to test something non-deterministic, and how to keep a model from being talked into things. Speakers came from AWS, Weaviate, Vectara, Cloudera, Pathway, OWASP, Accenture, Novartis, ByteDance, Adevinta, Theodo, Pangea, WasmEdge and a good number of independent researchers and founders.

## How do you make RAG hold up?

Retrieval augmented generation was the backbone of the event. [Zain Hasan](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) of Weaviate built a medical chatbot and upgraded it step by step past naive retrieval. [Samuel Baruffi](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) of AWS toured the vector stores AWS offers and Bedrock Knowledge Bases, where RAG becomes a single API call, while [Akanksha Sheoran](https://www.conf42.com/Large_Language_Models_LLMs_2024_Akanksha_Sheoran_growth_Innovation_data), also of AWS, reminded everyone that a GenAI app is still an app that starts in the database.

Two talks covered what happens when the data changes. [Olivier Ruas](https://www.conf42.com/Large_Language_Models_LLMs_2024_Olivier_Ruas_llm_app_forgetting) of Pathway showed that the model cannot forget a wrong fact but a live RAG index can, within seconds of the source being corrected. [Tim Spann](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming) of Cloudera put LLM calls inside streaming pipelines with NiFi, Kafka and Flink, and made the cost-conscious point that not every event deserves a model call.

[Ben Fistein](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ben_Fistein_future_search) of Semantee.ai brought the reality check: semantic search is easy on a demo set and much harder across a catalogue of 1.5 million records. [Marcin Szymaniuk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business) of TantusData listed where vector search alone falls short in business chatbots.

## Is it hallucinating, and how would you know?

[Ofer Mendelevitch](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) of Vectara gave the definition the rest of the event kept circling: "hallucination is when the LLM can actually give you a good response that looks very authentic and looks very convincing, but it's actually wrong," Ofer Mendelevitch said at Conf42 LLMs 2024. His answer is RAG plus a small open model, HHEM, that scores each answer against the sources it was given.

The evaluation talks were the most useful of the day. [Abigail Haddad](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot) of Capital Technology Group treated a RAG chatbot as software that needs unit tests, with written rubrics and an LLM grading the answers. [Ashwin Phadke](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ashwin_Phadke_llm_work_everyone) of Servient argued that leaderboards pick the fashionable model and only your own evaluation set picks yours. [Chris Lele](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chris_Lele_collaborative_content_approach) of ElevateAICoaching.com had Claude and GPT-4 grade each other's drafts, and [Chloe Caron](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies) of Theodo found GPT-4 good at spotting nonsense in movie reviews and much weaker on numeric energy data.

## Can you trust the model with your users?

Security got its own track and earned it. [Eugene Neelou](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) of the OWASP Foundation walked the OWASP Top 10 for LLM applications, including models that hallucinate package names attackers then register. [Pranav Shikarpur](https://www.conf42.com/Large_Language_Models_LLMs_2024_Pranav_Shikarpur_ai_unexpected_getting) of Pangea showed Base64 walking a stock chatbot straight past its guardrails, which is the kind of demo that ends meetings early.

[Manuel Heinkel and Puria Izady](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security) of AWS argued for validating what comes out of the model, not just what goes in. [Joshua Arvin Lat](https://www.conf42.com/Large_Language_Models_LLMs_2024_Joshua_Arvin_Lat_Sophie_Soliven_vulnerability_scanner_audit) of NuWorks Interactive Labs, with Sophie Soliven, built an LLM vulnerability scanner and explained why a non-deterministic target means asking every attack question many times. [Aldan Creo](https://www.conf42.com/Large_Language_Models_LLMs_2024_Aldan_Creo_chatgpt_without_caught) of Accenture came at it from the other side: paraphrasing reduces AI text detectors to roughly a coin flip.

## Running and operating your own models

[Bongani Shongwe](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bongani_Shongwe_opensource_llm_running) of Adevinta / eBay self-hosted Llama 2 for a marketplace assistant and was candid about the GPU bill. [Michael Yuan](https://www.conf42.com/Large_Language_Models_LLMs_2024_Michael_Yuan_Selfhost_LLMs_on_Macacross_devices_Fast_and_Efficient) of Second State & WasmEdge compiled an LLM app to WebAssembly on a Mac and ran the same file on an Nvidia box. [Deepak Karunanidhi](https://www.conf42.com/Large_Language_Models_LLMs_2024_Deepak_Karunanidhi_future_llms_productionization) of Novartis traced productionisation from a twelve-step BERT deployment to a few lines of LangChain.

On operations, [Suraj Muraleedharan](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational) of AWS asked teams to check whether RAG already does the job before fine-tuning on Bedrock, and [Indika Wimalasuriya](https://www.conf42.com/Large_Language_Models_LLMs_2024_Indika_Wimalasuriya_aws_observability_maturity) of Virtusa laid out a three-level observability maturity model for the application around the LLM. [Santosh Nikhil Kumar](https://www.conf42.com/Large_Language_Models_LLMs_2024_Santosh_Nikhil_Kumar_Isolation_levels_partial_failures) of ByteDance contributed a primer on isolation levels and partial failures, the distributed-systems ground any LLM service still stands on.

## What is going on inside the model?

[Boluwatife Ben-Adeola](https://www.conf42.com/Large_Language_Models_LLMs_2024_Boluwatife_BenAdeola_superposition_feature_representations), an independent AI researcher, gave the event's one interpretability talk: superposition, and how a layer of 512 neurons can represent far more features than it has neurons. It is the talk to watch if you want to know why probing a single neuron so rarely tells you anything.

## LLMs at work: support, banking, marketing and DevRel

[Dmitry Kindrya](https://www.conf42.com/Large_Language_Models_LLMs_2024_Dmitry_Kindrya_customer_support_revolutionizing) of ToYou Delivery argued that LLM customer support works when there is always a way out to a human. [Denis Skokov](https://www.conf42.com/Large_Language_Models_LLMs_2024_Denis_Skokov_genai_banking_implementing) built an assistant that collects and checks business-account onboarding documents for banks, with the LLM kept on a short leash. [Venkata Sai Chaitanya Gatreddi](https://www.conf42.com/Large_Language_Models_LLMs_2024_Venkata_Sai_Chaitanya_Gatreddi_revolutionizing_marketing_strategies) toured LLMs for growth marketing, and [Bobur Umurzokov](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bobur_Umurzokov_developer_learning_product) of Ataccama found AI speeds up developer relations work, with the docs bot as the hard part.

## Thanks to the partners

[StarterAI](https://www.starterai.dev/) joined as newsletter partner, with media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com), [bpb online](https://bpbonline.com/) and [Dev It Jobs](https://devitjobs.uk/).

Every talk is on the [Conf42 LLMs 2024 page](https://www.conf42.com/llms2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrBjR6ZR0g0LRq9Fp8c_4HrI). The series returned a year later as [Conf42 Large Language Models (LLMs) 2025](https://www.conf42.com/llms2025).
