# You don't need Python to ship an ML feature, just a place to run the model

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/machine-learning-javascript-browser-mobile-cloud

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 JavaScript 2022 on running ML inference from JavaScript in the browser, on mobile and in the cloud

A team of five JavaScript developers asked to add machine learning doesn't have to stop and learn Python first. At Conf42 JavaScript 2022, [Joshua Arvin Lat](https://www.conf42.com/JavaScript_2022_Joshua_Arvin_Lat_mlpowered_applications), CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of Machine Learning with Amazon SageMaker Cookbook and Machine Learning Engineering on AWS, mapped out where a JavaScript team can train and run models: in the browser, on the phone, and in the cloud, and what each choice costs.

It's an architecture-level overview, not a coding session. If you want to know which option fits your app before you open the docs, this is the right half hour.

## Can you even build ML apps in JavaScript?

His answer is yes, because the libraries and tools exist. He starts with a gentle introduction for front-end developers: the cat versus not-cat classifier you can't hard-code, a model trained on 100,000 images, a 90% evaluation score meaning roughly nine right answers out of ten. He's quick to add that the real process is circular, because a deployed model can degrade within two weeks to a month and needs refreshing.

Then the case for JavaScript: the team already uses it heavily and its pipelines are built around it, nobody has to learn a new language, and you get one thing Python can't easily give you, inference in the browser.

## What do you gain by running the model in the browser?

In server-side inference, the browser sends the image to a server holding the model and gets back a one or a zero. In browser inference, the model loads with the page and predictions happen on the client. Lat lists the wins: it works offline once loaded, latency improves without a round trip, no inference servers are needed, and user data never leaves the device, which helps with privacy. TensorFlow.js and ONNX Runtime Web are his examples, and they sit next to React, Vue or Angular like any other library.

The catch is model security: once the model is in the browser, anyone can download it. And size matters. If the page takes five minutes to load because the model is huge, the model belongs on the server.

Mobile is the same trade. With on-device machine learning, say React Native with TensorFlow.js, inference happens inside the app with the same benefits: offline, private, faster, serverless.

## When does the cloud win?

When the data and models get big. A resource-hungry algorithm on a large dataset struggles on a small machine, while the cloud lets you choose the size and type of resources. His favourite example is hyperparameter optimisation: 100 training configurations at one hour each is 100 hours in sequence, or maybe one to 1.5 hours run in parallel.

SageMaker, the AWS platform he wrote a book on, has an SDK for JavaScript, not only Python, because the heavy lifting happens inside the service and the SDK just calls the API. Deploying a trained model to a real-time or serverless endpoint takes a few lines of configuration and, by his estimate, 30 minutes to an hour, against three to five days for building your own inference server with Express. For lighter cases, a Lambda function in JavaScript can load the model and serve predictions behind API Gateway, with container image support for more complex setups, or process streaming records one at a time, or sit behind a GraphQL API.

## How do you choose?

Start from business requirements, including security, before the cool technical solution. Everything is a function of time, so a team already fluent in Python or R shouldn't switch to JavaScript just because it can. "Choosing the right solution starts first by knowing what's possible," Joshua Arvin Lat said at Conf42 JavaScript 2022.

His three common patterns: train and deploy on the server; train on the server and run inference in the browser (keeping the model small); or train on the server and ship the model to the phone for on-device inference. Training in the browser or on the device is the exception, worth it when the user's confidential data can't be sent to a central server. If all you have is a hammer, everything becomes a nail.

## Who should watch

JavaScript and Node.js teams handed their first ML feature, and architects deciding where inference should run. Data scientists will find the ML parts basic.

## Related Conf42 talks

- [Pragmatic State Management in React, Angular, and Vue.js Applications](https://www.conf42.com/JavaScript_2021_Joshua_Arvin_Lat_State_Management_React__Angular_Vuejs) by Joshua Arvin Lat at Conf42 JavaScript 2021, which he recommends for data-heavy ML front ends.
- [Image Super-resolution in Javascript](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) by Kevin Scott at Conf42 JavaScript 2020.
- [Developing Spidey Senses: Anomaly detection for Javascript apps](https://www.conf42.com/JavaScript_2021_Ron_Lyle_Dagdag_Spidey_Senses_Anomaly_detection) by Ron Lyle Dagdag at Conf42 JavaScript 2021.

[Watch the talk on YouTube](https://youtu.be/QbuKBiMjS-c).

## Watch the talk

[Building Machine Learning-powered Applications with JavaScript](https://www.conf42.com/JavaScript_2022_Joshua_Arvin_Lat_mlpowered_applications) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
