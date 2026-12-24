# You don't need Python to ship ML in the browser

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/tensorflowjs-transformersjs-ml-without-python

In short: Danielle Maxwell (Rotational Labs) at Conf42 JavaScript 2024 on running pretrained models client-side with TensorFlow.js and Transformers.js

A JavaScript developer who wants object detection or image captioning in an app does not have to detour through a Python course first. At Conf42 JavaScript 2024, Danielle Maxwell, Junior Distributed Systems Engineer at Rotational Labs, showed two open source libraries that run pretrained models on the client: TensorFlow.js from Google and Transformers.js from Hugging Face, each with a small demo you could rebuild in an afternoon.

She is upfront about the angle: she works next to machine learning experts and does not count herself as one. That makes this a good first talk on browser ML, pitched at people who know JavaScript and would rather not clean a dataset before lunch.

## Why run the model in the browser at all?

Maxwell lists four wins. User data never leaves the device, which matters a lot for privacy-sensitive apps. Latency drops because there is no round trip to an API. The model keeps working offline, which suits progressive web apps. And deployment gets simpler: the whole thing ships as a static site, no inference server to build.

The bill comes in four parts too. The first load downloads the model, which can take minutes on a slow device or network. A model sitting in the browser can be extracted or copied, which is a non-issue with open models and a real one with custom ones. Large models bring performance trouble. And you now own the problem of updating and versioning models that live on other people's machines. Both libraries install from a CDN or npm, and both also run server-side inference on Node.js if the trade-offs go the other way.

## TensorFlow.js: start pretrained, retrain later

TensorFlow.js gives you three levels: use an existing model, retrain one with your own data through transfer learning, or build and train your own. Its model catalogue covers image classification, object detection, pose and hand detection, question answering, a text toxicity detector and speech command recognition, with more on the Kaggle model hub.

The demo is plain HTML and vanilla JavaScript loading the COCO-SSD object detection model. Upload an image, call `detect`, and draw the returned class, confidence score and bounding box over the picture. She fed it a photo of Lionel Messi holding a trophy. It found a person at roughly 66% confidence and ignored the trophy entirely, because the training data was mostly about people. Her fix is the retraining path: a dataset with trophies, or with footballers, so the model could say more than person.

## Transformers.js: the pipeline does the boring parts

Transformers.js also runs pretrained models, and it can load custom models converted from the Python side. Its tasks span NLP (text classification, translation), vision (classification, object detection), audio (speech recognition, audio classification) and multimodal work such as zero-shot image classification, which could have caught the trophy the COCO model missed.

Her pick for beginners is the pipeline API, which wraps a model together with the preprocessing of inputs and the postprocessing of outputs. Three lines of sentiment analysis on a sentence calling Conf42 JavaScript a great conference returned POSITIVE with a score of 0.9998. If you don't name a model, the library picks a default for the task.

The second demo, hosted on a Hugging Face Space, does image-to-text: upload a photo and get a caption under it. A shot of Alex Morgan celebrating a goal came back as "two women are playing soccer on the field", basic but accurate. The Hugging Face model hub filters by library, so you can list only models known to work with Transformers.js.

Her closing line is the thesis of the talk. As Danielle Maxwell said at Conf42 JavaScript 2024: "remember, you don't have to be an expert to get started with working with AI in the browser."

## Who should watch

Front-end and full-stack developers who have never touched a model and want a working mental map of what runs client-side, plus the trade-offs to raise before shipping it. ML engineers will find nothing new about the models; the value is in seeing how little glue code the browser side needs.

## Related Conf42 talks

- Mohamad Shiralizadeh on [built-in AI in browsers](https://www.conf42.com/JavaScript_2024_Mohamad_Shiralizadeh_40_aibrowsers_builtin_future), the Gemini Nano Prompt API in Chrome, at the same event.
- Ron Lyle Dagdag on [machine learning with ONNX](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX).
- Dmitrii Ivashchenko on [migrating from WebGL to WebGPU](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu).

[Watch Danielle Maxwell's talk](https://www.conf42.com/JavaScript_2024_Danielle_Maxwell_19_ai_browser)

[Watch the talk on YouTube](https://youtu.be/nqRYT-FR0W4).

## Watch the talk

[AI with JS: The Future is on the Browser](https://www.conf42.com/JavaScript_2024_Danielle_Maxwell_19_ai_browser) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
