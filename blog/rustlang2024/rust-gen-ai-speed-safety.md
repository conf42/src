# Rust for Gen-AI: adopt it where the latency lives

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/rust-gen-ai-speed-safety

In short: Karan Khanna (Coupang) at Conf42 Rustlang 2024 on why Rust's speed and memory safety fit Gen-AI, and where to adopt it step by step

You do not have to rewrite your AI stack in Rust, and Karan Khanna of Coupang does not suggest you should. At Conf42 Rustlang 2024 he maps the usual pain points of Gen-AI applications (memory, concurrency, latency) onto what Rust is good at, and says to start with the parts that hurt.

He opens by saying the talk reflects his own personal views, and it reads like it: a broad, honest tour more than a benchmark. It is a good first talk on why anyone would put Rust next to a model.

## First, the Gen-AI building blocks

Khanna splits a Gen-AI system into foundation models, inference code, data pipelines and APIs or libraries. Inference code is the bridge between the model and the application: input processing, encoding, decoding and managing generation. Data pipelines format what goes into the model and what comes out. Most of these blocks are also offered as managed services, from Vertex AI to SageMaker.

That decomposition matters because Rust does not have to win everywhere. It only has to win in one of the boxes.

## The four pains: speed, safety, scalability, efficiency

His list of technical challenges in building and running AI applications: memory leaks, huge data, very low latency, a computational resource crunch, and integrations. He boils it down to one line: "In a nutshell, Gen AI challenges are speed, safety, scalability, and efficiency."

Then the mapping. Rust is known for memory efficiency and safety, and memory is where large models hurt. Rust compiles to machine code through LLVM, so it can beat languages that depend on interpreters or virtual machines, which he names as Python. Its compile-time checks prevent null pointer dereferencing, buffer overflows and data races, and its ownership model suits safe concurrency for pre-processing and parallel inference.

## You can adopt it one component at a time

The sharpest practical point is interoperability. Rust works with C and Python, so teams can bring it into existing pipelines slowly. As Khanna said at Conf42 Rustlang 2024: "This makes it possible to incrementally adopt Rust for performance critical parts of the system without needing to rewrite entire projects." He mentions pyo3 for Python bindings and FFI for the rest, and says portability helps with edge devices where resources are limited.

## One concrete case: Polars

His case study is Polars, a data analysis library written in Rust, which he says has been benchmarked at around 30x the performance of Pandas, "which is written in Python." That is his number from the talk, not one we checked, and it is the only benchmark he shows.

## Where the ecosystem stands

Khanna is candid that things are still maturing. He lists bindings for PyTorch, TensorFlow and Hugging Face tokenizers, Linfa for classical machine learning, Burn for deep learning, and Tangram for training elsewhere and deploying with Rust. Against that, he names a steep learning curve, tooling that can improve and a community that is vibrant but still missing things.

His closing bet is on real-time, embedded, IoT and large-scale applications, where low latency and heavy computation meet. He frames the immaturity as an opening: "Since Rust is not yet mainstream for AI, this presents the opportunity for growth and adoption."

## Who should watch

- Rust developers who get asked "so, can it do AI?" and want an organized answer.
- Python-heavy ML teams with one hot path, such as inference or data prep, and a curiosity about moving only that.
- Anyone who needs a quick vocabulary of Gen-AI parts (foundation models, inference code, pipelines) before a design discussion.

If you want a close look at a specific crate or a profiler session, this is not it. It is an overview with one case study, and it says so by its own scope.

## Pair it with

For the data side that feeds those pipelines, see [Metin Sarikaya's talk on a common data layer for BI and AI](https://www.conf42.com/Rustlang_2024_Metin_Sarikaya_common_business_layer_importance). For a Rust talk that goes all the way down to deployment, see [Deepu K Sasidharan's talk on containerless Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly).

[Watch Karan Khanna's talk](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) on the Conf42 site, or on YouTube below.

[Watch the talk on YouTube](https://youtu.be/xsXiP6xBHIc).

## Watch the talk

[Enhancing Gen-AI with Rust: Leveraging Safety and Performance for Scalable AI Systems](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
