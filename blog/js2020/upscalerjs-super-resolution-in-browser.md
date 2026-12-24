# Ship the small image, upscale it in the browser

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/upscalerjs-super-resolution-in-browser

In short: Kevin Scott (Upscaler.js) at Conf42 JavaScript 2020 on running ESRGAN super-resolution client-side with TensorFlow.js, warm-ups and padded patches

The CSI enhance button is real now, and it runs in a browser tab. At Conf42 JavaScript 2020, [Kevin Scott](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution), creator of Upscaler.js, showed how he took an ESRGAN super-resolution model, converted it for TensorFlow.js, and made it upscale images 2x, 3x or 4x on the user's machine. His strongest argument isn't image quality. It's bandwidth: at 4x, the image you send can be up to 16 times smaller.

## Why not just upscale on the server?

The talk starts from a problem he hit at work: an e-commerce-style site designed around beautiful photos, launched into a world of user-uploaded, pixelated ones. Asking users for better images works sometimes, but often the screenshot from a PDF is all they have.

Server-side super-resolution is the obvious route. Most implementations are Python, beefy hardware runs the most accurate models, and upload-once, display-often workloads can afford slow processing. He lists two drawbacks: the round trip delays feedback, and deployment is painful when research-fresh implementations come with unstable dependencies and GPUs that are expensive and hard to scale.

In the browser, those go away. There's nothing to provision, the result appears as soon as inference finishes, and the bandwidth saving is the clincher. He is fair about the trade-offs: a team with real ML expertise and desktop-heavy users may do better on the back end, and on-device performance depends heavily on hardware, so older devices can be awful.

"JavaScript is absolutely a first class citizen when it comes to applications of machine learning and neural networks," Kevin Scott said at Conf42 JavaScript 2020.

## How does a JavaScript developer find the right model?

Papers with Code, which organises research by topic with metrics and links to implementations. He spends a minute on why metrics like PSNR and SSIM mislead here: humans prefer a sharper but less saturated result that a pixel-difference metric scores worse, and models tuned for those metrics drift toward a blurry, washed-out look. For browser use he wanted good accuracy, speed and JavaScript compatibility, not the top of the leaderboard. That led him to an ESRGAN implementation.

## From Python notebook to a tensor in the page

The conversion happens in Google Colab. The key step is saving the full model, not just the weights, so the JavaScript side knows how to interpret it. He also had to hand-edit a bit of the JSON configuration before TensorFlow.js would load it, and says so plainly: he isn't sure whether that is a bug or his own mistake.

In CodeSandbox, the model loads from its JSON entry point (the sharded `.bin` weight files exist to help browser caching). The image becomes a tensor, goes through `model.predict`, and the output tensor is turned back into a base64 source for an `img` tag. It works on a baboon photo. The first run takes north of 900 milliseconds; later runs take around 100.

## The 900 ms problem, and the patch trick

That first-run penalty is the TensorFlow.js warm-up: the first invocation of a model is much slower than the next. The standard fix is to push dummy data through on page load, but it only helps for inputs of the same size, and real uploads aren't. Inference also blocks the UI. Web workers help somewhat, he says, but are not a silver bullet.

His solution: cut the image into patches and upscale them one at a time, releasing the UI thread between each. That introduces artifacts at the patch edges, a known habit of upscaling models that is invisible on a full image and glaring on a grid. Padding each patch fixes it. The neat side effect is that if the patch size is smaller than any image you expect, every call gets a consistently sized input, so you dodge the warm-up as well.

For production he points to quantising the model (smaller over the wire), pruning poorly performing weights (faster) and training on domain-specific data (more accurate). He closes by speculating on face- or illustration-specific models and on video, if 8x or 16x upscaling becomes practical in the browser.

## Who should watch

Front-end developers handling user-uploaded images, and anyone who assumed neural networks need a Python back end. It is also a good, honest example of the gap between a working demo and something you can put in a consumer app.

## Related Conf42 talks

- Milecia McGregor on [VR with JavaScript and Brain.js](https://www.conf42.com/JavaScript_2020_Milecia_McGregor_vr_brainjs), at the same event.
- Majid Hajian on [keeping work off the main thread](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread).
- Kevin Uehara on [web workers for heavy processing](https://www.conf42.com/DevOps_2024_Kevin_Uehara_webworkers_heavy_processing).

[Watch Kevin Scott's talk](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution)

[Watch the talk on YouTube](https://youtu.be/6rv-utOAnto).

## Watch the talk

[Image Super-resolution in Javascript](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
