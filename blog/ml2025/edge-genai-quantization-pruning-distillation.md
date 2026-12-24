# Making generative AI fit on the edge, one bit at a time

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/edge-genai-quantization-pruning-distillation

In short: Sai KR Pentaparthi of ST Engineering iDirect at Conf42 Machine Learning 2025 on quantization, pruning and distillation for low-latency edge GenAI.

Going from FP32 to INT8 can make a model about four times smaller and three to four times faster, and that's before you prune anything. At Conf42 Machine Learning 2025, Sai KR Pentaparthi, principal software engineer at ST Engineering iDirect, where he works on IP satellite network infrastructure, lays out a systematic approach to running generative AI on resource-constrained edge devices: pick the right hardware and runtime, then stack quantization, pruning and knowledge distillation.

This is one of the more technical talks of the event and a solid survey for anyone who has to ship a model to a box with a power budget.

## The edge says no four ways

Pentaparthi starts with the constraints. Edge devices have far less compute, memory and storage than cloud servers. Connectivity is spotty or absent. Many run on batteries or tight power budgets. And the applications (autonomous vehicles, industrial monitoring) want answers now. Demand is growing anyway; he cites an edge AI accelerator market growing at around 39% a year, low latency as the top adoption driver for over 78% of organisations, data privacy for almost 65%, and model optimisation already used in 82% of deployments.

## Hardware and runtime are half the answer

Before any compression, he surveys the hardware: NPUs with 10 to 15 times the energy efficiency of a CPU for typical neural network work, Google's Edge TPUs at up to four TOPS in roughly two watts, mobile GPUs and FPGAs, plus the Jetson, Ryzen AI, Core Ultra and Snapdragon families. The NVIDIA A10 spec sheet makes the INT8 case vividly: 31.2 teraflops at FP32 against 250 TOPS for INT8 on its tensor cores, up to 500 with sparsity.

Runtimes matter as much. In his comparison, TensorFlow Lite wins on hardware support through delegates, ONNX Runtime on raw speed and portability, PyTorch Mobile on developer experience, and Apache TVM on peak performance at the cost of much harder deployment. For LLMs specifically, optimised stacks such as TensorRT-LLM clearly outperform less optimised ones like llama.cpp on the same hardware, and 7B models at INT4 are becoming feasible on edge platforms, though standard benchmarks there are still thin.

## Quantize smart, not uniformly

Quantization gets the most time. Post-training quantization is simple and needs no retraining, just a calibration dataset, and for many models INT8 PTQ costs less than 2% accuracy. Quantization-aware training simulates low precision during training, typically holding degradation under 1.5% at INT8, but needs the training pipeline and data. Dynamic-range quantization picks scaling at runtime. And mixed precision keeps sensitive layers at FP16 or FP32 while pushing robust ones to INT8 or INT4, which he says can reach large compression with under 1% accuracy loss. The practical trick is the sensitivity analysis: find which layers hurt when squeezed and leave those alone.

## Prune, fine-tune, repeat; then teach a student

Pruning removes redundant weights or whole structures. Unstructured pruning gives high compression but sparse matrices that need special support to run faster; structured pruning removes filters or neurons and speeds up ordinary hardware. Iterative magnitude pruning, with fine-tuning between rounds, preserves accuracy best, and the lottery ticket hypothesis offers the theory for why so much of a network can go. Knowledge distillation trains a small student on a big teacher's soft targets, in response-based, feature-based, offline, online and self-distillation flavours. He also points to architectures built for efficiency from the start: MobileNet, ShuffleNet, SqueezeNet and EfficientNet.

The case study ties it together: an edge voice assistant with 98.2% wake-word accuracy, under 0.5% false activations, 87.3% command recognition in noisy environments, a 76 MB footprint (73% smaller than baseline) and 85 ms end-to-end latency.

## Who should watch

ML engineers and embedded developers moving models onto devices. His closing checklist is worth copying: set latency, accuracy, power and size targets first, combine techniques, benchmark on the actual target hardware, and keep collecting real-world data after deployment.

## Related Conf42 talks

- Murali Krishna Reddy Mandalapu on [real-time AI inference at the edge for autonomous vehicles](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge).
- Pradeep Kumar Vattumilli on [edge computing and TinyML for autonomous IoT](https://www.conf42.com/Golang_2025_Pradeep_Kumar_Vattumilli_edge_tinyml_ai).
- Alejandro Cantos with [an introduction to MLOps at the edge](https://www.conf42.com/Machine_Learning_2023_Alejandro_Cantos_introduction_mlops_edge).

[Watch Sai KR Pentaparthi's talk](https://www.conf42.com/Machine_Learning_2025_Sai_KR_Pentaparthi_latency_solutions_genai)

[Watch the talk on YouTube](https://youtu.be/7QdWz6xIBY8).

## Watch the talk

[Edge-Ready GenAI: Engineering Low-Latency Solutions for Resource-Constrained Environments](https://www.conf42.com/Machine_Learning_2025_Sai_KR_Pentaparthi_latency_solutions_genai) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
