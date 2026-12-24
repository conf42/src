# Assume the model is vulnerable and design around it

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/owasp-llm-top-10-risk-tour

In short: Eugene Neelou (OWASP Foundation) at Conf42 LLMs 2024 on ten LLM security risks, from jailbreaks and denial of wallet to model theft and poisoned supply chains

Researchers cloned a high-value ChatGPT model for a few hundred dollars, against the tens of millions it took to train. That is one of ten risks Eugene Neelou packs into a short talk at Conf42 LLMs 2024. Neelou, who co-authored the OWASP Top 10 for LLM security and coined the term MLSecOps, gives a fast tour of how LLMs widen the attack surface, and ends with one piece of advice that covers all ten: treat the model as vulnerable and build the controls around it.

He calls it a gentle introduction and means it. Each risk gets a scenario and the business consequence, not a mitigation playbook, and he says plainly that the format leaves no room for solutions.

## What can attackers do to the model itself?

**Jailbreaks** get past the safety filters vendors put on chat apps, using techniques from language switching to data format tricks to persuasive negotiation with the model. For a general chatbot that means bad press. In regulated or mission-critical use, worse.

**Prompt injection** goes after the system prompt, the instructions users never see. Extract it and a competitor gets the brains of your app: business processes, confidential documents, pricing. If the model reads external files or web pages, the instructions can be planted there. His example is a good one: "Imagine a resume that tricks a recruiting LLM into giving the highest possible rating to this resume."

**Data poisoning** is easier than it sounds. Tampering with an internet-scale dataset is hard without internal access, but creating thousands of fake accounts that send millions of chat messages, benign one at a time and malicious together, can shape a model trained on chat history. The result ranges from worse quality to backdoors that bypass content filters.

## What about availability and IP?

**Denial of service** can come from a single crafted file that triggers expensive processing. Its cousin, **denial of wallet**, simply floods the app with API calls, and Neelou says it can exhaust a budget in minutes or hours.

**Model theft** turns that traffic into an asset: send millions of carefully chosen prompts, collect the answers, train a near-identical copy. The cheap ChatGPT clone came out of exactly that. **Data leakage** uses the same interrogation to pull out memorised secrets, such as IP or customer details, and he notes companies rank it as their top worry.

## Where does the model hurt the rest of the system?

**Insecure output** is the risk that doesn't need an attacker. Copilots generate vulnerable code and insecure configs, and models hallucinate package names. Attackers already register the frequently hallucinated names and fill them with malicious code.

**Insecure plugins** extend the attack surface: a sales-analytics plugin with loose database permissions leaks customers' financial details, and a plugin that fetches URLs can be used much like a classic SSRF to pivot into the infrastructure. **Insecure agents** are worse, because they act. An email-triage agent that auto-replies can be told to send attackers sensitive data, leak the contact list or mail phishing to everyone. The same goes for coding copilots with repo access and DevOps agents holding cloud permissions, and the damage scales automatically.

Finally the **supply chain**: public models, datasets and libraries that can be compromised so the app looks normal while someone else steers it. He calls it one of the most critical and stealthy risks.

## The one piece of advice

Since LLMs, like other ML models, are inherently open to adversarial attacks, the fix is architectural. As Neelou said at Conf42 LLMs 2024: "It is crucial to assume LLM vulnerability and design applications with this in mind, implementing safety guardrails and security controls around vulnerable but useful models." Look at the whole system, not only the model or the dataset.

## Who should watch

Anyone who needs the LLM threat model in one short sitting: engineering managers, product owners, security people new to ML. Practitioners who already know the OWASP list will want the talks below for the hands-on side.

## Related Conf42 talks

- Pranav Shikarpur on [getting AI to do the unexpected](https://www.conf42.com/Large_Language_Models_LLMs_2024_Pranav_Shikarpur_ai_unexpected_getting), with live attacks and defences, at the same event.
- Joshua Arvin Lat and Sophie Soliven on [building an LLM vulnerability scanner](https://www.conf42.com/Large_Language_Models_LLMs_2024_Joshua_Arvin_Lat_Sophie_Soliven_vulnerability_scanner_audit) at Conf42 LLMs 2024.
- Manuel Heinkel and Puria Izady on [generative AI security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security) at Conf42 LLMs 2024.

[Watch Eugene Neelou's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security)

[Watch the talk on YouTube](https://youtu.be/4-6vspDuyMI).

## Watch the talk

[Gentle Introduction to LLM Security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
