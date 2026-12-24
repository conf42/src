# Catching IP infringement at scale - keywords first, embeddings second

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/ip-protection-keyword-search-then-embeddings

In short: Hemang Shah of Amazon at Conf42 Golang 2025 on detecting IP infringement with ML, from hybrid search and YOLO logo detection to Go pipelines.

If you need to find every knock-off Nike Air Jordan across 500 million web pages, don't start with embeddings. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Hemang Shah](https://www.conf42.com/Golang_2025_Hemang_Shah_machine_learning_cloud), a software developer at Amazon who builds ML systems for spotting intellectual property infringement, laid out the pipeline his field converges on: cheap keyword search to shrink the haystack, embedding search to find the needle, then specialised models to decide whether the needle is actually stolen.

It's a survey talk more than a code talk, and Go shows up at the end as the glue for streaming. The value is in how cleanly it splits a messy problem into stages you can reason about.

## Discovery and detection are two different jobs

Shah frames IP protection as a two-step process. Discovery finds where your logo, character or text appears. Detection decides whether that use is fraudulent. Mixing the two is how you end up running a vision transformer over the entire internet.

The motivation is volume. He described the industry as historically manual, with a human reviewer handling a hundred to two hundred cases an hour, while an ML system can process on the order of a hundred thousand occurrences in the same hour. Machines are good at repetitive pattern recognition, and logo matching is about as repetitive as it gets.

## Keyword search buys throughput, embeddings buy context

Keyword search is fast and cheap: hundreds of millions of documents in a fraction of a second, with no idea what any of them mean. Embedding search understands context but burns compute, and at billion scale it gets slow.

The gold standard, in his telling, is a hybrid. His worked example: filter 500 million pages down to the ones mentioning shoes or a synonym (say 10 million), then embed product images of Air Jordans and run a nearest-neighbour similarity search over that subset. What's left is a few thousand pages with lookalike shoes. Each stage does the work it is cheapest at, which is the whole trick.

## Pick the smallest model that answers the question

For images he splits the problem three ways:

- **Logos**: fine-tune a pre-trained YOLO model on annotated logos. These are light enough to serve tens of thousands of requests per second, and he cited accuracy in the high nineties.
- **Copyrighted characters and visual trademarks**: vision transformers and visual language models. Bigger and slower, but far more precise with low false-positive rates.
- **Manipulated copies of an artwork**: no multimodal model needed. Plain image embeddings plus cosine similarity tell you when something is your asset with a few tweaks.

Text gets the same treatment: embedding models for plagiarism and copied books, normalisation plus similarity search for brand-name knock-offs (his example is "Abibas" against Adidas), and multilingual LLMs to catch the same trademark used in another language.

## Four ways to make the models fit the hardware

The infrastructure section is a compact refresher on serving tricks: model parallelism (split layers across GPUs and chain them), data parallelism (pack several copies of a small model onto an underused GPU and batch requests), model sharding (split the model and the input tensor, then concatenate outputs), and quantization (drop weights from 32-bit to 16-bit floats to cut size and memory). He also argues the cloud wins for bursty GPU workloads, because an on-prem GPU idling between jobs is an expensive heater.

## Where Go fits

Go's role is the streaming layer: a Kafka consumer in Go reacting to incoming records and calling PyTorch or TensorFlow backends over gRPC, packaged as containers for something like Amazon ECS. Goroutines and channels give you the concurrency, and the result can turn batch-style asynchronous jobs into near-real-time processing.

## Who should watch

Engineers building content moderation, trust and safety, or brand protection pipelines, and anyone who keeps reaching for a large model where a filter would do. If you want Go internals, this isn't that talk; the Go part is a short closing section.

## Related Conf42 talks

- [Vector Ops: How to run vector embedding-powered apps in production](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) by Daniel Svonava at Conf42 Machine Learning 2023, for the embedding half of the pipeline.
- [Object Detection using Transformers and CNNs - A Drone Case Study](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study) by Eduardo Dixo at Conf42 Machine Learning 2021, on the CNN versus transformer trade-off.
- [Go Big with Apache Kafka](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) by Lorna Mitchell at Conf42 Golang 2021, for the Go and Kafka plumbing.

[Watch Hemang Shah's talk](https://www.conf42.com/Golang_2025_Hemang_Shah_machine_learning_cloud) or the [YouTube recording](https://youtu.be/gG1uvjB9ci0).

## Watch the talk

[Scalable and Cost-Effective Machine Learning Framework for Intellectual Property Protection in the Cloud](https://www.conf42.com/Golang_2025_Hemang_Shah_machine_learning_cloud) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
