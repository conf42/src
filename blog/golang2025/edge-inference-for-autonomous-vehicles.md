# Self-driving cars need inference in the car, not the cloud

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/edge-inference-for-autonomous-vehicles

In short: Murali Krishna Reddy Mandalapu of Renesas Electronics at Conf42 Golang 2025 on edge AI inference for autonomous vehicles, from latency budgets to quantisation.

Every 10 milliseconds of processing delay adds roughly 0.3 to 0.5 metres to a car's stopping distance. That one number from Murali Krishna Reddy Mandalapu, Senior Director of Hardware Engineering at Renesas Electronics, explains why his Conf42 Golang 2025 talk argues that autonomous vehicles must run their safety-critical AI inference on board, with the cloud kept for jobs that can wait.

It is a hardware and ML systems talk rather than a Go talk, and it is a dense tour of where the compute budget in a self-driving car goes.

## The data firehose and the deadline

Murali frames the problem with three pressures. Volume: cameras at 30 to 60 frames per second, lidar producing hundreds of thousands to millions of points per frame and radar together generate terabytes of raw data per hour. Latency: the full perception, decision and action pipeline has to complete within 100 to 300 milliseconds to avoid a collision at speed. Variability: computational load can swing by up to 480% between an empty highway and a dense urban intersection, so the architecture has to adapt.

## Consumer GPUs were the wrong tool

The history slide is worth a look. First-generation prototypes used repurposed consumer GPUs that drew up to 300 watts, needed liquid cooling and lost up to 67% of processing time to data transfer. Second-generation automotive-grade accelerators were built for the job, with better performance per watt, less memory traffic through pruning and compression, and reduced-precision compute.

## Hybrid, with the edge owning safety

His comparison of edge and cloud is clear-eyed. The edge answers in 5 to 15 milliseconds against up to 500 for the cloud, keeps working when connectivity drops and keeps sensitive data inside the vehicle. The cloud has orders of magnitude more compute and no power limit, which suits HD map generation and fleet learning. The industry has converged on a hybrid in which mission-critical perception and control stay on the vehicle.

## Make the model smaller before you make the chip bigger

The practical core is model optimisation:

- **Quantisation** from 32-bit floats to 8-bit integers: four times smaller weights, with an accuracy loss he puts at about 1.2%, and 8-bit operations using far less energy than floating point.
- **Pruning** of parameters that contribute little, with structured pruning giving large efficiency gains and around 2% accuracy loss after fine-tuning.
- **Knowledge distillation**, where a large teacher model trains a compact student with many fewer parameters.
- **Hardware-aware neural architecture search**, which models memory access and operator timing for the target chip.

He also describes multi-stage perception, where cheap region-proposal networks run first and the expensive classifier only looks at regions of interest.

## Neuromorphic and event-driven sensing is next

The forward-looking section covers event-driven processing, which handles changes instead of full frames and cuts power sharply, and neuromorphic processors that combine memory and compute in neuron-like structures at a few hundred milliwatts. He ends on distributed AI, continuous learning with small, safety-aware updates, and federated learning across fleets.

## Who should watch

Engineers working on embedded ML, robotics or automotive software who want a map of the latency budget and the optimisation toolbox. If you came for Go code, there is none; if you came for why the deadline shapes everything, it delivers.

## Related Conf42 talks

- [Rajesh Kamisetty on AI-driven safety for autonomous vehicles](https://www.conf42.com/Internet_of_Things_IoT_2024_Rajesh_Kamisetty_ai_safety_autonomous).
- [Madhu Niranjan Reddy Puduru on edge AI for smart cameras](https://www.conf42.com/Internet_of_Things_IoT_2025_Madhu_Niranjan_Reddy_Puduru_vision_edge_processing), image processing without the cloud.
- [Anushree Nagvekar on quantum-enhanced edge AI](https://www.conf42.com/Quantum_Computing_2025_Anushree_Nagvekar_quantum_edge_ai) for embedded systems.

[Watch Murali Krishna Reddy Mandalapu's talk](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge)

[Watch the talk on YouTube](https://youtu.be/UQW3y8rZuKw).

## Watch the talk

[Optimizing Real-Time AI Inference at the Edge: Accelerating Autonomous Vehicle Safety and Efficiency](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
