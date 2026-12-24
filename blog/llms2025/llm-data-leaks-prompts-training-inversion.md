# LLMs Leak Through Training Data, Prompts and Inversion Attacks

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/llm-data-leaks-prompts-training-inversion

In short: Balaji Thadagam Kandavel of Cox Automotive at Conf42 LLMs 2025 on how LLMs leak code, data and IP, and the privacy tools and policies that stop it.

The fastest way to leak your source code in 2023 was to paste it into a chatbot. At Conf42 Large Language Models 2025, Balaji Thadagam Kandavel, who works in cloud engineering at Cox Automotive, laid out the three routes by which sensitive code, data and intellectual property escape through LLMs, and the mix of technology and policy that closes them.

It is a concise, policy-minded overview aimed at teams adopting LLMs inside a company, more checklist than lab session.

## Three ways a model springs a leak

Balaji's picture of an LLM is a leaky bucket, and he named the holes:

- **Training data.** Private details such as names or email addresses can sit in a training set unnoticed and resurface later.
- **Prompts.** Users paste in things they should not, from customer records to proprietary code.
- **Model inversion.** Attackers query a model and reverse-engineer data from its outputs.

The prompt route is the one with the famous example. He pointed to Samsung in 2023, where employees leaked proprietary source code by using ChatGPT. He also mentioned a healthcare provider losing patient data and a startup whose IP walked out through careless prompt handling. The lesson he drew is unglamorous: strict input policies and data sanitisation prevent most of the expensive mistakes.

## The privacy toolbox

On the technology side, the talk lists three families of techniques worth knowing:

- **Differential privacy** adds statistical noise so individual records are masked while overall patterns survive.
- **Federated learning** trains on decentralised devices or servers, so raw data never leaves its source.
- **Homomorphic encryption** lets a model compute on encrypted data without decrypting it, which Balaji called a true frontier.

Then come the more practical layers: data privacy vaults such as Skyflow that tokenise sensitive values like card numbers before an LLM ever sees them, and input filters (he cited LLM Shield) that catch personal or proprietary information in prompts in real time. The vault idea is the one most teams can deploy this quarter. If the model only ever sees tokens, there is nothing for it to memorise.

## Policy is the other half

Tools alone "won't cut it", as Balaji put it. His best practices are four: sanitise training data, restrict who can train and use models, audit regularly, and train employees to use AI responsibly. He mapped the regulatory side to GDPR (tricky when a model can memorise personal data), HIPAA for US health records and CCPA for California consumers.

The implementation sequence closes the loop: assess which data is sensitive, choose the protecting tools, set access controls, train staff, then audit for weak spots on a schedule. The talk abstract also frames this as a case for running LLMs in-house and avoiding vendor lock-in; the recording spends most of its time on the controls that apply wherever the model runs.

## Who should watch

Security, platform and compliance people writing their company's first LLM usage policy, and engineering managers who need to explain to their teams why the paste-it-into-ChatGPT habit has to go. If you already run a tokenisation vault and egress filtering, the related talks go deeper on self-hosting.

## Related Conf42 talks

- Pratik Thantharate of Paycor on [averting the perils of data-hungry language models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry) at Conf42 Machine Learning 2024.
- Michael Yuan of Second State and WasmEdge on [self-hosted LLMs across your devices and GPUs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Michael_Yuan_Selfhost_LLMs_on_Macacross_devices_Fast_and_Efficient) at Conf42 LLMs 2024.
- Joshua Arvin Lat and Sophie Soliven on [self-hosted open source LLMs](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source) at Conf42 Machine Learning 2024.

[Watch Balaji Thadagam Kandavel's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Balaji_Thadagam_Kandavel_code_data_security)

[Watch the talk on YouTube](https://youtu.be/Ow79HcviWXM).

## Watch the talk

[LLMs Without Leaks: Keep Your Code, Data & IP Where They Belong](https://www.conf42.com/Large_Language_Models_LLMs_2025_Balaji_Thadagam_Kandavel_code_data_security) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
