# A Hugging Face agent is an LLM that writes three lines of Python

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/huggingface-agent-octopus-custom-tools

In short: Darya Petrashka (SLB) at Conf42 Python 2024 on building a Hugging Face Transformers agent, chaining its curated tools and adding a custom one

An LLM is bad at writing a whole script and good at writing three or four lines of code. Hand it a box of well-described tools and those few lines are enough to caption an image, translate the caption and read it out loud. At Conf42 Python 2024, Darya Petrashka, Data Scientist at SLB, built a Hugging Face Transformers agent live in a Colab notebook, chained its predefined tools, ran into a Spanish voice that did not sound Spanish, and fixed it by writing her own tool.

It is a hands-on introduction to the agents API that shipped in Hugging Face Transformers, with the notebook, slides and links in her GitHub repository, dashapetr/hf_agents.

## What is an agent, and what is a tool?

In her framing, an agent is an LLM you prompt to perform a set of tasks, with access to a toolbox. A tool is deliberately small: a single function with a name and a description, each dedicated to one very simple task, like a hammer that is for nails. Ask the agent to read the content of an image out loud and it works out that it needs the image captioner first and the text-to-speech tool second, writes the code, and runs it in a Python interpreter.

Why care? Prompting instead of coding, and chained output: generate an image, edit it, caption it, translate the caption, voice it, with each output saved as a variable and passed to the next step.

## Setup is a token and a few lines

Prerequisites: a Hugging Face token (a free read token is enough), and in her case an OpenAI API key, because she drives the toolbox with the OpenAI agent. Install the latest transformers, log in, initialise the agent, and `agent.run()` takes a natural-language prompt plus variables such as an image.

Her first demo captioned a breakfast photo as a plate of food with eggs, bread and a cup of coffee. The agent prints its reasoning, the tool it picked and the code it generated before running it, which makes it easy to see what it actually did.

## The curated toolbox

The predefined tools built on transformers models:

- Document question answering (Donut) and text question answering (Flan-T5)
- Image question answering (BLIP) and image segmentation (CLIPSeg)
- Speech to text (Whisper), zero-shot text classification and summarisation (BART)
- Translation via Meta's No Language Left Behind model

The transformers-agnostic ones include a text downloader that is just a Python script fetching a URL, plus Stable Diffusion flavours for text to image, image transformation (her example: add a rock to the picture) and text to video.

One practical warning from testing: NLLB claims around 200 languages, but through the agent not all of them worked, some threw errors, so she kept a list of roughly 80 that did. Check your language before you build on it.

## When the built-in voice fails, grow another leg

Her translated Spanish caption, voiced by the default text-to-speech tool, came out as English pronunciation of Spanish words. She tried running translation and voicing separately; no better. So she wrote a custom tool.

She pictures the agent as an octopus whose legs are tools, and you can keep adding legs. The recipe: write a plain function around the Google text-to-speech library (gTTS) that takes text and a language code, then subclass the `Tool` class from transformers with a name, a description the agent reads to decide when to use it, input and output descriptions, and a `__call__`. She used the langcodes library to turn the language name Spanish into the code gTTS expects, re-initialised the agent with the new tool, and the same caption finally sounded Spanish. Custom tools can also be pushed to the Hub for others to use.

## Is it production-ready?

Her own verdict is honest. As Darya Petrashka said at Conf42 Python 2024: "Agents are still experimental, they still a little bit brittle for many use cases, especially when it comes to some complex prompting with different steps." Expect unexpected output, practise your prompts, and try other LLMs (including open source ones) as the agent. For broader agent frameworks she points to LangChain and Amazon Bedrock.

## Who should watch

Python developers who want a gentle, practical first look at tool-using agents, with every step visible in a notebook. If you already build agents with function calling, the custom-tool section is the part worth your time.

## Related Conf42 talks

- Julien Simon on [Hugging Face](https://www.conf42.com/Machine_Learning_2022_Julien_Simon_hugging_face) at Conf42 Machine Learning 2022.
- Jonathan Harel on [the rise of AI agents](https://www.conf42.com/Machine_Learning_2024_Jonathan_Harel_rise_ai_agents) at Conf42 Machine Learning 2024.
- Anna Gutowska on [customising AI agents](https://www.conf42.com/Python_2025_Anna_Gutowska_ai_agents_customizing) at Conf42 Python 2025.

[Watch Darya Petrashka's talk](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent)

[Watch the talk on YouTube](https://youtu.be/VL0tKhMTFw4).

## Watch the talk

[Unlock the Power of LLM: Build a HuggingFace Agent](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
