# Self-hosting Llama 2 for a marketplace assistant, and the GPU bill

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/self-hosting-open-llms-gpu-bill

In short: Bongani Shongwe (Adevinta / eBay) at Conf42 Large Language Models (LLMs) 2024 on what self-hosting Falcon and Llama 2 costs next to a paid LLM API

Self-hosting an open LLM sounds like the way out of API bills and vendor lock-in, until you try to rent a GPU in Europe. At Conf42 Large Language Models (LLMs) 2024, Bongani Shongwe, Senior Data Engineer at Adevinta / eBay, reported his team's experiment replacing GPT-3.5-turbo with self-hosted Falcon and Llama 2 for a conversational search assistant, and why the honest conclusion was to start small and offload gradually.

It is an experience report with real numbers, which makes it more useful than most build-versus-buy slides.

## The product behind the experiment

Adevinta runs classified marketplaces such as Leboncoin in France, Kleinanzeigen in Germany, Marktplaats in the Netherlands and Kijiji in Canada: 25+ marketplaces, 2.5 billion monthly visits, around 5,700 employees. The team was building a conversational search assistant, headed for A/B testing on Leboncoin, that helps a user go from "ford focus or fiesta" to a narrowed search by asking about model year, fuel type and transmission. Behind it, two GPT-3.5-turbo calls: a conversation LLM that talks to the user, and an extraction LLM that summarises the preferences from the history and feeds them to the search API.

The paid API had downsides: slow onboarding while providers rationed access, a new line item in the budget, and extra latency from calling outside Adevinta's infrastructure. Self-hosting promised privacy and compliance, customisation, control over quality of service, and no lock-in.

## Hugging Face, TGI and a GPU hunt

They started with Falcon 7B to learn the deployment, found it lacked depth for the assistant, and moved on to the chat-tuned Falcon 40B and Llama 2 70B, both with the multilingual support a multi-country marketplace needs. Serving was Hugging Face's Text Generation Inference (TGI): a Docker image that downloads the weights and serves them, with tensor parallelism, continuous batching, token streaming, bitsandbytes quantisation, and OpenTelemetry and Prometheus for tracing.

The hard part was hardware. On Google Cloud they could not get GPUs in European or North American regions and found spot capacity only in East Asia and the Middle East. The A100 80GB was the card everyone wanted and almost nobody could get, so they settled on the A100 40GB. GKE looked attractive for autoscaling, but deployments took long or never came up, and the largest GPU node they could get was 12 GB. They fell back to VMs.

## What the experiments showed

A VM with one GPU gave short latency and quick deployment but capped the maximum tokens at the GPU's memory. Several GPUs gave more memory and longer outputs, but slower start-up and higher latency, which the team put down to I/O between the GPUs. Longer, more complex prompts are slower; shorter, vaguer ones invite hallucination.

Max output tokens mattered most. At 256 both models were adequate, though Llama 2 sometimes cut off mid-sentence. With more tokens, Falcon's responses grew and it "started to hallucinate, appearing to have a conversation with itself." Llama 2 gave fuller answers but latency rose sharply. Both coped with French when the system prompt asked for it; mixed English and French conversations stuck to French, and Falcon hallucinated more in French. And the prompts from the GPT-3.5 version did not transfer. "We found out there's no one to one switch between using different models," Bongani Shongwe said at Conf42 Large Language Models (LLMs) 2024.

## The bill

One A100 40GB VM (12 vCPU, 85 GB memory, 500 GB disk) came to US$2,791.02 a month. The A100 80GB setup the tests pointed towards was US$4,129.07 a month, for a single instance, before networking, people and maintenance. Scaling out multiplies that. Meanwhile OpenAI cut GPT-3.5-turbo prices, and fine-tuning the hosted model sped up its responses, which removed two of the original reasons to leave.

His recommendation: a lightweight model such as Falcon 7B is fine for internal use. Keep the enterprise API, move functionality to your own model piece by piece, and stop when you reach the balance that suits you.

## Who should watch

Teams writing a build-versus-buy memo for LLM serving, and anyone who assumes open weights mean cheap inference. The GPU availability story is the part most people learn the hard way.

## Related Conf42 talks

- Michael Yuan on [self-hosted LLMs across devices and GPUs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Michael_Yuan_Selfhost_LLMs_on_Macacross_devices_Fast_and_Efficient) at the same event.
- Joshua Arvin Lat and Sophie Soliven on [self-hosted open-source models](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source) at Conf42 Machine Learning 2024.
- Marcin Szymaniuk on [the hidden costs of AI chats](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business), including why open-source LLM cost maths is harder than per-token pricing.

[Watch Bongani Shongwe's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bongani_Shongwe_opensource_llm_running)

[Watch the talk on YouTube](https://youtu.be/XFSdVb479T4).

## Watch the talk

[Running an open source LLM](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bongani_Shongwe_opensource_llm_running) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
