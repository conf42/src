# TensorRT turns RetinaFace from 81 FPS into 190 on one GPU

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/tensorrt-deepstream-low-latency-python

In short: Aditya Lohia (Tod'Aers) at Conf42 Machine Learning 2021 on cutting deep learning inference latency in Python with NVIDIA TensorRT and DeepStream

The accurate model is often the one you cannot deploy, because it is too slow for real time. At Conf42 Machine Learning 2021, Aditya Lohia, Machine Learning Engineer at Tod'Aers, shows how NVIDIA TensorRT and DeepStream close that gap from Python, with his own benchmarks: RetinaFace with a ResNet-50 backbone on a GTX 1080 goes from 81 FPS in FP32 to 190 FPS in INT8.

It is a compact, practical talk from someone who uses TensorRT in industry, and it is honest about the trade-offs.

## Where does the latency come from?

Lohia defines latency as the time to process a single image or video, and throughput as the time to process the whole dataset, the two being inversely related. In a typical pipeline the bottleneck is usually model inference, and he lists four ways to attack it:

- **Weight quantization** to FP16 or INT8, either after training or with quantization-aware training. INT8 is much faster but costs accuracy. "I generally find that float 16 is the best method to go because it preserves my accuracy," Aditya Lohia said at Conf42 Machine Learning 2021, adding that it gives him 1.5 to two times the speed of FP32.
- **Pruning** layers and connections that experiments show you can skip. In the best case you can remove up to 99% of connections and keep accuracy.
- **Knowledge distillation**, transferring what a large ResNet learned into a small one such as ResNet-18 that would otherwise plateau below the big model's accuracy.
- **Framework-based deployment**, the subject of the talk.

## What does TensorRT actually do to your model?

TensorRT is NVIDIA's SDK for high-performance inference, written in C++ with Python bindings: an optimizer that rewrites the model and a runtime that executes the resulting engine. It imports from TensorFlow, PyTorch, MXNet, ONNX and others. The optimizations:

- **Precision calibration.** To quantize to INT8 with minimal accuracy loss, TensorRT calibrates weights and activations on a representative sample of the input data. No retraining, no full training set, no parameters to tune.
- **Kernel auto-tuning.** From hundreds of specialized, often hand-tuned kernels, it picks the fastest for the target GPU, input size, filter size, layout and batch size. That is also why an engine built on one GPU cannot run on another model of GPU.
- **Dynamic tensor memory**, allocating memory per tensor only for the time it is used.
- **Multi-stream execution**, processing several input streams in parallel.
- **Layer and tensor fusion.** Frameworks launch one CUDA kernel per layer, and the launches plus the memory reads and writes between layers cost more than the computation. TensorRT fuses convolution, bias and ReLU vertically into one CBR block, merges layers with the same input and filter size horizontally into one wider kernel, and removes concatenation layers by writing straight into preallocated buffers. His analogy is one trip to the supermarket instead of three.

His fusion counts: VGG19 drops from 43 layers to 27, Inception V3 from 309 to 113, ResNet-152 from 670 to 159.

## How do you get a PyTorch model into TensorRT?

The easy route is PyTorch to ONNX, then the ONNX parser builds the engine. The network definition API in C++ or Python takes more work and gives marginally to considerably better speed and accuracy, depending on the model.

His benchmarks, batch size one on a GTX 1080 unless noted:

| Model | Precision | Input | FPS |
|---|---|---|---|
| RetinaFace ResNet-50 | FP32 | 640x480 | 81 |
| RetinaFace ResNet-50 | INT8 | 640x480 | 190 |
| RetinaFace MobileNet 0.25 | FP32 | 640x480 | 400 |
| YOLOv5-s | FP16 | 608x608 | 142 (188 at batch 8) |
| YOLOv5-l | FP16 | 608x608 | 30 |

Even YOLOv5 large runs in real time on a five-year-old card. His practical advice: try every precision and do not dismiss INT8, set the workspace size, use Docker because installation is slow without it, and serialize the engine. "Do not build an engine for each inference as that is an overhead," he warned.

## DeepStream for the rest of the pipeline

Once inference is fast, everything around it becomes the bottleneck. DeepStream is NVIDIA's streaming analytics framework, built on GStreamer with GPU-specific elements, for Python or C++, on edge or cloud. It captures RTSP, HTTP or file streams, decodes on the GPU, does scaling, dewarping and cropping on the GPU, batches automatically, runs TensorRT or Triton models, tracks objects, then renders to screen or sends results to the cloud or disk. NVIDIA's purpose-built models run at about 1,100 FPS on a T4 and 95 FPS on a Jetson Nano, before any pruning.

## Who should watch

Engineers whose PyTorch or TensorFlow model works and is too slow, especially on NVIDIA edge hardware. His RetinaFace TensorRT conversion code is on GitHub for anyone who wants to follow along.

## Related Conf42 talks

- [Ron Lyle Dagdag on leveraging machine learning with ONNX](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX), the format that feeds TensorRT's parser, also at Conf42 Machine Learning 2021.
- [Eduardo Dixo on object detection with transformers and CNNs](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study), detectors that would need exactly this treatment to run live.
- [Marianna Diachuk on deploying ML models and all the things that go wrong](https://www.conf42.com/Machine_Learning_2021_Marianna_Diachuk_Deploying_machine_learning_models).

[Watch Aditya Lohia's talk](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency)

[Watch the talk on YouTube](https://youtu.be/ovLKssNavS4).

## Watch the talk

[Deploying ML solutions with low latency in Python](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
