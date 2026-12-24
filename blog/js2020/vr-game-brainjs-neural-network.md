# A VR game that moves the loot when you're losing, in plain JavaScript

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/vr-game-brainjs-neural-network

In short: Milecia McGregor (Conducto) at Conf42 JavaScript 2020 on building a VR game with A-Frame and training a Brain.js network to keep players playing

Most VR tutorials stop at a spinning cube. At Conf42 JavaScript 2020, [Milecia McGregor](https://www.conf42.com/JavaScript_2020_Milecia_McGregor_vr_brainjs), Senior Software Engineer at Conducto, builds a search-and-find VR world with A-Frame and then bolts on a Brain.js neural network that predicts whether a player will finish the game, and quietly moves the hidden objects closer if they won't. The takeaway: both halves of that sentence fit in an HTML file and a small Express server.

It is an intro talk with live-ish coding, aimed at JavaScript developers who have never touched VR or machine learning.

## How much code is a VR world in A-Frame?

Less than you'd think, and most of it is HTML. Every A-Frame app lives inside an `a-scene`. Assets (textures for wood, metal and brick, even a background music track via an audio tag) load first so they're ready when entities use them. Then come the primitives: an `a-box` with a height of three, a rotation of 60 degrees around y and 45 around z, a wooden texture and a position 37 meters along x. Every unit in A-Frame is meters, which saves you from wondering what a height of 3 means.

Behaviour is attributes all the way down. An animation attribute makes that box float between 1 and 2.2 meters over a two-second loop, forever. An `a-plane` holds the text listing what the player has to find. For anything custom there is the bare `a-entity`, with no presets and full control. She pulls a community environment package in so you're not standing in a white void, and adds a small black ring to the camera so players know where they're looking. Her advice on that background animation: only move things if it helps the user, not because it's cool.

Interaction is a custom attribute too. A found-item script registers event listeners; click an object and it flies back to home base.

## Why Brain.js and not TensorFlow.js?

She explains a neural network in two minutes: inputs (features), weights that decide how much each input sways the output, layers of nodes, a prediction. Then she picks Brain.js over TensorFlow.js on ergonomics. TensorFlow.js handles complex problems somewhat better, she grants, but makes you learn what a tensor is before you get anywhere.

"If you understand how to work with objects, arrays and arrays of objects, you're fine," Milecia McGregor said at Conf42 JavaScript 2020. She also notes she has zero affiliation with the library; she just likes it.

## What does the model actually predict?

Whether the player will finish the game. The training input is an array of objects: the player's x, y and z location, a discrete value for whether they've found an item, and a count of steps taken. The output is another array of objects with a single finish-or-not value. A `map` zips them into one training set, the network is one line (`new brain.NeuralNetwork` with three hidden layers), and training is one call to `train`, which reports iterations and error as it converges.

An Express endpoint takes the player's data from the front end and returns a new position for an item. When the favourite box gets triggered, a POST to that endpoint comes back with coordinates, and the object moves. Struggling players get objects pulled closer; players doing well get them pushed away. As she says, that's the simple version: the same pattern could drive bots or reshape the whole world.

The hardest part, she points out, is not the model. It's getting the data and getting it into that shape.

## The parts most tutorials skip

Before training anything, ask whether users will care. Her scenario is a fancy model shipped to production that nobody notices. Feature choice drives everything, so decide what you're predicting and where the data comes from first.

Ethics gets more than a slide. Location and how someone moves around a room is delicate data, and she asks developers to treat it that way. "Choosing the best algorithm doesn't exist," she said; pick what fits your data, your hardware (CPU-only machines limit you) and an acceptable error rate. For heavy work such as SLAM on autonomous cars or person detection from camera data, which she has done before, she would reach for Python.

She also mentions React 360 as an alternative to A-Frame for React developers.

## Who should watch

JavaScript developers curious about WebVR or browser-side ML who want a first project with a working end-to-end loop. If you already ship TensorFlow.js models, the ML half will be familiar; the A-Frame walkthrough is still a quick way to see how a scene is put together.

## Related Conf42 talks

- Kevin Scott on [image super-resolution in JavaScript](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) with TensorFlow.js, at the same event.
- Victor Lebrun on [pixel transformations with canvas](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation).
- Dmitrii Ivashchenko on [moving from WebGL to WebGPU](https://www.conf42.com/JavaScript_2023_Dmitrii_Ivashchenko_webgl_to_webgpu).

[Watch Milecia McGregor's talk](https://www.conf42.com/JavaScript_2020_Milecia_McGregor_vr_brainjs)

[Watch the talk on YouTube](https://youtu.be/gNHVXN3DP6o).

## Watch the talk

[Making VR More interesting with JavaScript and Brain.js](https://www.conf42.com/JavaScript_2020_Milecia_McGregor_vr_brainjs) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
