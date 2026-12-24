# Edge ML pays off when you place each workload deliberately

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/edge-ml-placement-decides-the-roi

In short: Minisoft Technologies' Ravi Kumar Amaresam at Conf42 Machine Learning 2025 on where ML belongs between edge devices and multiple clouds.

Sending every sensor reading to a cloud region and waiting for the model to answer is fine until the network blinks or the answer arrives too late. At Conf42 Machine Learning 2025, Ravi Kumar Amaresam, Senior Lead Software Engineer at Minisoft Technologies (after 15 years at IBM), argued that the return on ML investment depends on placement: inference at the edge where latency or connectivity demands it, training in the cloud, and a multi-cloud layer that keeps the two connected.

The talk is short and structured as a playbook, with two case studies and a placement framework you can borrow.

## Why the edge, in numbers

Amaresam contrasts centralised cloud ML, which brings latency and bandwidth costs, with edge ML running inference on or near the device. The benefits he cites are concrete: up to 60% lower maintenance costs and latency cut from over 300 milliseconds to 14. The point he calls most important is quieter: edge systems keep working when the cloud link drops. A factory line doesn't stop because a WAN circuit did.

## Two case studies

**Healthcare point-of-care analytics.** A provider's patient data was overwhelming its network. Moving lightweight models on site allowed real-time processing of vital signs, and federated learning let the models improve without centralising sensitive data, so critical events were detected sooner.

**Manufacturing predictive maintenance.** Unplanned downtime is expensive. Anomaly detection models running on local factory sensors spotted issues days before failure, and the manufacturer cut maintenance costs by 60%. Data from the edge flowed back to the cloud to refine models over time, which is the loop that keeps the edge models from going stale.

## A placement framework

The most reusable slide is the workload placement framework. Not everything belongs on the edge. His questions:

- **Latency**: if the system needs sub-100 ms responses, the edge is the answer.
- **Data gravity**: process data where it's generated.
- **Privacy and compliance**: keep regulated data local when you can.
- **Compute needs**: heavy training stays in the cloud.

The usual result is a hybrid: lightweight models at the edge, heavy training centrally.

## Making models small and keeping them current

Edge devices need compact models, so he lists quantisation, pruning and neural architecture search to cut size without losing too much accuracy, plus federated learning for training across devices without moving raw data. The operational challenges are model update logistics and security; his answers are containerised deployment, differential (delta) updates and proper version control for model artifacts.

On the cloud side he wants an abstraction layer with unified APIs to avoid vendor lock-in, workloads orchestrated dynamically on real-time performance and cost, and governance plus DevOps pipelines covering deployment from edge to cloud. The roadmap is the familiar one: assess goals and metrics, build foundations and governance, then automate optimisation as you scale, starting with one high-impact use case.

## Who should watch

Architects deciding which models leave the data centre, IoT teams in manufacturing or healthcare, and anyone asked to justify an edge ML budget. It's a compact overview; for the toolchain itself, pair it with one of the hands-on talks below.

## Related Conf42 talks

- RanjithKumar Ragavan on [an edge MLOps pipeline from PyTorch training to on-device inference with ExecuTorch](https://www.conf42.com/MLOps_2026_RanjithKumar_Ragavan_executorch_pytorch_edge).
- Pradeep Kumar Vattumilli on [edge computing and TinyML for autonomous IoT](https://www.conf42.com/Golang_2025_Pradeep_Kumar_Vattumilli_edge_tinyml_ai).
- Alejandro Cantos with [an introduction to MLOps at the edge](https://www.conf42.com/Machine_Learning_2023_Alejandro_Cantos_introduction_mlops_edge).

[Watch Ravi Kumar Amaresam's talk](https://www.conf42.com/Machine_Learning_2025_Ravi_Kumar_Amaresam_computing_edge_roi)

[Watch the talk on YouTube](https://youtu.be/iZSgjnw36ME).

## Watch the talk

[Machine Learning at the Edge: Maximizing ROI Through Distributed Computing and Multi-Cloud Integration](https://www.conf42.com/Machine_Learning_2025_Ravi_Kumar_Amaresam_computing_edge_roi) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
