# On-device LLMs fix privacy today, but need 30B parameters to beat the cloud

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/on-device-llms-need-30-billion-parameters

In short: Rishab Mehra (Pinnacle) at Conf42 Prompt Engineering 2024 on why on-device LLMs are safer and greener, and what it takes to reach GPT-4o quality locally

A 7-billion-parameter coding model beat an 8-billion general-purpose one at writing Minesweeper, on a laptop, with no internet. Rishab Mehra, Founder and CTO of Pinnacle and previously on on-device machine learning at Apple, used that kind of side-by-side at Conf42 Prompt Engineering 2024 to argue that LLMs belong on the device: it removes the privacy problem by design, cuts the energy bill, and the remaining quality gap closes through specialisation, adapters and hardware that can hold around 30 billion parameters.

## What problems do on-device models solve?

Mehra lists three problems with today's LLMs and tackles two. The first is privacy: the most useful assistants need personal data, often your screen, and you end up trusting both the model provider and the startup in between. The second is carbon. He cites published estimates that training GPT-4 emitted as much as driving 18 million miles in a gasoline car, and that a single GPT-4 query can equal charging a phone 60 times. (The third, models that mimic humans well enough for voice-clone fraud, he leaves for another talk.)

Moving the model onto the device answers both. No network connection, no middleman, and Rishab Mehra said at Conf42 Prompt Engineering 2024: "So there's no privacy risk anymore." The models also have to be small to fit, so they are greener by construction.

## How good are local models right now?

The demos run through Ollama on a MacBook. Llama 3.1 8B writes a passable one-line opener for his own talk; a much larger Llama fails to load at all, eating 32 GB of memory before giving up, which puts the practical ceiling for that machine at roughly 7 to 10 billion parameters. GPT-4o, in the cloud, nails the opener as a baseline.

The coding test is the fun part. Asked for Minesweeper in Python, Llama 3.1 8B produces sensible-looking code that doesn't run; it took Mehra 15 to 20 minutes to fix. GPT-4o's version works first time, and he promptly loses on turn one. CodeQwen 7B from Alibaba, a model tuned for code, produces a game that runs but shows you where the mines are and doesn't end when you hit one. He got it fully working in under five minutes.

The benchmark numbers on his slides back that up:

| Model | Chat / reasoning (MMLU) | Coding (MBPP EvalPlus) |
|---|---|---|
| Llama 3.1 8B | 73.0 | 72.8 |
| Llama 3.1 70B | 86.0 | 86.0 |
| GPT-4o | 88.7 | 87.8 |
| CodeQwen1.5 7B | n/a | 78.7 |

The smaller, specialised model beats the general one of similar size by about six points on coding.

## What already works offline?

He walks through Apple Intelligence on an iPhone in airplane mode. Style transfer (rewrite an email in a friendly tone) works well; proofreading and rewriting are hit and miss, with one rewrite confusing who signed the email. Dictation works flawlessly offline, as does translation once you download the language pack, and notification summaries. Summarising a long email, though, needed the internet. His scorecard: speech-to-text is about as good as the server side, summarisation gets you around 80% of the value, translation is almost there.

## What would make on-device the default?

His bar for the minimum viable product is GPT-4o-level accuracy on the device, and he names the levers:

- **About 30 billion parameters on device.** He thinks 8 to 10 billion is too small to hold enough knowledge, while 60 to 70 billion models already score well and could be compressed down.
- **Deeper specialisation.** "Models need to be more specialized", he says: not just a coding model but a Python model.
- **Adapters** such as LoRA, adding a layer like "games in Python" without training a new model.
- **Better compression** on the software side, plus processing units built for LLMs and faster memory architecture on the hardware side.

If that lands, he expects private, local models for augmented work (your whole work context, nothing sent to a server), therapy, legal help and medical diagnosis, all areas where people hold back data today because they don't trust where it goes.

## Who should watch

Engineers deciding between a cloud API and a local model, and anyone curious how far a MacBook gets with Ollama. The demos are honest about the failures, which makes the benchmark table more convincing.

## Related Conf42 talks

- Max Navrotsky and Oleksandr Gordieiev on [making LLMs work on tiny devices](https://www.conf42.com/Machine_Learning_2025_Max_Navrotsky_Oleksandr_Gordieiev_llms_optimization_devices) at Conf42 Machine Learning 2025.
- Murali Krishna Reddy Mandalapu on [real-time AI inference at the edge](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge) at Conf42 Golang 2025.
- Pradeep Kumar Vattumilli on [edge computing and TinyML](https://www.conf42.com/Golang_2025_Pradeep_Kumar_Vattumilli_edge_tinyml_ai) at Conf42 Golang 2025.

[Watch Rishab Mehra's talk](https://www.conf42.com/Prompt_Engineering_2024_Rishab_Mehra_ondevice_models_ai)

[Watch the talk on YouTube](https://youtu.be/PIqfZwQHjB8).

## Watch the talk

[The Disruptive Potential of On-Device Large Language Models](https://www.conf42.com/Prompt_Engineering_2024_Rishab_Mehra_ondevice_models_ai) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
