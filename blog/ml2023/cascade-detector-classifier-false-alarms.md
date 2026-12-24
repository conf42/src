# A fast detector plus a picky classifier beats one big vision model

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/cascade-detector-classifier-false-alarms

In short: Argo Saakyan at Conf42 Machine Learning 2023 on cascading a high-recall detector into a crop classifier to cut false alarms without losing speed

A camera running around the clock sees more than 2 million frames a day, so even a tiny false positive rate turns into a steady stream of fake alarms. At Conf42 Machine Learning 2023, computer vision engineer and researcher Argo Saakyan showed a cheap way out of the usual speed-versus-accuracy trade-off: run two neural nets in cascade, a fast detector tuned for recall and a classifier that only checks what the detector flags.

It is a short, practical talk with one technique, explained well.

## What problem does the cascade solve?

His running example is weapon detection on security cameras in a school or shopping centre. Paying guards to watch every screen is expensive, so a model watches the streams and alerts an operator. Two requirements pull against each other. The system must be fast, because more cameras means more frames per second per server and hardware is not free. And it must not cry wolf, because "that's more than 2 million frames per day per camera," Argo Saakyan said at Conf42 Machine Learning 2023. A faster net usually means a less accurate one, and a more accurate one usually means more GPUs.

## How do the two models split the work?

The first model is a detector that runs on every frame, downscaled to 640 by 640. It is tuned for high recall at the expense of precision: it should almost never miss a gun, and it is allowed to mistake a phone for one.

The second model is a classifier that runs on the detector's crop, taken from the full-resolution frame, and only when the detector fires. Its job is to confirm or reject. It is trained not just on the target class but on the things the detector keeps confusing with it: phones, umbrellas, bags, plus a catch-all class for everything else.

## Why is it fast and more accurate?

Speed first: the system runs at the speed of the detector, because "So 99% of the time second net is idle." That also means you can pick a really fast detector, since the classifier catches its mistakes.

Accuracy comes from several places at once: it is effectively an ensemble; the classifier sees a higher-resolution crop than the downscaled detector input; each model is trained on its own data; and each can be chosen for what it is good at instead of one model having to do both jobs. The classifier is also easy to retrain on real cases after deployment. His reported metrics show recall dipping slightly and precision rising noticeably, which is the trade you want when a human operator reviews every alert.

## Data and deployment advice

For the detector, collect data as close to inference as possible: similar cameras, mounted at realistic heights and angles, with objects at realistic distances (nobody holds a gun 10 cm from a ceiling camera). For the classifier, run the detector with a low threshold to harvest plenty of false positives, look for recurring confusions such as phones, and give each its own class.

On deployment he recommends converting models to NVIDIA TensorRT, which he says makes them two to five times faster with less VRAM, and serving them through a model server such as Triton. His starting picks: YOLOv8 for the detector (it comes in sizes from nano to extra large and converts to TensorRT easily), EfficientNet or EfficientNetV2 for the classifier, and Makesense.ai for labelling.

## Who should watch

Engineers shipping object detection on video where alerts reach a human: security, retail, industrial inspection. If you already run detector-plus-verifier pipelines, this will be familiar; if your answer to false positives has been a bigger model, it is a useful 15 minutes.

## Related Conf42 talks

- Mohsin Khan on [product defect detection with computer vision](https://www.conf42.com/Machine_Learning_2022_Mohsin_Khan_product_defect_detection_computer_vision).
- Eduardo Dixo on [object detection with transformers and CNNs, a drone case study](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study).
- Anton Solomonov on [computer vision for verification](https://www.conf42.com/Cloud_Native_2026_Anton_Solomonov_computer_vision_verification).

[Watch Argo Saakyan's talk](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance)

[Watch the talk on YouTube](https://youtu.be/9PD0zdxTfDo).

## Watch the talk

[Cascade models in computer vision to boost accuracy and performance](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
