# Compile the LLM app on a Mac, scp it to an Nvidia box, and it just runs

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/wasm-makes-llm-apps-portable-across-gpus

In short: Michael Yuan (Second State & WasmEdge) at Conf42 LLMs 2024 on self-hosting LLMs with WasmEdge, LlamaEdge and GaiaNet, one portable Wasm binary per app.

A 9 MB Rust app, compiled and tested on a MacBook against Apple's Metal GPU, copied with scp to a Linux VM on Azure with an Nvidia card and CUDA 12, and started without a rebuild. That demo is the core of the talk Michael Yuan, co-founder of Second State and founder of the WasmEdge project, gave at Conf42 LLMs 2024: WebAssembly as the portability layer that lets you self-host LLM apps on any GPU without dragging Python along.

## Why not just call OpenAI?

His four reasons: one size fits all, with the largest model used even for the smallest task, which also makes fine-tuning hard; it is expensive; you lose privacy and control because the model runs on someone else's server; and censorship and bias, since the hosted models refuse questions based on their providers' policies. The conclusion is that enterprises and users have good reasons to run their own models, on their own devices or in their own cloud.

## Three open source layers

The stack he demos is three projects:

- **WasmEdge**, a CNCF WebAssembly runtime that acts as the operating system layer.
- **LlamaEdge**, built on WasmEdge, a Rust SDK and API server for LLM apps.
- **GaiaNet**, built on LlamaEdge, a RAG API server and node that pairs a model with a knowledge base.

## The one-line chatbot

The first demo is the LlamaEdge quick start: one command on a Mac (Linux and Windows with WSL work too) installs WasmEdge with its LLM plugin, downloads Google's Gemma 2B and starts a local chat UI and API server on port 8080. While recording the video, he got over 60 tokens per second from it, against the three to five tokens per second a human speaks. The 2B model gets a little loose with a request for a one-day trip plan, which he blames on its size: a 7B or larger model answers better.

## What sets LlamaEdge apart?

He knows llama.cpp, Ollama and LM Studio run the same models, so he lists what is different. LlamaEdge supports over 6,000 LLMs on Hugging Face, including embedding models and xAI's 314-billion-parameter Grok. It runs on Nvidia (CUDA, TensorRT), Apple silicon (Metal or MLX), advanced CPUs and ARM NPUs. It can serve a chat model and an embedding model from one server, and force JSON output for function calling. The runtime plus the app is under 30 MB, against 4 GB for the official PyTorch Docker image alone.

The bigger point is that it is a developer platform, not a fixed server. The usual LLM app is an API server, a Python orchestration layer with LangChain or LlamaIndex, a UI and a web server, all held together in Docker. LlamaEdge lets you write the logic into one Rust app with no Python at all. On that dependency he does not mince words: "that Python dependency is actually a nightmare even for very experienced people in this field."

## Splitting dev from ops again

Native apps normally do not travel between GPU architectures, and that is what the Azure demo solves. The app calls the WasmEdge inference API, based on the W3C WASI-NN standard, and gets compiled to Wasm. Ops installs the right WasmEdge runtime and plugin on each node, which pulls in the drivers and inference libraries for that hardware, much as you install the right JVM per platform. On the Nvidia VM the copied binary answered an OpenAI-style API request at close to 100 tokens per second; on CPU alone he estimates about one token per second.

"I think it's time to separate the dev and Ops role all over again," Michael Yuan said at Conf42 LLMs 2024. The Wasm runtime is also a security sandbox that Kubernetes, Docker and OpenShift can manage.

## RAG as a single binary

The last demo is a GaiaNet node. One install command sets up WasmEdge, a Qdrant vector database, a Llama 2 7B chat model, an embedding model and a prebuilt knowledge snapshot made from a Paris guidebook. Asked where Paris is, the node answers from the guidebook, and the log shows the actual prompt with the three retrieved paragraphs. A config file swaps the model, knowledge base or prompt, and the node also exposes an OpenAI-compatible API.

## Who should watch

Platform and ML engineers who want local or edge inference without Python images, and anyone curious how WebAssembly fits AI workloads. The Rust SDK itself is out of scope; he points to the repositories for that.

## Related Conf42 talks

- Joshua Arvin Lat and Sophie Soliven on [self-hosted open source LLMs](https://www.conf42.com/Machine_Learning_2024_Joshua_Arvin_Lat_Sophie_Soliven_selfhosted_open_source).
- Bongani Shongwe on [running an open source LLM](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bongani_Shongwe_opensource_llm_running), also at Conf42 LLMs 2024.
- Deepu K Sasidharan on [going containerless on Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly).

[Watch Michael Yuan's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Michael_Yuan_Selfhost_LLMs_on_Macacross_devices_Fast_and_Efficient)

[Watch the talk on YouTube](https://youtu.be/O0TRkjrDh78).

## Watch the talk

[Self-hosted LLMs across all your devices and GPUs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Michael_Yuan_Selfhost_LLMs_on_Macacross_devices_Fast_and_Efficient) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
