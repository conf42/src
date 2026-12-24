# TinyML and edge computing: models in kilobytes, not gigabytes

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/tinyml-edge-computing-primer

In short: Pradeep Kumar Vattumilli at Conf42 Golang 2025 gives a primer on edge computing and TinyML, from quantisation and pruning to microcontroller deployment.

A neural network that fits in a few kilobytes and runs for months on a coin cell sounds like a trick, but it's an engineering discipline with its own toolchain. At Conf42 Golang 2025, Pradeep Kumar Vattumilli gave a primer on edge computing and TinyML: why you'd move inference onto the device, how models get squeezed that small, and what you give up to do it.

This is an introductory talk, about twenty minutes, and Go doesn't come up. Think of it as a first lecture on the topic, useful if you're new to on-device machine learning.

## Compute where the data is

Pradeep defines edge computing as processing at or near where data is generated instead of shipping it to distant servers and back. The gains are latency in milliseconds, continued operation when connectivity drops, and privacy because sensitive data stays local. His examples are the classic ones: self-driving cars that can't wait for a round trip, factory equipment flagging anomalies on the spot, and wearables that analyse vital signs on the device and only transmit critical alerts.

## Three tiers, three budgets

The clearest slide is his comparison of cloud (remote data centres), edge (local gateways or servers) and TinyML (the end device itself):

| Tier | Latency | Power | Memory |
|---|---|---|---|
| Cloud | 100 ms to seconds | Kilowatts | Gigabytes+ |
| Edge | 10 to 100 ms | Watts | Megabytes |
| TinyML | 1 to 10 ms | Milliwatts | Kilobytes |

Each step down trades model size and flexibility for speed, power and independence from the network. Choosing the tier is most of the design decision.

## How a model shrinks to fit

TinyML relies on three compression techniques: quantisation (from 32-bit numbers down to 8-bit or lower while staying above the accuracy you need), pruning, and knowledge distillation. On the software side he names TensorFlow Lite for Microcontrollers, which targets boards with as little as 256 KB of flash. On the hardware side, newer microcontrollers include dedicated machine-learning accelerators.

The development workflow has four steps:

1. Collect representative sensor data that captures the edge cases, and label it carefully.
2. Train at full precision on proper infrastructure.
3. Optimise with quantisation, pruning and distillation until the model fits.
4. Deploy to the target microcontroller and verify speed, power and accuracy in the real world.

Step one is the one teams skimp on, and the one that decides whether step four works.

## What it's good for, and what bites

Applications span healthcare monitoring (fall detection without the cloud), agriculture (soil sensors driving irrigation), manufacturing (vibration and acoustic signatures for predictive maintenance) and consumer wearables with local voice commands. The challenges are equally concrete: very tight memory, compute and energy budgets; accuracy loss under aggressive optimisation; the need for embedded-systems expertise; and exposed devices that invite tampering and model theft.

He closes with trends to watch: federated learning, neuromorphic hardware, energy harvesting for battery-free inference, and compressed transformers small enough for microcontrollers.

## Who should watch

Developers and architects meeting edge AI for the first time, or IoT teams deciding whether a model belongs in the cloud, a gateway or the sensor itself. Embedded ML practitioners will know all of this; the comparison table is still a handy slide for explaining the trade-offs to a product manager.

## Related Conf42 talks

- [Madhu Niranjan Reddy Puduru on edge AI for smart camera IoT devices](https://www.conf42.com/Internet_of_Things_IoT_2025_Madhu_Niranjan_Reddy_Puduru_vision_edge_processing), real-time image processing without the cloud.
- [Sai Prasad Mukala on GPU-accelerated AI at the edge](https://www.conf42.com/Machine_Learning_2025_Sai_Prasad_Mukala_intelligence_edge_gpu), the heavier end of the edge tier.
- [Liam Hampton on taking Go to the edge](https://www.conf42.com/Golang_2022_Liam_Hampton_to_the_edge), if you want the Go angle this talk leaves out.

[Watch Pradeep Kumar Vattumilli's talk](https://www.conf42.com/Golang_2025_Pradeep_Kumar_Vattumilli_edge_tinyml_ai)

[Watch the talk on YouTube](https://youtu.be/uiGGq6Yz6Dw).

## Watch the talk

[Revolutionizing AI Deployment: Harnessing Edge Computing & TinyML for Autonomous IoT Solutions](https://www.conf42.com/Golang_2025_Pradeep_Kumar_Vattumilli_edge_tinyml_ai) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
