# Your simple GPT-4 Turbo chatbot costs $50k a month

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/genai-chatbot-cost-security-trends

In short: Michal Mikolajczak (datarabbit) at Conf42 Machine Learning 2024 on GenAI's real costs, privacy, jailbreaks, small models and the AI Act

A chatbot with 1,000 daily users sounds modest until the invoice arrives. At Conf42 Machine Learning 2024, Michal Mikolajczak, Founder and CEO of the ML software house datarabbit, ran the numbers: about $3,000 a month on GPT-3.5, and beyond $50,000 a month for the same bot on GPT-4 Turbo, the model inexperienced teams tend to start with. His talk is a field report on the challenges his team hits shipping LLM applications, and the trends that are slowly fixing them.

A broad survey, at its best when specific: the cost model, the self-hosting maths, the jailbreak gallery.

## Why can't LLMs just answer the question?

He opens with the basics for newcomers: a foundation model is still a machine learning model, trained on roughly internet-scale data, adapted through fine-tuning or in-context learning. Then the failure modes. Tokens mean a model can't reliably reverse his name. Ask for a random number and you mostly get 42. And ask why Conf42 is "always happening in China instead of France" and you get several plausible, entirely invented reasons. The serious versions: the lawyer who filed ChatGPT's fabricated case law and, he says, lost his licence, and DPD's chatbot, released without guardrails, writing poems about why DPD is the worst delivery company in the world.

His test for all of it is the one for any ML model: errors are a given, so is it useful enough for the product?

## Where does the business value come from?

Not from chatting. The use cases are broad (code support, content generation, game quest writing, Bash-to-PowerShell translation, chatbots that book meetings) but the value comes from connecting the model to private company data and tools. His team's internal assistant answers who handles reimbursements and what the company's encryption standard is, which no model was trained on. Hence the reference architecture: an agent orchestrator with tools like calculators, code interpreters, web search and knowledge bases.

## API or self-hosted?

Commercial APIs (OpenAI, Anthropic's Claude, Amazon Bedrock, Google Gemini) are easy and pay-per-use, but you don't control the model: an update can quietly break your use case, fine-tuning is limited, and data privacy worries block projects. Open-source models such as Llama and Mistral give you full control and privacy, and leave you running the infrastructure. A consumer GPU like the RTX 3090 or 4090 has 24 GB of memory, not enough to load Llama 2 even in its smallest 7-billion-parameter version at full precision.

Quantization is the standard way out, from 32-bit floats down to 16-bit, int8, int4 or lower, with less memory and faster arithmetic. Push too far and quality falls off a cliff: they tried going below int4 on one project, and "It was very cool before, now it became a drooling dummy," Michal Mikolajczak said at Conf42 Machine Learning 2024.

The cost model behind the headline: 1,000 users a day, 25 interactions each, 22 working days a month, 7,000 input tokens per call (the whole conversation kept in context) and 1,000 output tokens.

## Is the privacy problem going away?

Partly. Providers such as Microsoft with OpenAI and Amazon now promise no storage or logging of prompts and outputs and private network connections inside AWS; two of his medical clients, after analysis, were fine sending data to an LLM on Amazon. Banks and hospitals that still won't are why small language models are a trend: under roughly seven or eight billion parameters, cheap to fine-tune, and small enough for laptops and phones. He demos Microsoft's Phi-3 running locally in about 3.5 to 4 GB.

## Why are hackers excited about GenAI?

He cites a survey where over 40% of hackers expect GenAI to increase vulnerabilities and more than half expect GenAI tools to become major targets. The gallery: the grandma napalm jailbreak, a Chevrolet dealer's chatbot agreeing to sell a car for one dollar as a legally binding offer, an airline chatbot whose hallucinated discount a tribunal held the company to, hidden white text on a web page turning Bing into an Amazon gift voucher scam, and an image with an invisible message telling a vision model to advertise a 10% sale at Sephora. Security for LLM apps, he says, is still very green.

## What's coming?

Better and cheaper models, longer context windows (from 2,000 tokens to several Harry Potter books, sometimes replacing RAG at a higher price), agents and tools as the default, multimodal models in both directions, and regulation catching up: the US executive order of late 2023 and the EU AI Act, with its prohibited practices, risk management, documentation and watermarking duties. His advice: talk to a lawyer before you deploy.

## Who should watch

Tech leads and CTOs scoping their first LLM product and needing a reality check on cost, privacy and security. Practitioners who already run LLMs in production will know most of it, but the cost model is worth stealing for your next budget meeting.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [self-hosted open-source LLMs](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source) at Conf42 Machine Learning 2024.
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 LLMs 2024.
- Anmol Agarwal's [beginner's guide to adversarial machine learning](https://www.conf42.com/Machine_Learning_2024_Anmol_Agarwal_beginners_guide_adversarial) at Conf42 Machine Learning 2024.

[Watch Michal Mikolajczak's talk](https://www.conf42.com/Machine_Learning_2024_Michal_Mikolajczak_unveiling_tomorrow_generative)

[Watch the talk on YouTube](https://youtu.be/-9sf6LBd6v0).

## Watch the talk

[Unveiling Tomorrow: Exploring the Frontiers of Generative AI](https://www.conf42.com/Machine_Learning_2024_Michal_Mikolajczak_unveiling_tomorrow_generative) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
