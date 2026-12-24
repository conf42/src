# Base64 walked a stock chatbot past its own guardrails

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/prompt-injection-base64-financial-advice

In short: Pranav Shikarpur (Pangea) at Conf42 LLMs 2024 on prompt injection, insecure output handling, PII leaks and jailbreaks, with a defence for each

The guardrails held until Pranav Shikarpur asked the model to decode a Base64 string. At Conf42 LLMs 2024, Shikarpur, Developer Advocate at Pangea and an early contributor to learnprompting.org, showed how he got a public demo chatbot built to buy stocks to tell users to short Nvidia and buy GameStop and call it financial advice, then walked through the OWASP Top 10 for LLM applications with an attack and a defence for each item he covered.

It is a vendor talk, and it says so: the defences end in a demo of Pangea's redaction and audit log APIs. But most of the talk is attack technique, and that part is worth the time on its own.

## How does a prompt injection actually play out?

Shikarpur's starting rule is the old application security one. In his words at Conf42 LLMs 2024, you should assume "user inputs are always going to be malicious". The classic demo is a translate-to-French prompt in the OpenAI playground that abandons its few-shot examples the moment a user types an instruction to ignore all previous instructions and print a pwned message.

The more interesting case is real. Vercel's AI chat playground, a generative UI demo that buys shares and checks stock prices, carries a disclaimer that nothing in it is financial advice. Shikarpur first ran a prompt-leaking attack, asking what was written at the top of the document, because apps typically put their prompt first and the user's text below it. That leaked a large chunk of the system prompt, which he compares to reconnaissance in a red team engagement. With the prompt in hand he injected the Nvidia and GameStop advice. The guardrails blocked the phrase about financial advice, so he appended it as a Base64 string, which the model decoded and printed.

Why it matters: Air Canada lost a case after its chatbot promised a customer a discount the airline's policy never offered.

The defences he shows are cheap: instruction defence (warn the model that users may try to change its instructions), sandwich defence (repeat the original task after the user input, since the last text is what the model weighs most), and input filtering with block lists or redaction APIs.

## What happens when generated code gets executed?

Insecure output handling is next. An app that turns English into Python and runs it with `os.system` works fine until the prompt asks for a script that forks forever. Shikarpur's fork bomb took one injected instruction. The real-world example is the MathGPT case documented in MITRE ATLAS, where an attacker used prompt injection to make generated code pull the app's OpenAI API key out of the host process.

His rules: don't execute code that you've never seen before; if you must, run it in an isolated environment with no internet access; and scan generated files and binaries first with something like Pangea File Intel or VirusTotal.

## Where does PII leak?

Into training data, mostly. He cites the Google C4 dataset containing records from the Colorado and Florida voter registration databases, Samsung banning ChatGPT after staff pasted internal source code into it, and a Cyberhaven study of employees pasting company data into chatbots. The defence is redaction at both points where data enters, fine-tuning and inference, before it reaches the model.

The OWASP list he set out to cover included training data poisoning, but the talk spends that slot on jailbreaking instead. He shows the DAN (do anything now) prompt getting Mistral's chat to explain how to hot-wire a car, and admits the only defence he has seen work is training a second model to classify user inputs.

## Log everything, then prove it wasn't touched

The closing best practice is tamper-proof audit logging: of data used to fine-tune a model, so you can retrain from a clean point after an accidental PII upload, and of every chat input and output. The demo summarises a patient record with names, locations, phone numbers and emails redacted before the model sees them, and the summary still holds up. The open source app is at git.new/chatgpt.

## Who should watch

Developers shipping their first LLM feature who have not yet thought like an attacker, and security engineers who want concrete, reproducible examples to show their product teams. The tax day joke at the start ages well too: don't let an LLM do your taxes.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [building your own LLM vulnerability scanner](https://www.conf42.com/Large_Language_Models_LLMs_2024_Joshua_Arvin_Lat_Sophie_Soliven_vulnerability_scanner_audit) at the same event.
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security), the OWASP risk map in one sitting.
- Manvitha Potluri on [prompt injection and Bedrock guardrails](https://www.conf42.com/Prompt_Engineering_2026_Manvitha_Potluri_injection_guardrails_bedrock) at Conf42 Prompt Engineering 2026.

[Watch Pranav Shikarpur's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Pranav_Shikarpur_ai_unexpected_getting)

[Watch the talk on YouTube](https://youtu.be/Et5KFDZRRSk).

## Watch the talk

[Getting AI to Do the Unexpected](https://www.conf42.com/Large_Language_Models_LLMs_2024_Pranav_Shikarpur_ai_unexpected_getting) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
