# ONNX is the PDF of machine learning models

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/onnx-train-anywhere-run-anywhere

In short: Ron Lyle Dagdag (Spacee) at Conf42 Machine Learning 2021 on ONNX and ONNX Runtime for training in one framework and deploying anywhere

Train in whatever framework your data scientists like and run the model wherever your app lives: that is the promise of ONNX, the Open Neural Network Exchange. At Conf42 Machine Learning 2021, Ron Lyle Dagdag, Lead Software Engineer at Spacee, explains when ONNX is worth it, how to get models into it and how to run them with ONNX Runtime, then demos a model trained in ML.NET from C# and served from Python.

It is an introduction aimed at software engineers who have to ship someone else's model, and it comes with the best bakery metaphors of the event.

## What problem does ONNX solve?

Dagdag starts with the basic split: training frameworks produce a model, and a runtime uses it for inference inside an application. The trouble is the number of each. Data scientists train in PyTorch, Keras, TensorFlow or scikit-learn; the model has to run on a laptop, a phone, the cloud, a GPU, FPGA or ASIC, even a microcontroller. ONNX sits in the middle as an open format for both neural networks and traditional ML models.

His analogy is the PDF: write in Word or anything else, export, and any viewer on any device can display it. ONNX began as a partnership between Microsoft and Facebook and is a graduate project of LF AI, with about 11,000 GitHub stars, almost 2,000 pull requests and around 200 contributors at the time of the talk.

When to reach for it: a model trained in Python that must run in a C#, Java or JavaScript app; inference latency too high for production; deployment to IoT and edge devices or a different OS and hardware; combining models from different frameworks in one pipeline.

## How do you get an ONNX model?

Data scientists are the bakers, he says, the people who perfect the secret recipe. To get the recipe into ONNX:

- Download a pre-converted model from the ONNX Model Zoo, such as ResNet, for vision or sound.
- Export from a service such as Azure Custom Vision, where you upload and tag photos and get a model back.
- Convert from a training framework: load the model, convert, save. PyTorch has a built-in exporter, Keras goes through ONNXMLTools, TensorFlow converts from the command line, scikit-learn uses skl2onnx.
- Use ONNX as an intermediate step, for example PyTorch to ONNX to TensorFlow, or ONNX to Core ML.

Netron is the tool he wants every software engineer to know. Open an ONNX file and it shows the graph plus the input and output names and shapes, so you can integrate the model without chasing the data scientist for the training code.

## Where should inference run?

"What is the difference between a baker and starting a bakery?" Ron Lyle Dagdag said at Conf42 Machine Learning 2021. Baking the model and running the business around it take different skills, and both are needed. Deployment is the software engineer's bakery: VMs, Windows, Linux and Mac, phones, edge devices.

His second food analogy: McDonald's bread is made centrally, Subway bakes it in the store. Cloud inference means shipping data to the model; edge inference runs it close to the user, on the phone, the camera or a gateway. Reasons for the edge are low latency, not paying to ship every video frame to the cloud, working without a connection, and privacy rules about personal data or geography. For the cloud, there are ONNX Docker images, a minimal base one and an ecosystem one with the converters preinstalled.

## ONNX Runtime everywhere

ONNX Runtime is Microsoft's open source, MIT-licensed inference engine for ONNX models, with pluggable hardware accelerators. Its website generates install instructions for your OS, language, architecture and accelerator, CUDA or OpenVINO for example, so a PyTorch model can use OpenVINO through ONNX without a separate conversion. It ships in Windows 10 as WinML for desktop apps, sits alongside DirectML on DirectX 12 for games, and ONNX.js runs models in the browser or Node via WebGL and WebAssembly.

## The demo: C# trains, Python serves

On a Binder-hosted Jupyter notebook with .NET Interactive, Dagdag loads a 30-row CSV of years of experience against salary, trains a regression with ML.NET (the usual fit-and-transform pair) and converts it to ONNX in one call. Netron shows the graph: only years of experience feeds the regressor, and the salary input is an unused stub. A second notebook switches to Python, installs onnxruntime, creates an inference session, reads input names, shapes and types, and returns a salary prediction for ten years, then three and a half.

The recap is the thesis: "It separates out how you train it and how you would run and do inferencing on that model," he said.

## Who should watch

Application developers who keep receiving models in frameworks their stack does not speak, and teams eyeing edge deployment. ML researchers will know most of it.

## Related Conf42 talks

- [Aditya Lohia on deploying ML solutions with low latency in Python](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency), where ONNX is the route into TensorRT, also at Conf42 Machine Learning 2021.
- [Nicola Pietroluongo on serverless deep learning](https://www.conf42.com/Machine_Learning_2021_Nicola_Pietroluongo_Serverless_Deep_Learning), the cloud side of the deployment question.
- [Murali Krishna Reddy Mandalapu on AI inference at the edge](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge) at Conf42 Golang 2025.

[Watch Ron Lyle Dagdag's talk](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX)

[Watch the talk on YouTube](https://youtu.be/vGhBnFUzem8).

## Watch the talk

[Leverage Power of Machine Learning with ONNX](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
