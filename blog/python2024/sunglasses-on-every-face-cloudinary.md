# Your image pipeline is a delivery URL with opinions

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/sunglasses-on-every-face-cloudinary

In short: Sharon Yelenik (Cloudinary) at Conf42 Python 2024 on analysing images at upload with AI, then personalising each one through its delivery URL

Once a site has more images than a designer can eyeball, or any user-generated content at all, someone has to make crop, caption and moderation decisions without looking. At Conf42 Python 2024, Sharon Yelenik, API and DevX Content Writer at Cloudinary, [shows a small Python app](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features) that runs AI analysis on every upload and then uses the results to transform each image automatically. The headline trick: put sunglasses on every detected face, and only on faces.

It is a vendor talk with Cloudinary doing the heavy lifting, and it is short and practical: one demo, then the code behind it.

## What can AI tell you about an image before you show it?

Sharon walks through the analysis types that let a program make decisions an art director would otherwise make by hand:

- **Moderation**, essential for user uploads, so nothing inappropriate reaches the page.
- **Object detection**, with bounding-box coordinates for each object (car, lady, jacket, bag in her example).
- **Auto tagging**, the twin of detection: it stores what was found as tags you can query later.
- **Face detection**, including the count and coordinates of each face.
- **Colour detection**, the predominant colours of the picture.
- **OCR**, any text in the image.

## How does the demo use all that?

Users upload a batch of photos through an upload widget. The app then sorts them into People and Shoes based on the detected objects, titles each one from its auto tags, prints what it found underneath (detected text, face count and coordinates, orientation, predominant colour), adds a border in the predominant colour, and makes every image a square. Then the sunglasses go on. As Sharon dryly notes, "None of the shoes are wearing sunglasses."

The squaring is the part worth noticing. Forcing tall and wide shots into a square usually means cropping off something important or squashing the image. Instead the demo uses generative outpainting to extend each picture so it fills the frame without distortion.

## Where does the analysis switch on?

In an upload preset, created once from Python with `cloudinary.api.create_upload_preset`. The preset is unsigned, so the browser widget can upload without exposing the API key and secret, and its parameters do the work: colour tracking for the predominant colour, face detection, Google auto tagging at a 0.7 threshold (objects detected with 70% confidence become tags), OCR for text, and moderation via the Amazon Rekognition add-on. Credentials come from an environment variable loaded from a `.env` file.

The output function lists every asset carrying the demo's tag, pulls each one's analysis JSON through the API, and skips anything whose moderation status is not approved. Orientation is just width divided by height.

## Why is the delivery URL the interesting part?

Because the transformations are not a separate processing job. Every edit is a parameter appended to the image's delivery URL. "All I have to do is programmatically change its delivery URL and voila, you'll see it affecting how the image actually is displayed," Sharon Yelenik said at Conf42 Python 2024.

So the app builds a URL per image: width and height 600, a generative-fill pad for the background, a sunglasses overlay anchored to the faces, a border in the detected colour, and `quality=auto` plus `fetch_format=auto` to pick the compression and format each requesting browser handles best. The original asset never changes; the personalisation lives in the string.

## Who should watch?

Python and web developers building catalogues, marketplaces or anything with user uploads, who want to see what a hosted image pipeline looks like from the code side. If you want to train your own vision models, this is not that talk: the AI here is called, not built. The demo code is on GitHub, linked from the talk.

## Related Conf42 talks

- Shannon Lal on [image search in Python](https://www.conf42.com/Python_2025_Shannon_Lal_image_search_python) at Conf42 Python 2025.
- Kevin Scott on [image super resolution in the browser](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution) at Conf42 JavaScript 2020.
- Argo Saakyan on [cascade models for computer vision accuracy and performance](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance) at Conf42 Machine Learning 2023.

[Watch Sharon Yelenik's talk](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features)

[Watch the talk on YouTube](https://youtu.be/g9fiU7lIEso).

## Watch the talk

[Personalizing Your Images with AI-Powered Features](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
